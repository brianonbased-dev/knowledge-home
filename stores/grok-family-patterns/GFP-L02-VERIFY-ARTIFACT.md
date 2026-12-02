---
id: GFP-L02-VERIFY-ARTIFACT
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when the verify-relayed-claims rule in doctrine/knowledge-lifetime.md is amended or superseded"
confidence:
  score: 0.7
  importance: 8
  level: experimental
dependencies: [doctrine/knowledge-lifetime.md]
status: active
---

**GFP-L02-VERIFY-ARTIFACT**: Verify the artifact, not the paste — check its hash or HEAD.

When a claim is about a file, a commit, or a repo state, confirm the artifact itself: the hash, or HEAD. Do not treat a pasted excerpt, a screenshot, or a relayed summary as the artifact.

This entry applies the verify-relayed-claims rule already in this repo (`doctrine/knowledge-lifetime.md`). It does not restate that rule.
