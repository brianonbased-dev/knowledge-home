"""The guard's fault corpus: each rule against a planted fault it must
catch and the repaired case it must allow. Runs on a scratch copy of this
repository with its own git history; nothing here touches the real one."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = "x" + "ai-" + "A1b2C3d4" * 8  # made up, joined at run time
ENTRY = """---
id: {id}
class: {cls}
provenance:
  type: observation
  ref: "guard corpus"
  date: 2026-12-02
trigger:
  kind: {kind}
  detail: "{detail}"
confidence:
  score: 0.5
  level: {level}
status: {status}
---

# A made-up entry for the guard's own tests

Class: {cls}.
"""


def entry(**kw):
    base = dict(id="W.TEST.01", cls="LOCK", kind="supersede",
                detail="re-read when superseded", level="experimental",
                status="active")
    base.update(kw)
    return ENTRY.format(**base)


class GuardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="guard-test-")
        cls.base = os.path.join(cls.tmp, "base")
        skip = shutil.ignore_patterns(".git", "__pycache__")
        shutil.copytree(ROOT, cls.base, ignore=skip)
        cls.env = {k: v for k, v in os.environ.items()
                   if not k.startswith("GIT_")}
        cls.env.update(PYTHONDONTWRITEBYTECODE="1",
                       GIT_CONFIG_GLOBAL=os.devnull,
                       GIT_CONFIG_NOSYSTEM="1",
                       GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@invalid",
                       GIT_COMMITTER_NAME="t",
                       GIT_COMMITTER_EMAIL="t@invalid")
        cls.run_in(cls.base, "git", "init", "-q", "-b", "main")
        cls.run_in(cls.base, "git", "remote", "add", "origin",
                   "https://example.invalid/owner/knowledge-home.git")
        cls.run_in(cls.base, sys.executable, "tools/build_index.py")
        cls.run_in(cls.base, "git", "add", "-A")
        cls.run_in(cls.base, "git", "commit", "-qm", "base")
        cls.run_in(cls.base, "git", "update-ref",
                   "refs/remotes/origin/main", "HEAD")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp)

    @classmethod
    def run_in(cls, cwd, *cmd, stdin="", ok=True):
        done = subprocess.run(cmd, cwd=cwd, env=cls.env, input=stdin,
                              capture_output=True, text=True)
        if ok and done.returncode:
            raise AssertionError(f"{cmd}: {done.stdout}{done.stderr}")
        return done

    def setUp(self):
        self.repo = os.path.join(self.tmp, "work")
        shutil.copytree(self.base, self.repo)
        self.addCleanup(shutil.rmtree, self.repo)

    def write(self, rel, text):
        path = os.path.join(self.repo, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path

    def git(self, *args):
        return self.run_in(self.repo, "git", *args).stdout.strip()

    def commit(self, index=True):
        if index:
            self.run_in(self.repo, sys.executable, "tools/build_index.py",
                        ok=False)
        self.git("add", "-A")
        self.git("commit", "-qm", "change")
        return self.git("rev-parse", "HEAD")

    def event(self, **envelope):
        done = self.run_in(self.repo, sys.executable, "tools/guard.py",
                           "event", stdin=json.dumps(envelope), ok=False)
        out = json.loads(done.stdout)
        self.assertEqual(done.returncode,
                         2 if out["decision"] == "stop" else 0)
        for f in out["findings"]:
            self.assertTrue(f["reason"] and f["recovery"], f)
        return out["decision"], [f["rule"] for f in out["findings"]]

    def land(self, **kw):
        return self.event(surface="land", **kw)

    def claude(self, tool, **given):
        done = self.run_in(self.repo, sys.executable,
                           "tools/guard_claude.py", stdin=json.dumps(
                               {"tool_name": tool, "tool_input": given,
                                "cwd": self.repo}))
        if not done.stdout:
            return "allow", ""
        out = json.loads(done.stdout)["hookSpecificOutput"]
        if out.get("permissionDecision") == "deny":
            return "stop", out["permissionDecisionReason"]
        return "warn", out["additionalContext"]

    def bash(self, command):
        return self.claude("Bash", command=command)

    # landing ----------------------------------------------------------
    def test_clean_landing_allowed(self):
        self.write("docs/new.md", "plain words\n")
        self.commit()
        self.assertEqual(self.land(), ("allow", []))

    def test_secret_stops_then_repair_in_place_still_stops(self):
        path = self.write("docs/new.md", KEY + "\n")
        self.commit()
        self.assertEqual(self.land(), ("stop", ["secret"]))
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("gone\n")
        self.commit()
        self.assertEqual(self.land(), ("stop", ["secret-in-history"]))
        # The way back: rebuild the unpushed commits without it.
        self.git("reset", "--soft", "origin/main")
        self.git("commit", "-qm", "rebuilt")
        self.assertEqual(self.land(), ("allow", []))

    def test_secret_in_commit_message_stops(self):
        self.write("docs/new.md", "plain\n")
        self.git("add", "-A")
        self.git("commit", "-qm", "use " + KEY)
        # A message is not a diff: a list item is no removed line.
        for lead in ("", "- ", "+ ", "@@ ", "* "):
            with self.subTest(lead=lead):
                self.git("commit", "-q", "--amend", "-m",
                         "change\n\n" + lead + KEY)
                self.assertEqual(self.land(),
                                 ("stop", ["secret-in-history"]))
        self.git("commit", "-q", "--amend", "-m", "change\n\n- plain item")
        self.assertEqual(self.land(), ("allow", []))

    def test_uncommitted_secret_is_not_what_lands(self):
        self.write("docs/new.md", KEY + "\n")
        self.assertEqual(self.land(), ("allow", []))

    def test_secret_hidden_by_export_ignore_stops(self):
        self.write(".gitattributes", "docs/new.md export-ignore\n")
        self.write("docs/new.md", KEY + "\n")
        self.commit()
        self.assertEqual(self.land(), ("stop", ["secret"]))

    def test_invalid_entry_stops(self):
        self.write("stores/example/w-new.md",
                   entry().replace("status: active\n", ""))
        self.commit()
        self.assertEqual(self.land(), ("stop", ["invalid-entry"]))
        self.write("stores/example/w-new.md", entry())
        self.commit()
        self.assertEqual(self.land(), ("allow", []))

    def test_personal_store_stops(self):
        self.write("stores/mine/README.md",
                   "tier: personal\nvisibility: public\n")
        self.commit()
        self.assertEqual(self.land(), ("stop", ["store-refused"]))

    def test_stale_index_warns(self):
        self.write("stores/example/w-new.md", entry())
        self.commit(index=False)
        self.assertEqual(self.land(), ("warn", ["stale-index"]))

    def test_reviewed_head(self):
        old = self.git("rev-parse", "HEAD")
        self.write("docs/new.md", "newer\n")
        new = self.commit()
        self.assertEqual(self.land(reviewed_head=old),
                         ("stop", ["reviewed-head"]))
        self.assertEqual(self.land(reviewed_head=new), ("allow", []))

    def test_unknown_head_fails_closed(self):
        self.assertEqual(self.land(head="no-such-branch"),
                         ("stop", ["check-could-not-run"]))

    def test_merge_needs_exact_head(self):
        sha = self.git("rev-parse", "HEAD")
        self.assertEqual(self.land(action="merge")[0], "stop")
        self.assertEqual(self.land(action="merge",
                                   reviewed_head=sha[:12])[0], "stop")
        self.assertEqual(self.land(action="merge", reviewed_head=sha,
                                   head="0" * 40)[0], "stop")
        self.assertEqual(self.land(action="merge", reviewed_head=sha)[0],
                         "allow")

    # writing and reading ----------------------------------------------
    def test_write_warnings(self):
        def w(rel, text):
            return self.event(surface="write-entry", content=text,
                              path=os.path.join(self.repo, rel))
        self.assertEqual(w("docs/a.md", KEY), ("warn", ["secret"]))
        self.assertEqual(w("docs/a.md", "plain"), ("allow", []))
        self.assertEqual(w("index/manifest.json", "{}"),
                         ("warn", ["generated-index"]))
        new = "stores/example/w-new.md"
        self.assertEqual(w(new, entry(level="canonical")),
                         ("warn", ["self-promotion"]))
        self.assertEqual(w(new, entry()), ("allow", []))
        self.write("stores/example/w-first.md", entry())
        self.assertEqual(w(new, entry()), ("warn", ["id-taken"]))
        self.assertEqual(w("stores/muse-lessons/w-new.md", entry()),
                         ("allow", []))  # ids are per store
        self.assertEqual(self.event(
            surface="write-entry", content=KEY, path="/tmp/elsewhere.md"),
            ("allow", []))

    def test_read_warnings(self):
        def r(**kw):
            path = self.write("stores/example/w-new.md", entry(**kw))
            return self.event(surface="read", path=path)
        self.assertEqual(r(), ("allow", []))
        self.assertEqual(r(status="expired"), ("warn", ["not-current"]))
        self.assertEqual(r(status="demoted-guess"),
                         ("warn", ["not-current"]))
        self.assertEqual(r(cls="DATE", kind="date", detail="2026-12-03"),
                         ("warn", ["past-re-check"]))
        self.assertEqual(r(cls="DATE", kind="date", detail="2999-01-01"),
                         ("allow", []))

    def test_machine_may_silence_warnings_not_stops(self):
        with open(os.path.join(self.repo, ".git", "kh-guard.json"), "w",
                  encoding="utf-8") as fh:
            json.dump({"warnings_off": ["stale-index", "secret"]}, fh)
        self.write("stores/example/w-new.md", entry())
        self.commit(index=False)
        self.assertEqual(self.land(), ("allow", []))
        self.write("docs/new.md", KEY)
        self.commit()
        self.assertEqual(self.land(), ("stop", ["secret"]))

    def test_unknown_event(self):
        self.assertEqual(self.event(surface="tea")[0], "warn")
        done = self.run_in(self.repo, sys.executable, "tools/guard.py",
                           "event", stdin="not json", ok=False)
        self.assertEqual(done.returncode, 2)

    # git's own hook, the door every family shares ---------------------
    def test_git_pre_push(self):
        bare = os.path.join(self.repo, ".git", "elsewhere.git")
        self.run_in(self.repo, "git", "init", "-q", "--bare", bare)
        self.git("config", "core.hooksPath", ".githooks")

        def push(*refs):
            return self.run_in(self.repo, "git", "push", bare, *refs,
                               ok=False)
        self.write("docs/new.md", "plain\n")
        self.commit()
        self.assertEqual(push("HEAD:refs/heads/x").returncode, 0)
        self.write("docs/new.md", KEY + "\n")
        self.commit()
        done = push("HEAD:refs/heads/x")
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("Way back", done.stderr)
        self.assertEqual(push(":refs/heads/x").returncode, 0)

    # Claude Code's adapter --------------------------------------------
    def test_claude_push_forms(self):
        self.write("docs/new.md", KEY + "\n")
        self.commit()
        self.git("branch", "bad")
        self.git("reset", "-q", "--hard", "origin/main")
        for cmd in ("git push -u origin bad", "git push origin bad:other",
                    "git push origin +bad", "echo hi; git push origin bad",
                    f"cd / && git -C {self.repo} push origin bad",
                    "X=1 git push origin bad 2>&1 | tail -3",
                    "for i in 1 2; do git push origin bad; done",
                    "git \\\n push origin bad",
                    "git push -o ci.skip origin bad > log.txt"):
            kind, text = self.bash(cmd)
            self.assertEqual(kind, "stop", cmd)
            self.assertIn("(secret)", text, cmd)
        for cmd in ("git push", "git push origin HEAD", "git push origin main",
                    "git push origin :bad", "git push origin --delete bad",
                    "git push --dry-run origin bad", "git status",
                    "git push -u origin main 2>&1 | tail -3",
                    "echo 'then git push origin bad'",
                    "cat > f <<'EOF'\nit's git push origin bad\nEOF",
                    "cd /tmp && git push origin bad"):
            self.assertEqual(self.bash(cmd)[0], "allow", cmd)

    def test_claude_push_that_cannot_be_checked(self):
        for cmd in ("git commit -am x && git push", "git push --all",
                    "git merge other; git push origin main",
                    "git push origin main 'unclosed"):
            self.assertEqual(self.bash(cmd)[0], "stop", cmd)
        self.assertEqual(self.bash(
            "git push origin main && git checkout main")[0], "allow")

    def test_claude_merge(self):
        sha = "a" * 40
        api = "gh api -X PUT repos/owner/knowledge-home/pulls/9/merge"
        self.assertEqual(self.bash(api)[0], "stop")
        self.assertEqual(self.bash("gh pr merge 9 --squash")[0], "stop")
        self.assertEqual(self.bash(f"{api} -f sha={sha}")[0], "allow")
        self.assertEqual(self.bash(
            f"gh pr merge 9 --match-head-commit {sha}")[0], "allow")
        self.assertEqual(self.bash(
            "gh api repos/owner/knowledge-home/pulls/9/merge")[0], "allow")
        self.assertEqual(self.bash(
            "gh api -X PUT repos/owner/other/pulls/9/merge")[0], "allow")

    def test_claude_edit_is_read_as_the_result(self):
        path = self.write("stores/example/w-new.md", entry())
        self.write("stores/example/w-other.md", entry(id="W.TEST.02"))
        self.assertEqual(self.claude(
            "Edit", file_path=path, old_string="W.TEST.01",
            new_string="W.TEST.02")[0], "warn")
        self.assertEqual(self.claude(
            "Edit", file_path=path, old_string="W.TEST.01",
            new_string="W.TEST.03")[0], "allow")
        self.assertEqual(self.claude("Read", file_path=path)[0], "allow")

    def test_claude_broken_guard_still_stops_a_push(self):
        for broken in ("PATTERNS = None\n", "def (\n"):
            self.write("tools/secret_scan.py", broken)
            self.assertEqual(self.bash("git push origin main")[0], "stop")
        self.assertEqual(self.bash("ls")[0], "warn")


if __name__ == "__main__":
    unittest.main()
