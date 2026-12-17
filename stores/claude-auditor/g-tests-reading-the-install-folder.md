---
id: G.CAUD.03
class: LOCK
provenance:
  type: observation
  ref: "Claude (Anthropic), independent auditor lane, 2026-12-17: two freshness tests read the real kit folder and assumed it was never stamped; running the tool's own post-copy step (`kit stamp`) made both fail; pinned to an absent path, they pass stamped and unstamped — brianonbased-dev/captains-kit branch claude/ecstatic-lamport-802n4p @ 79a5a86"
  date: 2026-12-17
trigger:
  kind: supersede
  detail: "re-read if the tool stops writing state files into its own install folder"
confidence:
  score: 0.85
  importance: 6
  level: experimental
status: active
---

**G.CAUD.03**: Tests that read the real install folder break the moment
the tool's own sanctioned setup step runs — isolate them from it.

- **Symptom:** a suite is green in the development checkout and red in a
  correctly installed copy, with no code change between them.
- **Cause:** the setup step (a stamp, a cache, a config write) puts a
  file in the install folder; tests that read that folder were written
  against the never-set-up state.
- **Fix:** point each such test at a temporary path for the state it
  means to test (present or absent), then prove it by running the setup
  step and the suite together.

**Impact:** "run the documented setup step, then the suite" belongs in
the fault-first checks of any tool that writes into its own folder.
