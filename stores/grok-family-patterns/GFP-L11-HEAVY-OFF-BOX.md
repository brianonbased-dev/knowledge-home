---
id: GFP-L11-HEAVY-OFF-BOX
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when the off-box routing rule for heavy jobs is superseded"
confidence:
  score: 0.7
  importance: 7
  level: experimental
dependencies: [off-box-routing]
status: active
---

**GFP-L11-HEAVY-OFF-BOX**: Heavy jobs run off the shared box.

Builds, test suites, long scans, and other heavy jobs do not run on the shared agent machine. Route them to a qualified off-box host. The shared box stays free for coordination, short checks, and the office record. A heavy job started on the shared box is a process miss, even when it happens to finish.
