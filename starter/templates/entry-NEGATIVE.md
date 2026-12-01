---
id: REPLACE.G.02
class: NEGATIVE
provenance:
  type: document
  ref: "REPLACE — where the killed claim was proposed and where the test is recorded"
  date: 2026-01-01
trigger:
  kind: dependency
  detail: "REPLACE — what would reopen this question: the change in conditions under which the killing test no longer governs"
confidence:
  score: 0.5
  importance: 5
  level: experimental
killing_test:
  test: "REPLACE — the test that killed the claim"
  data: "REPLACE — the data it ran on: which set, how many, when"
  result: "REPLACE — what the test measured"
status: active
---

**REPLACE.G.02**: REPLACE — the claim that was tested and died,
in one line.

REPLACE — what was proposed, what the test did, and what it
measured, in as few lines as carry it. This entry locks hardest
on purpose: its job is to stop the future re-proposing the claim.
The killing test above is what makes the lock honest instead of
superstition — a later reader reopens the question deliberately
by naming why that test no longer governs.

<!-- NEGATIVE = a dead end. The validator refuses a NEGATIVE
without its killing test and data: a negative without them blocks
forever and teaches nothing. On the confidence ladder: a NEGATIVE
whose killing test is a recorded measurement may be marked
canonical on that measurement (the measurement is the independent
confirmation); a NEGATIVE resting on argument alone stays
experimental. -->
