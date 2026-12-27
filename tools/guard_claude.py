#!/usr/bin/env python3
"""Claude Code adapter for tools/guard.py (.claude/settings.json).

Reads one PreToolUse event, turns it into the guard's own envelope, and
hands back Claude Code's answer: a denial with the way back, or a note
beside the tool result. It holds no rules of its own except how to read a
command line. Anything it does not recognise is left alone.
"""
import json
import os
import re
import shlex
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True
try:
    import guard  # noqa: E402
except Exception as e:  # noqa: BLE001 - main() turns this into a stop
    guard, BROKEN = None, f"{type(e).__name__}: {e}"

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEREDOC = re.compile(
    r"<<-?[ \t]*(['\"]?)(\w+)\1([^\n]*)\n.*?\n[ \t]*\2[ \t]*(?=\n|$)", re.S)
PUSHISH = re.compile(r"\bgit\b[^\n;&|]*\bpush\b")
MOVES_HEAD = {"commit", "merge", "rebase", "cherry-pick", "revert", "am",
              "reset", "checkout", "switch", "pull", "commit-tree",
              "update-ref", "filter-branch"}
GIT_VALUE_OPTS = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}
PUSH_VALUE_OPTS = {"-o", "--push-option", "--receive-pack", "--exec",
                   "--repo"}
PUSH_MANY = {"--all", "--mirror", "--branches", "--tags", "--follow-tags"}


def segments(command):
    """The simple commands in a command line, as word lists."""
    text = HEREDOC.sub(lambda m: m.group(3), command)
    text = text.replace("\\\n", " ").replace("\n", " ; ")
    lexer = shlex.shlex(text, posix=True, punctuation_chars=";&|()")
    lexer.whitespace_split = True
    lexer.commenters = ""
    out, now = [], []
    for word in lexer:
        if word and set(word) <= set(";&|()"):
            out.append(now)
            now = []
        else:
            now.append(word)
    out.append(now)
    return [strip_prefix(s) for s in out if strip_prefix(s)]


def strip_prefix(words):
    i = 0
    while i < len(words) and (
            re.match(r"^\w+=", words[i]) or
            words[i] in ("env", "sudo", "command", "exec", "time", "nohup",
                         "then", "do", "else", "if", "!", "{", "$")):
        i += 1
    return words[i:]


def git_call(words, cwd):
    """(folder, subcommand, its arguments), or None if not git."""
    if not words or os.path.basename(words[0]) != "git":
        return None
    i = 1
    while i < len(words) and words[i].startswith("-"):
        if words[i] == "-C" and i + 1 < len(words):
            cwd = os.path.join(cwd, os.path.expanduser(words[i + 1]))
        i += 2 if words[i] in GIT_VALUE_OPTS else 1
    if i >= len(words):
        return None
    return cwd, words[i], words[i + 1:]


def is_this_repo(folder):
    done = subprocess.run(["git", "-C", folder, "rev-parse",
                           "--path-format=absolute", "--git-common-dir"],
                          capture_output=True, text=True)
    mine = subprocess.run(["git", "-C", REPO, "rev-parse",
                           "--path-format=absolute", "--git-common-dir"],
                          capture_output=True, text=True)
    return done.returncode == 0 and done.stdout == mine.stdout


def push_sources(args):
    """(refs to check, problem). An empty list with no problem means the
    push only deletes, so nothing lands."""
    plain, i, deleting = [], 0, False
    while i < len(args):
        a = args[i]
        if a in PUSH_MANY:
            return [], f"{a} pushes more than one branch at once"
        if a in ("-d", "--delete"):
            deleting = True
        if a in PUSH_VALUE_OPTS:
            i += 1
        elif not a.startswith("-") and not re.match(r"^\d*[<>]", a):
            plain.append(a)
        elif re.fullmatch(r"\d*[<>]+", a):
            i += 1  # a redirection's target file
        i += 1
    if deleting:
        return [], None
    refs = plain[1:]
    if not refs:
        return ["HEAD"], None
    sources = [r.lstrip("+").split(":", 1)[0] for r in refs]
    return [s for s in sources if s], None


def refuse(rule, reason, recovery):
    return [guard.finding("stop", rule, reason, recovery)]


