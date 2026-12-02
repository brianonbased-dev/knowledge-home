---
id: GFP-L06-OWNER-BYPASS
class: LOCK
provenance:
  type: observation
  ref: "Chief of Staff observation, 2026-12-02 — a public-safe Grok-family operating pattern, approved for publication in Knowledge Home the same date."
  date: 2026-12-02
trigger:
  kind: supersede
  detail: "re-read when branch-protection bypass rules or the actor's credential class changes"
confidence:
  score: 0.7
  importance: 8
  level: experimental
dependencies: [branch-protection]
status: active
---

**GFP-L06-OWNER-BYPASS**: Required checks that the owner credential can bypass are decorative. Fix the credential, not the process.

A required status check that an owner or admin credential can skip does not actually protect the branch. Tightening the process while the same credential can still bypass it leaves the check decorative. The fix is to stop using a privileged credential for the actor that lands changes, or to drop the bypass, so the check has to run.
