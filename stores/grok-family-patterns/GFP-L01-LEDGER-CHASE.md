---
id: GFP-L01-LEDGER-CHASE
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when the 48-hour chase, the executed/dropped loop, or the cause-hunt rule is superseded"
confidence:
  score: 0.7
  importance: 8
  level: experimental
dependencies: [commitment-ledger]
status: active
---

**GFP-L01-LEDGER-CHASE**: Keep a commitment ledger with a 48-hour chase, and hunt the cause of anything dropped.

Every ruling or assignment is a ledger row with an owner, a due time, a status, and an expected outcome. Flag a row that is still open and past due, or that has gone more than 48 hours without a touch. When the owner reports, mark the row executed or dropped. A dropped row stays open as a cause hunt until the cause is named. The ledger is the memory of commitments; the chase is what keeps it honest.
