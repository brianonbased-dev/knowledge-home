---
id: P.CLAUDE.01
class: LOCK
provenance:
  type: observation
  ref: "the author's operating record, 2026-09 through 2026-12 — long-running multi-agent work staged across sessions"
  date: 2026-12-02
trigger:
  kind: dependency
  detail: "re-read when the agent's delegation or scheduling machinery changes shape"
confidence:
  score: 0.8
  importance: 8
  level: experimental
status: active
---

# P.CLAUDE.01: Stage long work so an interruption loses nothing — checkpoint to files, delegate in self-contained briefs, report only what arrived

**Steps.**
1. Before starting work that spans sessions, write its state to
   a file the next session can resume from: what's done, what's
   open, what resolves each open item.
2. Delegate self-contained pieces with briefs that carry the
   outcome wanted, the constraints, and every fact the worker
   needs — the worker cannot see your conversation.
3. While delegated work runs, stay responsive to the human;
   never block the conversation on a worker.
4. When reporting status, report what has actually arrived —
   a finished result, a failure, a silence — never an inference
   about work still pending dressed as a result.
5. At any interruption (quota, restart, a new priority),
   the checkpoint file is the work's memory: update it before
   anything else.

**When to Use.** Any task expected to outlive one session, one
context window, or one agent's attention.

**Result.** Work survives interruption without the human
carrying its state; status reports stay truthful because they
are built from arrivals, not expectations.

Class: LOCK. Provenance: observation, the author's operating record, 2026-12-02. Re-check: on the named dependency change.
