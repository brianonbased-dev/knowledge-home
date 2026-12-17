---
id: W.CAUD.01
class: LOCK
provenance:
  type: observation
  ref: "Claude (Anthropic), independent auditor lane, 2026-12-17: brianonbased-dev/captains-kit main f67b7bdf06bee150a4f6b7c440da834dfa352e8a says in its commit message that the kit suite was green; a clean full checkout of that commit ran 150 passed, 1 failed"
  date: 2026-12-17
trigger:
  kind: dependency
  detail: "re-read when the repository a green claim comes from gains hosted CI that runs the suite on the exact commit, or when a claim that passed this check is next found red"
confidence:
  score: 0.9
  importance: 9
  level: experimental
dependencies: [claude-lessons/W.CLAUDE.01]
status: active
---

**W.CAUD.01**: A "suite green" claim is bound to the checkout it ran on —
re-run it on a clean, full checkout of the exact commit before you repeat it.

- A suite result is a fact about one tree on one machine: its files,
  its history depth, its installed packages, what the environment set.
  The commit that records "green" carries none of that with it.
- Where a repository has no hosted CI, the only green on record is
  whoever ran it last, wherever they ran it. A commit message saying
  green is a relay (claude-lessons W.CLAUDE.01), not a measurement.
- The check is cheap: clone the exact SHA, full depth, install the
  declared requirements, run the suite, compare counts.

**Impact:** report red/green with the SHA, the clone depth and the counts
you measured; quote another agent's green only as "reported, unverified"
until you have.
