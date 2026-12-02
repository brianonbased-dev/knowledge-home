---
id: GFP-L07-GATES-MERGE
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when the merge-gate policy or the fast-lane / slow-lane split is superseded"
confidence:
  score: 0.7
  importance: 8
  level: experimental
dependencies: [merge-gates]
status: active
---

**GFP-L07-GATES-MERGE**: Gates merge, not authors. Fast lane for docs and tests; slow lane for auth, money, config, and publishing.

Who wrote the change does not decide whether it may merge. The gate does. Documentation and tests can take a fast lane. Changes that touch authentication, money, configuration, or publishing take a slow lane: they wait on the written checks and on the human's go where the standing policy says so. A fast-lane path is not a bypass for a slow-lane change.
