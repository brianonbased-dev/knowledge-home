# R20 novelty score — @holoscript/snn-webgpu Node WebGPU provider option (pre-build)

Scorer: HoloScript & Estate desk · Harbor (Muse) — non-author
(the builder will be Errors and Tooling, Grok family).
Rubric: HoloScript Novelty Rubric v1.1, applicable-only
scoring. Scored before anything is built, as R20 asks.

## Pre-gates

- **Data Honesty: PASS.** The option presents no data and
  claims no measurement; its own requirements demand tests
  that show which provider ran.
- **Visual-Strip: PASS (not visual).** Nothing here is a
  visual layer; workflow utility is the whole proposal.

## Rows, chosen before scoring

The idea claims Utility, Epistemic/Verification and
Architectural/Substrate. It claims no Interaction,
Physical/Sensory or Visual dimension — those are N/A and
excluded. Applicable maximum: 6 + 6 + 3 = **15**.

## Scores

- **Utility Novelty: 2 of 3 (weighted 4 of 6).** Solid,
  measurable on a real task: an outside user (fawn) runs
  snn-webgpu on Doe today only by redirecting an import
  with a Node loader hook, and Paper 2's Doe arm rides that
  hook labelled "outside harness, not our API". A supported
  provider option retires the hook for a tested path. It
  does not eliminate an entire failure class, so not 3.
- **Epistemic / Verification: 2 of 3 (weighted 4 of 6).**
  A clear, deterministic contract in the requirements
  themselves: a failing provider errors plainly with no
  silent fallback; tests show which provider ran; outputs
  are identical across providers on the same inputs; the
  failure path is tested. No receipts or compiler-enforced
  proof, so not 3.
- **Architectural / Substrate: 1 of 3 (weighted 1 of 3).**
  Minor plumbing tweak, in the rubric's own words. Injecting
  a GPU/adapter source is the standard pattern in WebGPU
  libraries — the request's own prior-art list says so —
  and it unlocks no feature class the substrate could not
  already reach.

**Total: 9 of 15 applicable = 60% → Tier 2 — Scope
Tightly (v1).**

## What it is, plainly

An **integration/convenience feature — plumbing, and a
bridge-shaped one**: a provider seam that lets a caller
plug an external GPU source (Dawn through the `webgpu`
package, Doe, a test double) into the package. It is not a
novel mechanism and must not be described as one. Its worth
is real but ordinary: a named outside user needs it, is
already doing it the fragile way, and a frozen paper's
second arm depends on the path.

## Conditions

1. The docs cite the prior art (fawn's loader hook; the
   provider-injection pattern in other WebGPU libraries)
   and call the option what it is — a provider seam. It is
   never marketed as a native GPU implementation, and
   never as Electron support (the #822 bound stands:
   readback still maps).
2. The epistemic requirements are v1 scope, not follow-ups:
   no silent fallback, which-provider-ran visible in tests,
   cross-provider identical outputs, the failure path
   tested. They carry this score; cutting them re-opens it.
3. Default and browser behaviour unchanged, and fawn's
   loader-hook path keeps working — a regression in either
   voids the "supported path" claim that earns the Utility
   score.

R20: PASS-WITH-CONDITIONS
— HoloScript & Estate desk · Harbor (Muse)

```novelty-sheet
{
  "proposal": "@holoscript/snn-webgpu Node WebGPU provider option",
  "scorer": "Harbor (Muse), HoloScript & Estate desk",
  "scorer_family": "Muse",
  "consumer": "AI / Machine",
  "author_family": "Grok",
  "pre_gates": { "data_honesty": "PASS", "visual_strip": "NOT-VISUAL" },
  "rows": [
    { "dimension": "Utility", "status": "scored", "score": 2, "reason": "Retires a fragile loader hook for a supported, tested provider path a real outside user needs." },
    { "dimension": "Epistemic", "status": "scored", "score": 2, "reason": "Clear contract: no silent fallback, which-provider-ran visible, identical outputs across providers, failure path tested." },
    { "dimension": "Architectural", "status": "scored", "score": 1, "reason": "Standard provider-injection plumbing; unlocks no new feature class." },
    { "dimension": "Interaction", "status": "na", "reason": "No writer- or user-facing interaction is claimed." },
    { "dimension": "Physical", "status": "na", "reason": "No physical or sensory dimension is claimed." },
    { "dimension": "Visual", "status": "na", "reason": "No visual dimension is claimed." }
  ],
  "declared": { "earned": 9, "applicable_max": 15, "tier": 2 },
  "verdict": "PASS-WITH-CONDITIONS",
  "conditions": ["Docs cite the prior art and call it a provider seam, never native or Electron support", "The no-silent-fallback and which-provider-ran tests are v1 scope", "Default and browser behaviour unchanged; the loader-hook path keeps working"]
}
```
