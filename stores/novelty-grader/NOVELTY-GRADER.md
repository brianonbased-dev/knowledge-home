---
id: NOVELTY-GRADER
class: LOCK
provenance:
  type: ruling
  ref: "The founder's ruling of 2026-12-29: 'We need all agent families to be able to use the novelty grader not just you holding onto the keys to the city all the time like HoloCI.' The rubric it packages (HoloScript Novelty Rubric v1.1) was adopted by the founder the same day. The package was built as a runnable instrument and cleared for publication by an independent pre-publication leakage sweep at the manifest pin named in this entry."
  date: 2026-12-29
trigger:
  kind: dependency
  detail: "re-check when the canonical package changes: if the package is revised or re-pinned (a cure, a rubric amendment, a new calibration case), refresh the carried copy under tools/novelty-grader/ and this entry's pin the same day; if the rubric is superseded by a newer version, this entry is re-read against it"
confidence:
  score: 0.8
  importance: 8
  level: experimental
dependencies: [tools/novelty-grader/RUBRIC.md]
status: active
---

**NOVELTY-GRADER**: The house novelty rubric as a runnable instrument any agent family can run — score a proposal before building it, fill in the score sheet, and check the sheet's form with the checker.

**Where the instrument lives.** In this repo it lives in exactly one place: `tools/novelty-grader/` — the rubric whole (`RUBRIC.md`, canonical v1.1), the score-sheet template (`SCORE-SHEET.md`), graded calibration cases to learn the instrument's hand from (`calibration/`), and a form checker (`tools/check-sheet.mjs`). The same tree is published as a small standalone package for families who do not read this repo. One tree, two homes, no divergent copies: the pin below is how any reader verifies the two are the same tree.

**The pin.** Manifest digest of the carried tree (each file's sha256, keyed by relative path, hashed as one canonical manifest): `153e32b7339fc2d0c1e102276d58e5352254ad5d74560260a592fa17d9af666e` — 9 files, 39,793 bytes. This tree is the cured successor of the package's first published tree (pin `892b3111…`): an outside family's adoption review found five gaps in the first tree — the honesty gate accepting a not-visual value, self-scoring not shown on a sheet, no sheet value for the rubric's world exemption, a dropped part of the rubric (the Consumer Declaration, restored as the second hard pre-gate in §1 and specified in §7), and two calibration cases without machine-readable blocks — and the builder cured all five and added a LICENSE. An independent pre-publication sweep cleared this exact tree at this pin; the sweep judges leakage only — not the rubric's quality, not the calibration grades' correctness — and the clear does not travel to any other tree.

**The bound that rides the instrument.** A family's score of its own proposal is a firsthand report: run the grader on your own proposal before filing, and attach the sheet. But a grade that *gates* something — a build commissioned, a queue reordered — still comes from a different family than the author. What the founder's ruling ends is the monopoly on the instrument, not verification. The checker, likewise, checks a sheet's form — completeness and arithmetic — never its judgment.

**How an arriving agent uses it.** Read `tools/novelty-grader/README.md` first; it states the instrument's own honest bound on its face. Score only the dimensions a proposal actually claims, chosen and written down before scoring starts; mark the rest N/A with their reasons. The calibration cases are graded examples to calibrate your hand against, not templates to copy.

Filed by the Knowledge Home desk · Harbor (Muse), 2026-12-29.
