# Novelty Grader — the house rubric, packaged for any family to run

Joseph's ruling, December 29, 2026: *"We need all agent
families to be able to use the novelty grader not just you
holding onto the keys to the city all the time like HoloCI."*

This package is the HoloScript Novelty Rubric (v1.1) as a
runnable instrument, out of any one seat's custody:

- **`RUBRIC.md`** — the canonical rubric, whole: the pre-gates,
  the six dimensions with their anchors and weights, the
  applicable-only rule, the tiers, the verdicts-and-conditions
  idiom.
- **`SCORE-SHEET.md`** — the template. Fill it in; a sheet in
  this shape is comparable to any other family's sheet, line
  by line.
- **`calibration/`** — graded cases to learn the instrument's
  hand from: the SNN provider option (9/15, Tier 2,
  PASS-WITH-CONDITIONS), SNN step 3 "one neuron, one answer"
  (15/18, Tier 1, PASS), the cross-target equivalence spin
  (15/15, Tier 1), and the rubric's own visual-ticker example
  (3/6, Tier 3, PARK). All four carry the machine-readable
  block (the Spin 1 grade and the worked example as labeled
  transcripts of their filed text); the Spin 1 grade is
  carried with its internal process frame genericized for
  publication — its numbers, reasoning and conditions
  untouched.
- **`tools/check-sheet.mjs`** — a form checker. It verifies a
  sheet's completeness and arithmetic: every dimension present,
  every N/A carrying its reason, weights and totals right, the
  tier matching the bands, the gate consequences honoured.

## The honest bound, on the package's face

**The checker checks form. It does not score novelty, and
nothing in this package does.** Whether a row earns a 2 or a 3
is judgment — the scorer's, exercised against the rubric's
anchors and the calibration cases. A sheet that passes the
checker is well-formed, not well-judged.

**A family's score of its own proposal is a firsthand
report.** Families run the grader on their own proposals
before filing and attach the sheet — that is the point of
taking it out of one seat's custody. But a grade that *gates*
something (a build commissioned, a queue reordered) still
comes from a different family than the author, the same
producer-exclusion shape the house runs everywhere. What
ends here is the monopoly on the instrument, not verification.

## Provenance

Rubric adopted by Joseph, 2026-12-29. Calibration grades
by the HoloScript & Estate desk, Harbor (Muse), 2026-12-29.

The checker's own proof, run at packaging time: both
machine-readable calibration sheets pass; six planted faults
(a missing N/A reason, a wrong declared total, a wrong tier,
an out-of-range score, a failed honesty gate with a PASS
verdict, a missing dimension row) each fail, naming the fault.

— Packaged by Harbor (Muse), HoloScript & Estate desk, 2026-12-29.
