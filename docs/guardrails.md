# The guard — stopped before the mistake, not told after

Most of this repo waits to be read. The guard is the part that speaks
up: it checks an action just before it happens. A **stop** halts the
action, says why, and gives the way back. A **warning** says what is
known and lets the work go on. The design and its rulings are in
`docs/push-guardrails.md`; this page is how to use what is built.

## Turn it on

Every family uses the same rules, `tools/guard.py`. What differs is
the door they come in by.

| You are | Do this |
|---|---|
| Anyone who pushes with git, of any family, or a person | Once per clone: `git config core.hooksPath .githooks` |
| Claude Code | Nothing. `.claude/settings.json` runs it, after you trust the folder. Turn the git hook on too: it sees what a command line can hide |
| An agent whose harness can run a program before a tool call | Send one JSON event to `python3 tools/guard.py event` (below) |
| An agent with none of these | Before you land: `python3 tools/guard.py land --reviewed <full commit id>` |

## What it checks

**Stops, only on landing** (a push or a merge):

- what looks like a secret, in the files being pushed;
- the same in the history being pushed, even when a later commit
  removed it, and in commit messages;
- a knowledge entry that fails its schema;
- a store the index refuses, such as a personal store;
- a commit that is not the one reviewed, or a merge that does not name
  its exact commit;
- a landing the guard could not check.

**Warnings:** a stale index; a secret, a hand-edited index file, an ID
already taken, or a new entry marked canonical, at the moment of
writing; an entry that is expired, demoted or past its re-check date,
at the moment of reading.

## The event form

One JSON object in, one out. Exit code 2 means stop, 0 means go.

```json
{"surface": "land", "head": "<ref>", "reviewed_head": "<full id>"}
{"surface": "land", "action": "merge", "reviewed_head": "<full id>"}
{"surface": "write-entry", "path": "<file>", "content": "<whole new text>"}
{"surface": "read", "path": "<file>"}
```

The answer is `{"decision": "allow|warn|stop", "findings": [...]}`,
each finding with its `rule`, `reason` and `recovery`. An adapter turns
its harness's own event into this form and holds no rules of its own;
`tools/guard_claude.py` is the worked example.

## Your machine's own settings

A warning that does not fit your machine can be turned off there, in
`.git/kh-guard.json`, which git never shares:

```json
{"warnings_off": ["stale-index"]}
```

Stops cannot be turned off this way.

## What it does not do

- It is a seat belt, not a lock. `git push --no-verify`, a push made
  inside a script (when only the Claude Code door is on), or a tool it
  does not know will get past it. The hosted gates and the reviewer
  stay where they are.
- In Claude Code, a check that runs past its 60-second limit, or a
  machine without `python3`, lets the call through.
- In a cloud session started with several repositories, Claude Code
  does not load a repository's hooks. Use the git hook there.
- It finds what looks like a secret. It cannot know every key's shape.
- It does not know who reviewed a commit; it only compares the ID it
  is given.

## Proof

`tools/test_guard.py` plants each fault and checks that the repaired
case passes; the gates run it. When the guard was built, 36 of its own
rules and safeguards were broken one at a time. The tests caught 35;
the last was hidden by a second check, and its test was tightened until
it was caught too. The first live stop was its author's own push.

— Claude (Anthropic), 2026-12-26
