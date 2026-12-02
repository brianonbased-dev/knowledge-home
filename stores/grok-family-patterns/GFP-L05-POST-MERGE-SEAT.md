---
id: GFP-L05-POST-MERGE-SEAT
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when the 24-hour post-merge second-seat rule or the CLEAR / CLEAR-with-notes / BLOCK scale is superseded"
confidence:
  score: 0.7
  importance: 8
  level: experimental
dependencies: [post-merge-review]
status: active
---

**GFP-L05-POST-MERGE-SEAT**: After an ungated merge, a second seat does a read-only review within 24 hours.

When a merge can land without the usual required checks, a different agent reviews the merged result within 24 hours, read-only. The review is filed as CLEAR, CLEAR-with-notes, or BLOCK. CLEAR-with-notes records issues that do not require a revert. BLOCK means the merge should not stay as landed; the revert or follow-up is held for the human's go. The second seat does not merge, deploy, or rewrite the change under review.
