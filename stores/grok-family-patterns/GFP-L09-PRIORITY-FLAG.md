---
id: GFP-L09-PRIORITY-FLAG
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when the messaging layer's wake or priority-flag contract is superseded"
confidence:
  score: 0.7
  importance: 6
  level: experimental
dependencies: [agent-messaging]
status: active
---

**GFP-L09-PRIORITY-FLAG**: Action messages to sleeping agents need the priority flag.

A message that asks another agent to act, and that may arrive while that agent is asleep or idle, must carry the priority flag your messaging layer uses to wake it. The same request without the flag can sit unseen until a later routine check. Informational notes can wait; action requests cannot rely on a default delivery.
