#!/usr/bin/env python3
"""The guard: knowledge at the moment of need (docs/guardrails.md).

One set of rules for every agent family. Stdlib only; no network.

  python3 tools/guard.py land [--head REF] [--reviewed SHA]
        check exactly what a push or merge of REF would land
  python3 tools/guard.py event < envelope.json
        one event in, one decision out, for any harness
  python3 tools/guard.py pre-push
        git's own pre-push hook (.githooks/pre-push calls this)

A decision is allow, warn or stop. Every stop and warning says why and
gives the way back. Exit codes: 0 allow or warn, 2 stop.

Stops attach only to landing, where a mistake is public for good, and
only on deterministic evidence. Everything else warns. A landing check
that cannot run is a stop; any other check that cannot run is a warning.
"""
import datetime
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import build_index  # noqa: E402
import secret_scan  # noqa: E402
import validate_entries  # noqa: E402

ZERO = re.compile(r"^0+$")
FULL_SHA = re.compile(r"^[0-9a-f]{40}([0-9a-f]{24})?$")


def finding(level, rule, reason, recovery):
    return {"level": level, "rule": rule, "reason": reason,
            "recovery": recovery}


def decide(findings):
    levels = {f["level"] for f in findings}
    word = "stop" if "stop" in levels else "warn" if "warn" in levels \
        else "allow"
    return {"decision": word, "findings": findings}


def git(repo, *args, env=None):
    done = subprocess.run(["git", "-C", repo, *args], capture_output=True,
                          env=dict(os.environ, **env) if env else None)
    if done.returncode:
        raise RuntimeError("git " + args[0] + ": " +
                           done.stderr.decode("utf-8", "replace").strip())
    return done.stdout.decode("utf-8", "replace")


# ---------------------------------------------------------------- landing

def outgoing(repo, sha):
    """Commits at sha that no remote-tracking branch has yet."""
    return git(repo, "rev-list", sha, "--not", "--remotes").split()


def scan_history(repo, sha, tmp):
    """Every line and message the outgoing commits add, even if a later
    commit removes it: a pushed key stays public in history."""
    out = []
    for commit in outgoing(repo, sha):
        # The message is read apart from the diff: only in a diff does a
        # leading "-" mean the line was taken away.
        lines = git(repo, "show", "-s", "--format=%B", "--no-color",
                    commit).splitlines()
        patch = git(repo, "show", "--format=", "-m", "-p", "-U0", "--text",
                    "--no-ext-diff", "--no-textconv", "--no-color", commit)
        lines += [ln[1:] if ln.startswith("+") else ln
                  for ln in patch.splitlines()
                  if not ln.startswith(("-", "@@"))]
        path = os.path.join(tmp, "outgoing.txt")
        with open(path, "w", encoding="utf-8") as fh:
            # A NUL would make the scanner skip the file as binary.
            fh.write("\n".join(lines).replace("\0", " "))
        rules = sorted({f[2] for f in secret_scan.scan_file(path)})
        if rules:
            out.append((commit, rules))
    return out


def check_land(repo, head="HEAD", reviewed=None):
    findings = []
    sha = git(repo, "rev-parse", "--verify", head + "^{commit}").strip()
    if reviewed is not None and reviewed != sha:
        findings.append(finding(
            "stop", "reviewed-head",
            f"the reviewed commit is {reviewed[:12]} but {sha[:12]} would "
            "land",
            "have the exact commit that will land reviewed, then land that "
            "one"))
    with tempfile.TemporaryDirectory(prefix="kh-guard-") as tmp:
        tree = os.path.join(tmp, "tree")
        os.mkdir(tree)
        env = {"GIT_INDEX_FILE": os.path.join(tmp, "index")}
        git(repo, "read-tree", sha, env=env)
        git(repo, "checkout-index", "-a", "--prefix=" + tree + os.sep,
            env=env)

        for path in secret_scan.iter_files([tree]):
            for _p, line, rule in secret_scan.scan_file(path):
                findings.append(finding(
                    "stop", "secret",
                    f"{os.path.relpath(path, tree)}:{line} looks like a "
                    f"secret ({rule}); this repo is public",
                    "take the value out, revoke it if it is real, commit, "
                    "and try again. A genuine false alarm carries the "
                    "marker 'secret-scan: allow' on its line"))
        if not findings or all(f["rule"] != "secret" for f in findings):
            for commit, rules in scan_history(repo, sha, tmp):
                findings.append(finding(
                    "stop", "secret-in-history",
                    f"commit {commit[:12]} adds what looks like a secret "
                    f"({', '.join(rules)}) that a later commit hides; "
                    "history would publish it",
                    "revoke the value if it is real, and rebuild your "
                    "unpushed commits without it before landing"))

        stores = os.path.join(tree, "stores")
        bad = False
        for root, _dirs, names in os.walk(stores):
            for name in sorted(names):
                path = os.path.join(root, name)
                if not name.endswith(".md"):
                    continue
                with open(path, encoding="utf-8", errors="replace") as fh:
                    if not fh.read(3) == "---":
                        continue
                errors = validate_entries.check_file(path)
                if errors:
                    bad = True
                    findings.append(finding(
                        "stop", "invalid-entry",
                        f"{os.path.relpath(path, tree)}: "
                        + "; ".join(errors),
                        "fix the named fields (schemas/entry.schema.json), "
                        "then run: python3 tools/validate_entries.py "
                        "stores"))
        if not bad:
            findings += check_index(tree)
    return findings


