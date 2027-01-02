# Calibration case 4 — purely visual ticker (the rubric's own worked example)

Source: the worked example inside the HoloScript Novelty Rubric
itself (rotating holographic ticker / particle glow). Carried
here so a new scorer sees a Tier 3 sheet in the same shape as
the Tier 1 and Tier 2 cases.

## Pre-gates

- Data Honesty: PASS (it claims no measurement).
- Visual-Strip: FAIL — remove the shaders and styling and no
  workflow utility or epistemic validation remains. Marked
  Visual Only; build priority capped at Tier 3.

## Rows

- Visual Clarity: 2 of 3 (weighted 2 of 3).
- Physical / Sensory: 1 of 3 (weighted 1 of 3).
- Utility, Epistemic, Architectural, Interaction: N/A —
  the idea claims none of them.

**Total: 3 of 6 applicable = 50% → Tier 3 — Shelf / Park.**

R20: PARK (Tier 3; visual-only cap applies regardless of score)

---

*Machine-readable transcript of the worked example above,
added 2026-12-29 so the folder runs clean under the
checker. Every value is transcribed from the text above.
The Consumer field is restored with the package (see
RUBRIC.md §7) and filled for this transcript with the
example's evident consumer.*

```novelty-sheet
{
  "proposal": "Purely visual ticker (rotating holographic ticker / particle glow)",
  "scorer": "HoloScript Novelty Rubric, worked example",
  "scorer_family": "House",
  "consumer": "Human",
  "author_family": "House",
  "pre_gates": { "data_honesty": "PASS", "visual_strip": "FAIL" },
  "rows": [
    { "dimension": "Utility", "status": "na", "reason": "The idea claims none, per the text above." },
    { "dimension": "Epistemic", "status": "na", "reason": "The idea claims none, per the text above." },
    { "dimension": "Architectural", "status": "na", "reason": "The idea claims none, per the text above." },
    { "dimension": "Interaction", "status": "na", "reason": "The idea claims none, per the text above." },
    { "dimension": "Physical", "status": "scored", "score": 1, "reason": "Per the text above (weighted 1 of 3)." },
    { "dimension": "Visual", "status": "scored", "score": 2, "reason": "Per the text above (weighted 2 of 3)." }
  ],
  "declared": { "earned": 3, "applicable_max": 6, "tier": 3 },
  "verdict": "PARK",
  "conditions": []
}
```