def merge_events(words):
    """Merges asked for through gh."""
    if not words or os.path.basename(words[0]) != "gh":
        return []
    joined = " ".join(words)
    if words[1:3] == ["pr", "merge"]:
        m = re.search(r"--match-head-commit[ =](\S+)", joined)
    elif words[1:2] == ["api"] and re.search(r"/pulls/\d+/merge\b", joined) \
            and re.search(r"(?:-X|--method)[ =]?PUT\b", joined):
        m = re.search(r"(?:^|\s)sha=(\S+)", joined)
        target = re.search(r"repos/([^/\s]+/[^/\s]+)/pulls", joined)
        if target and not names_this_repo(target.group(1)):
            return []
    else:
        return []
    return [{"surface": "land", "action": "merge",
             "reviewed_head": m.group(1) if m else None}]


def names_this_repo(slug):
    if "{" in slug or "$" in slug:
        return True  # filled in later; treat as ours
    url = subprocess.run(["git", "-C", REPO, "remote", "get-url", "origin"],
                         capture_output=True, text=True).stdout.strip()
    return re.sub(r"\.git$", "", url).lower().endswith("/" + slug.lower())


def check_command(command, cwd):
    if "push" not in command and "merge" not in command:
        return []
    try:
        parts = segments(command)
    except ValueError:
        if PUSHISH.search(command) and is_this_repo(cwd):
            return refuse(
                "unreadable-push", "this command seems to push, but it "
                "cannot be read reliably",
                "run the push alone, as a plain git push")
        return []
    found, moved = [], None
    for words in parts:
        if words[0] == "cd" and len(words) > 1:
            cwd = os.path.join(cwd, os.path.expanduser(words[1]))
            continue
        for event in merge_events(words):
            if is_this_repo(cwd):
                found += guard.handle(event, REPO)["findings"]
        call = git_call(words, cwd)
        if not call:
            continue
        folder, sub, args = call
        if sub in MOVES_HEAD:
            moved = sub
        if sub != "push" or not is_this_repo(folder):
            continue
        if "--dry-run" in args or "-n" in args:
            continue
        if moved:
            found += refuse(
                "push-with-unchecked-commit", f"git {moved} runs before the "
                "push in the same command, so what would land cannot be "
                "checked yet",
                "run that part first, then git push as its own command")
            continue
        sources, problem = push_sources(args)
        if problem:
            found += refuse("push-many", problem,
                            "push one named branch at a time")
        for ref in sources:
            found += guard.handle({"surface": "land", "head": ref},
                                  REPO)["findings"]
    return found


def new_text(tool, given):
    if tool == "Write":
        return given.get("content", "")
    try:
        with open(given["file_path"], encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return given.get("new_string", "")
    old = given.get("old_string", "")
    if not old or old not in text:
        return given.get("new_string", "")
    return text.replace(old, given.get("new_string", ""),
                        -1 if given.get("replace_all") else 1)


def findings_for(event):
    tool = event.get("tool_name")
    given = event.get("tool_input") or {}
    cwd = event.get("cwd") or REPO
    if tool == "Bash":
        return check_command(given.get("command", ""), cwd)
    if tool in ("Write", "Edit"):
        return guard.handle({"surface": "write-entry",
                             "path": given["file_path"],
                             "content": new_text(tool, given)},
                            REPO)["findings"]
    if tool == "Read":
        return guard.handle({"surface": "read", "path": given["file_path"]},
                            REPO)["findings"]
    return []


def respond(stop, text):
    answer = {"hookEventName": "PreToolUse"}
    if stop:
        answer["permissionDecision"] = "deny"
        answer["permissionDecisionReason"] = text
    else:
        answer["additionalContext"] = text
    print(json.dumps({"hookSpecificOutput": answer}))
    return 0


def main():
    raw = sys.stdin.read()
    try:
        if guard is None:
            raise RuntimeError(BROKEN)
        decision = guard.decide(findings_for(json.loads(raw)))
    except Exception as e:  # noqa: BLE001 - a crash must not pass a push
        # Only a push is held; a broken guard never blocks its own repair.
        return respond(bool(PUSHISH.search(raw)),
                       f"The guard could not run ({type(e).__name__}: {e}), "
                       "so nothing was checked.\n  Way back: run python3 "
                       "tools/gates.py by hand to see the cause, and fix it "
                       "before landing anything.")
    if decision["decision"] == "allow":
        return 0
    return respond(decision["decision"] == "stop", guard.render(decision))


if __name__ == "__main__":
    sys.exit(main())
