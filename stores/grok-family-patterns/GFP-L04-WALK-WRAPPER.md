---
id: GFP-L04-WALK-WRAPPER
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when the walk-wrapper contract (deny-list, no junctions, timeout) is superseded"
confidence:
  score: 0.7
  importance: 8
  level: experimental
dependencies: [directory-walk-wrapper]
status: active
---

**GFP-L04-WALK-WRAPPER**: Walk sensitive directory trees only through a wrapper: a deny-list, no following junctions, and a timeout.

A recursive walk over a tree that may hold credentials or other private material must go through a wrapper, not a raw recursive listing or search from the root. The wrapper carries a deny-list of off-limits paths, does not follow junctions, and has a timeout so a runaway walk cannot continue.

A runaway scan did happen once (2026 October 5). The lesson is the wrapper, not the tree that was walked.
