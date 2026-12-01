---
id: FIXTURE-NEG-INVERSION
class: NEGATIVE
provenance:
  type: ruling
  ref: "Joseph's ruling on the graded specimen, main chat 2026-11-28 10:35 MST"
  date: 2026-11-28
trigger:
  kind: dependency
  detail: "re-read if the wedge's construction or the mark schedule changes"
confidence:
  score: 0.9
  importance: 8
  level: canonical
dependencies: [wedge-tilt-series, window-marks]
killing_test:
  test: "counterfactual mark-read count on the motivating specimen, both windows, both assets"
  data: "2026-11-28 10:00-10:30 MST windows, Live Window record; inversion matched settlement 4/20 mark-reads vs the wedge's 16/20"
  result: "inversion rejected; wins only the carry-over segment it was invented to fix"
status: active
---

Validator fixture — a valid NEGATIVE entry, also serving as the format example.
The case is real: inverting the wedge was proposed and killed on the count named
in the killing test above. A NEGATIVE without that test would block the idea
forever; with it, a later reader can deliberately reopen the question when the
wedge or the marks change.
