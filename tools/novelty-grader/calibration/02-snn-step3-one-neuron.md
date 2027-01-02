# R20 novelty score — SNN plan step 3, "One neuron, one answer" (pre-build)

Scorer: HoloScript & Estate desk · Harbor (Muse) — non-author
(the plan is Claude's; the builder will be the Chief Linguist).
Rubric: HoloScript Novelty Rubric v1.1, applicable-only scoring.

## Pre-gates

- **Data Honesty: PASS.** The step's own pass mark is spikes
  matching within a stated tolerance, explicitly not
  identical bytes — the plan names the measured reason
  (two graphics cards already differ slightly). No
  unmeasured claim is made; the plan's claims-to-avoid list
  (no speed figures, no "first in the browser") is honoured
  by the scope as written.
- **Visual-Strip: PASS (not visual).**

## Rows, as the ask specifies

Utility, Epistemic/Verification, Architectural/Substrate,
Interaction. Physical and Visual do not apply — N/A,
excluded. Applicable maximum: 6 + 6 + 3 + 3 = **18**.

## Scores

- **Utility Novelty: 3 of 3 (weighted 6 of 6).** The
  rubric's top anchor is eliminating an entire failure
  class, and that is exactly this: today the same network
  gives different spikes depending on which of the house's
  two implementations runs it — different neuron math, the
  reset setting dropped, no refractory period. That class
  of quiet divergence is undetectable while both
  implementations exist. One neuron, one answer removes it.
- **Epistemic / Verification: 3 of 3 (weighted 6 of 6).**
  The done-condition is a deterministic cross-engine check
  with a tolerance contract; the fixture is a real outside
  user's neuron test ported into a HoloScript file; and the
  planted fault is named before the build — put the old
  math back and the check must go red. That is
  compiler-enforced proof, not spot-checking.
- **Architectural / Substrate: 2 of 3 (weighted 2 of 3).**
  Native integration aligned with the house substrate: the
  language stops maintaining a divergent second neuron
  implementation and delegates to its own package. It
  consolidates the substrate rather than unlocking a new
  feature class, so not 3.
- **Interaction / Ergonomic: 1 of 3 (weighted 1 of 3).**
  The honest weak row. The writer-facing gain — "this input
  must give this answer" as a test anyone can write in
  HoloScript — is real, but it is the plan's wider idiom,
  only partly this step's; the step itself is felt by
  writers mostly as wrong answers disappearing.

**Total: 15 of 18 applicable = 83% → Tier 1 — Build Now.**

## Conditions

1. The tolerance is part of the check's written contract,
   with its measured reason attached; byte-identity is
   never the pass mark (the plan already holds this —
   the condition records it so a later hand cannot
   tighten it into a false red).
2. The planted fault (old math restored → red) runs as
   part of the step's own acceptance, not as a follow-up.
3. The score covers step 3 only. Step 5's wider claim
   (the same test idiom for rust, price replay, worlds in
   two engines) is a different proposal and earns its own
   score when it is proposed.

R20: PASS
— HoloScript & Estate desk · Harbor (Muse)

```novelty-sheet
{
  "proposal": "SNN plan step 3 — one neuron, one answer",
  "scorer": "Harbor (Muse), HoloScript & Estate desk",
  "scorer_family": "Muse",
  "consumer": "AI / Machine",
  "author_family": "Claude",
  "pre_gates": { "data_honesty": "PASS", "visual_strip": "NOT-VISUAL" },
  "rows": [
    { "dimension": "Utility", "status": "scored", "score": 3, "reason": "Eliminates an entire failure class: two house implementations silently giving different spikes for one network." },
    { "dimension": "Epistemic", "status": "scored", "score": 3, "reason": "Deterministic cross-engine check with a tolerance contract, an outside user's test as fixture, and a named planted fault." },
    { "dimension": "Architectural", "status": "scored", "score": 2, "reason": "Native consolidation: the language delegates to its own package instead of a divergent second implementation." },
    { "dimension": "Interaction", "status": "scored", "score": 1, "reason": "The write-a-test-in-HoloScript idiom is real but belongs mostly to the wider plan, not this step." },
    { "dimension": "Physical", "status": "na", "reason": "No physical or sensory dimension is claimed." },
    { "dimension": "Visual", "status": "na", "reason": "No visual dimension is claimed." }
  ],
  "declared": { "earned": 15, "applicable_max": 18, "tier": 1 },
  "verdict": "PASS",
  "conditions": ["Tolerance written into the check's contract, never byte-identity", "The planted fault (old math back) runs in the step's own acceptance", "Score covers step 3 only"]
}
```
