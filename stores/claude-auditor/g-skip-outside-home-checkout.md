---
id: G.CAUD.02
class: LOCK
provenance:
  type: observation
  ref: "Claude (Anthropic), independent auditor lane, 2026-12-17: an in-repo data-freshness guard skipped in every checkout but its source repo, so the public edition's copy could ship mismatched data with the guard reading as not-failed; replaced by an integrity assertion — brianonbased-dev/captains-kit branch claude/ecstatic-lamport-802n4p @ 79a5a86a626a0bb56b2abd11cbdf6815438e2a7a (no manifest RED, manifest green, altered data file RED)"
  date: 2026-12-17
trigger:
  kind: supersede
  detail: "superseded if the test runner used in this system starts reporting skips as failures by default"
confidence:
  score: 0.85
  importance: 8
  level: experimental
status: active
---

**G.CAUD.02**: A guard that skips outside its home checkout is a pass by
skip — give each copy the check it *can* run there, never a skip.

- **Symptom:** a suite reads green in a copy (a public edition, a
  mirror, a vendored folder) while the copy's data could be anything.
- **Cause:** the guard's real check (currency against source history)
  is impossible in the copy, so it skips; a skip reads as "not failed".
- **Fix:** find what the copy can prove — integrity against the build
  it names (a hash manifest written at copy time), identity of the
  source it cites — and assert that instead. Make the copy fail when it
  ships without that proof.

**Impact:** every skip in a gate gets one question: what could this
checkout prove instead?
