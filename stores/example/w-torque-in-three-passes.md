---
id: W.EXAMPLE.01
class: LOCK
provenance:
  type: document
  ref: "Model 7 service manual, section 4.2 (torque sequence), carried in the shop since 2024"
  date: 2026-11-28
trigger:
  kind: supersede
  detail: "re-read when the service manual's torque sequence is revised"
confidence:
  score: 0.95
  importance: 8
  level: canonical
dependencies: [model-7-service-manual]
status: active
---

**W.EXAMPLE.01**: Torque the head bolts in three passes, never to
full spec in one.

- A single pass seats the gasket unevenly: the first bolts reach
  spec on a gasket that later bolts then compress further, so the
  early bolts end under-torqued on a surface that reads as done.
- Three passes — a third, two-thirds, full spec, in the manual's
  spiral order — compress the gasket evenly, so the final pass
  measures clamping, not gasket travel.

**Impact:** Any head-gasket job in this shop is a three-pass job;
a one-pass job is redone, not inspected harder.