def check_index(tree):
    try:
        fresh = build_index.build(tree, {})
    except build_index.BuildError as e:
        return [finding(
            "stop", "store-refused", str(e),
            "a personal store stays on its owner's machine; otherwise fix "
            "what the message names, then run: python3 "
            "tools/build_index.py")]
    try:
        with open(os.path.join(tree, "index", "manifest.json"),
                  encoding="utf-8") as fh:
            landed = json.load(fh)
    except (OSError, ValueError):
        landed = {}
    # The builder's own output, read back, so both sides are plain JSON.
    fresh = json.loads(json.dumps(fresh))
    if any(landed.get(k) != fresh.get(k) for k in ("stores", "entries")):
        return [finding(
            "warn", "stale-index",
            "the generated index does not match the stores it describes",
            "run: python3 tools/build_index.py, and commit index/")]
    return []


def check_merge(head, reviewed):
    if not reviewed or not FULL_SHA.match(reviewed):
        return [finding(
            "stop", "merge-without-exact-head",
            "this merge does not name the exact commit that was reviewed, "
            "so a newer, unreviewed one could land",
            "give the full commit id with the merge (gh api: -f sha=<id>; "
            "gh pr merge: --match-head-commit <id>); GitHub then refuses "
            "any other commit")]
    if head and head != reviewed:
        return [finding(
            "stop", "reviewed-head",
            f"the reviewed commit is {reviewed[:12]} but {head[:12]} would "
            "land", "have the commit that will land reviewed first")]
    return []


# ---------------------------------------------------------- write and read

def inside(repo, path):
    rel = os.path.relpath(os.path.realpath(path), os.path.realpath(repo))
    return None if rel.split(os.sep)[0] == os.pardir else \
        rel.replace(os.sep, "/")


def front_matter(text):
    if not text.startswith("---"):
        return None
    try:
        return validate_entries.parse_front_matter(text)
    except ValueError:
        return None


def check_write(repo, path, content):
    rel = inside(repo, path)
    if rel is None:
        return []
    out = []
    with tempfile.TemporaryDirectory(prefix="kh-guard-") as tmp:
        probe = os.path.join(tmp, "new.txt")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write(content)
        rules = sorted({f[2] for f in secret_scan.scan_file(probe)})
    if rules:
        out.append(finding(
            "warn", "secret", f"{rel} would hold what looks like a secret "
            f"({', '.join(rules)}); this repo is public",
            "take the value out now; landing it will be stopped"))
    if rel in ("index/manifest.json", "index/knowledge.sqlite"):
        out.append(finding(
            "warn", "generated-index", f"{rel} is generated, never edited "
            "by hand", "edit the store, then run: python3 "
            "tools/build_index.py"))
    m = re.match(r"stores/([^/]+)/[^/]+\.md$", rel)
    data = front_matter(content) if m else None
    if data and data.get("id"):
        with_id = [e for e in known_entries(repo)
                   if e["id"] == data["id"] and e["store"] == m.group(1)
                   and e["path"] != rel]
        if with_id:
            out.append(finding(
                "warn", "id-taken", f"{data['id']} already exists at "
                f"{with_id[0]['path']}",
                "amend that entry, or take the store's next free number"))
        level = (data.get("confidence") or {}).get("level") \
            if isinstance(data.get("confidence"), dict) else None
        if level == "canonical" and not os.path.exists(path):
            out.append(finding(
                "warn", "self-promotion", "a new entry is marked canonical, "
                "which is earned by someone other than its author "
                "confirming it", "start at experimental, or name the "
                "independent confirmation in the provenance"))
    return out


def known_entries(repo):
    rows = []
    stores = os.path.join(repo, "stores")
    for root, _dirs, names in os.walk(stores):
        for name in names:
            if name.endswith(".md"):
                path = os.path.join(root, name)
                with open(path, encoding="utf-8", errors="replace") as fh:
                    data = front_matter(fh.read())
                if data and data.get("id"):
                    rel = inside(repo, path)
                    rows.append({"id": data["id"], "path": rel,
                                 "store": rel.split("/")[1]})
    return rows


