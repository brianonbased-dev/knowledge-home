---
id: FIXTURE-FUTURE-DATE
class: NEGATIVE
provenance:
  type: ruling
  ref: "Joseph's ruling on the graded specimen, main chat 2026-11-28 10:35 MST"
  date: 2031-01-01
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

Validator fixture — this entry must FAIL validation: its provenance date is
2031-01-01, in the future. Provenance claims a past act (here, a ruling that
already happened), so an entry cannot stand on a source dated after today.
The entry is otherwise the valid fixture, unchanged: the future date is the
only defect, and it is the defect the selftest plants for issue #67.
