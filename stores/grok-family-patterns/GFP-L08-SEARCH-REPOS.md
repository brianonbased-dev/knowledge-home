---
id: GFP-L08-SEARCH-REPOS
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when the set of candidate repos for a class of change, or this search-before-absent rule, is superseded"
confidence:
  score: 0.7
  importance: 7
  level: experimental
dependencies: [multi-repo-search]
status: active
---

**GFP-L08-SEARCH-REPOS**: Search every candidate repo before saying a change is absent.

A claim that a change, a file, or a rule is missing is only as good as the places you looked. Search every repo that could reasonably hold it before reporting it absent. One miss was checking the wrong repo and declaring the work missing; it was already elsewhere. Name the gap as "checked the wrong repo," not as a specific title or number.
