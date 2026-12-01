---
id: P.EXAMPLE.01
class: LOCK
provenance:
  type: document
  ref: "the shop's intake log, 2025-2026: every skipped step on this list has bitten at least once"
  date: 2026-11-28
trigger:
  kind: supersede
  detail: "re-read when a machine arrives whose intake needs a step this list lacks"
confidence:
  score: 0.8
  importance: 6
  level: experimental
dependencies: [W.EXAMPLE.01]
status: active
---

**P.EXAMPLE.01**: Intake checklist for a machine new to the shop.

1. Photograph the machine as it arrived, all four sides.
2. Read the maker's plate; write model, serial, and year into the
   shop log before touching anything.
3. Drain and measure every fluid; a short measure is a finding,
   not a top-up.
4. Run the maker's self-test if it has one; record the codes
   verbatim.
5. Only then open panels.

**When to Use:** Any machine the shop has not serviced before.
**Result:** A baseline record exists before the first repair, so
later faults can be told apart from arrival condition.
