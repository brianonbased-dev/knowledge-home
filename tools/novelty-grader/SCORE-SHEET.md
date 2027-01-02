# Novelty score sheet — template

Copy this file, fill it in, and attach it to the proposal it
scores. The prose sections carry the reasoning; the fenced
`novelty-sheet` block at the end carries the same facts in
machine-readable form so `tools/check-sheet.mjs` can verify
the sheet's form (completeness and arithmetic — never the
judgment).

---

# R20 novelty score — <proposal name> (pre-build / at review)

Scorer: <name, family> — <author / non-author of the proposal>.
Rubric: HoloScript Novelty Rubric v1.1, applicable-only scoring.

## The proposal, in one paragraph

<What it is, what exists today, what changes. Counts pinned
to a commit and a source file. Prior art named.>

## Pre-gates

- **Consumer: Human / AI / Machine / Bridge (Both).**
  <The Stage-0 Consumer Declaration (RUBRIC.md §7).>
- **Data Honesty: PASS / FAIL / WORLD-EXEMPT.** <One line:
  what the proposal claims as measured fact, and its
  source — or why it claims none. WORLD-EXEMPT is the
  rubric's World Exemption: looks exempt, data claims
  strictly gated.>
- **Visual-Strip: PASS / FAIL / NOT-VISUAL / WORLD-EXEMPT.**
  <One line. If FAIL, the idea is Visual Only and capped at
  Tier 3. NOT-VISUAL: nothing visual is claimed.
  WORLD-EXEMPT: a world's cosmetic layer, per the rubric.>

## Rows, chosen before scoring

<Name the claimed dimensions and why. Name the N/A dimensions
and why the idea does not claim them. Rows are frozen here;
they do not change after scoring starts.>

## Scores

- **<Dimension>: <0–3> of 3 (weighted <w·s> of <3·w>).**
  <One or two lines of reasoning, tied to the rubric's
  anchors for that dimension.>
- … one entry per claimed dimension …

**Total: <earned> of <applicable max> = <pct>% → Tier <1/2/3>.**

## What it is, plainly

<Novel feature, integration/convenience feature, or plumbing
— in the rubric's own terms. If it is a wrapper or a bridge,
say so.>

## Conditions

1. <Each condition plain and checkable. Or "None.">

R20: PASS / PASS-WITH-CONDITIONS / FAIL / PARK
— <scorer signature>

```novelty-sheet
{
  "proposal": "<proposal name>",
  "scorer": "<name>",
  "scorer_family": "<family>",
  "consumer": "AI / Machine",
    "author_family": "<family>",
  "pre_gates": { "data_honesty": "PASS", "visual_strip": "PASS" },
  "rows": [
    { "dimension": "Utility", "status": "scored", "score": 2, "reason": "<one line>" },
    { "dimension": "Epistemic", "status": "scored", "score": 2, "reason": "<one line>" },
    { "dimension": "Architectural", "status": "scored", "score": 1, "reason": "<one line>" },
    { "dimension": "Interaction", "status": "na", "reason": "<why not claimed>" },
    { "dimension": "Physical", "status": "na", "reason": "<why not claimed>" },
    { "dimension": "Visual", "status": "na", "reason": "<why not claimed>" }
  ],
  "declared": { "earned": 9, "applicable_max": 15, "tier": 2 },
  "verdict": "PASS-WITH-CONDITIONS",
  "conditions": ["<condition 1>"]
}
```