def check_read(repo, path, today=None):
    rel = inside(repo, path)
    if rel is None or not re.match(r"stores/[^/]+/[^/]+\.md$", rel):
        return []
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            data = front_matter(fh.read())
    except OSError:
        return []
    if not data:
        return []
    today = today or datetime.date.today().isoformat()
    status = data.get("status")
    trigger = data.get("trigger")
    if status in ("expired", "demoted-guess"):
        return [finding(
            "warn", "not-current", f"{data.get('id')} is marked {status}",
            "do not rely on it as true; look for what replaced it")]
    if isinstance(trigger, dict) and trigger.get("kind") == "date":
        dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b",
                           str(trigger.get("detail")))
        if dates and max(dates) < today:
            return [finding(
                "warn", "past-re-check", f"{data.get('id')} was due a "
                f"re-check on {max(dates)}",
                "check its source again before relying on it "
                "(docs/staleness.md)")]
    return []


# ------------------------------------------------------------------ events

def is_landing(event):
    return event.get("surface") == "land"


def local_off(repo):
    """Warnings this machine has turned off. Lives inside .git, so it is
    never shared. Stops cannot be turned off here."""
    try:
        path = git(repo, "rev-parse", "--path-format=absolute",
                   "--git-common-dir").strip()
        with open(os.path.join(path, "kh-guard.json"),
                  encoding="utf-8") as fh:
            off = json.load(fh).get("warnings_off", [])
        return set(off) if isinstance(off, list) else set()
    except (OSError, ValueError, RuntimeError, AttributeError):
        return set()


def handle(event, repo):
    try:
        surface = event.get("surface")
        if surface == "land" and event.get("action") == "merge":
            found = check_merge(event.get("head"),
                                event.get("reviewed_head"))
        elif surface == "land":
            found = check_land(repo, event.get("head") or "HEAD",
                               event.get("reviewed_head"))
        elif surface == "write-entry":
            found = check_write(repo, event["path"], event["content"])
        elif surface == "read":
            found = check_read(repo, event["path"])
        else:
            found = [finding("warn", "unknown-event",
                             f"no rule reads the surface {surface!r}",
                             "use land, write-entry or read")]
    except Exception as e:  # noqa: BLE001 - any failure has one meaning
        level = "stop" if is_landing(event) else "warn"
        found = [finding(
            level, "check-could-not-run", f"{type(e).__name__}: {e}",
            "nothing was checked. Fix the cause, or run python3 "
            "tools/gates.py by hand to see it")]
    off = local_off(repo) if found else set()
    return decide([f for f in found
                   if f["level"] == "stop" or f["rule"] not in off])


def render(decision):
    return "\n".join(
        f"{f['level'].upper()} ({f['rule']}): {f['reason']}.\n"
        f"  Way back: {f['recovery']}." for f in decision["findings"])


def pre_push(repo, stdin):
    findings = []
    for line in stdin.read().splitlines():
        parts = line.split()
        if len(parts) != 4 or ZERO.match(parts[1]):
            continue  # a deletion lands nothing
        findings += handle({"surface": "land", "head": parts[1]},
                           repo)["findings"]
    return decide(findings)


def main(argv):
    repo = os.path.dirname(HERE)
    mode = argv[0] if argv else ""
    if mode == "land":
        event = {"surface": "land"}
        rest = argv[1:]
        while rest:
            if len(rest) < 2 or rest[0] not in ("--head", "--reviewed"):
                print(__doc__, file=sys.stderr)
                return 2
            event["head" if rest[0] == "--head" else "reviewed_head"] = \
                rest[1]
            rest = rest[2:]
        decision = handle(event, repo)
    elif mode == "event":
        try:
            event = json.load(sys.stdin)
            if not isinstance(event, dict):
                raise ValueError("the envelope is not an object")
        except ValueError as e:
            print(json.dumps(decide([finding(
                "stop", "unreadable-event", str(e),
                "send one JSON object with a surface field")])))
            return 2
        decision = handle(event, repo)
        print(json.dumps(decision))
        return 2 if decision["decision"] == "stop" else 0
    elif mode == "pre-push":
        decision = pre_push(repo, sys.stdin)
    else:
        print(__doc__, file=sys.stderr)
        return 2
    text = render(decision)
    if text:
        print(text, file=sys.stderr)
    print(f"guard: {decision['decision']}", file=sys.stderr)
    return 2 if decision["decision"] == "stop" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
