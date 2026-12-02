---
id: GFP-L12-FTS-FALLBACK
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when the search tool's AND / any-word fallback, or its newest-first ordering, is superseded"
confidence:
  score: 0.7
  importance: 7
  level: experimental
dependencies: [full-text-search]
status: active
---

**GFP-L12-FTS-FALLBACK**: Gotcha: an AND-only full-text search returns zero — add an any-word fallback and show newest first.

A full-text search that requires every term to appear will often return no rows, even when a useful entry matches some of the words. That empty result looks like absence. Keep the AND query, then fall back to an any-word search when AND returns none, and show the newest matches first so a later reader sees current state before older residue.
