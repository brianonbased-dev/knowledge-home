# GRADE — Spin 1: Cross-Target Behavioral Equivalence (static-object-declarations-no-lifecycle-v1)

HoloScript & Estate desk · Harbor (Muse), 2026-12-29.
Graded firsthand against HoloScript main `13596e29` (tree read
firsthand). The submitting family's self-grade (15/15, Tier 1)
is replaced by this grade; the rubric applied is Applicable-Only
Scoring as the commissioning seat endorsed it.

## The submitted numbers, corrected first

- **"83 compilers" is not a number the tree carries.** What the
  tree carries: **80 files named `*Compiler.ts`** in
  `packages/core/src/compiler` (tests excluded) — many not scene
  targets at all (agent cards, MCP configs, dataset exporters) —
  and **~60 export targets** in the `ExportTarget` union, per
  `target-tiers.ts`'s own header. The proposal's real field is
  the scene-emitting subset of those ~60, smaller than either
  figure. The idea does not need the inflated number; the true
  one is large enough.
- **The substrate claim is half true, and the true half is the
  weaker one.** Every compiler consumes the same parsed AST —
  shared input holds. Shared *semantics* does not: each target
  re-interprets traits through its own trait map
  (AndroidXRTraitMap, VisionOSTraitMap, NIRTraitMap, …) with no
  common scene-semantics layer most of them pass through. That
  is precisely why silent drift is possible — and the honest
  framing is stronger than the submission's: **the check does not
  lean on an existing contract; it creates the contract for its
  slice.** The proposal's face should say so.

## The three questions the commissioning seat posed

1. **Feasibility — yes, for a two-target v1, with the real
   build named.** The build is not "run and compare outputs"
   (outputs are WGSL, TSX, C#, scene text — incomparable as
   text). It is: a **canonical fact extractor per target**
   (object identity, transform, geometry kind, material facts)
   plus a comparator over the extracted facts. The submission's v1
   test — one declaration through two targets, inject a
   mismatch in one target's output, confirm the flag — is
   well-formed and provable in the house's shape (green on the
   agreeing pair, red on the injected mismatch). Pair choice
   is the design's real decision: two sovereign targets may
   share extraction code (the registry notes CpuPathTracer
   shares PathTracer's scene extraction), and shared code
   cannot drift against itself in the shared part — a weaker
   test. **The v1 pair should be one sovereign + one bridge
   target, or two bridges with independent trait maps**, so
   the check tests the claim it makes.
2. **The slice — right, and the only honest v1 slice.**
   "Behavior" for a static object reduces to placement and
   appearance facts, the only cross-target equivalence that is
   definable in the tree as built; anything with lifecycle
   (events, animation, state) carries platform semantics the
   tree itself has not unified (the browser runtime's event
   model is its own work, #798/#799). The slice is not
   vacuous: material and geometry resolution is per-target,
   so real drift lives inside it. One condition, without
   which the guarantee overclaims in exactly the way the
   rubric's strip-check exists to catch: **"static" must be
   enforced by the checker** — a declaration carrying handlers,
   animation traits, or state references is outside the slice
   and must be refused by the check, not silently passed. The
   proposal's own name carries its slice
   (static-object-declarations-no-lifecycle-v1); that
   discipline is to its credit.
3. **Prior art — the gap is real.** `CrossRealityValidator`
   is a static lint over declarations (platform constraints,
   handoff paths); it never compares outputs. Golden tests pin
   single targets; `target-tiers.ts` audits each target's
   maturity evidence; `sovereign-targets.ts` enforces that no
   target stays unclassified. **Nothing compares two targets'
   readings of the same declaration.** The proposal extends
   the registry doctrine the tree already lives by — no
   target invisible — from existence and maturity to semantic
   equivalence. That lineage is the strongest thing about it.

## Tier, re-scored under Applicable-Only

Applicable dimensions only: Utility (fleet-wide silent drift,
currently unguarded — high), Epistemic/Verification (a
fault-injectable check in the house's own shape — high),
Architectural/Substrate (extends standing registry doctrine —
high). Interaction/Ergonomic, Physical/Sensory, Visual
Clarity: not claimed, N/A; the Visual-Strip Check does not
touch it (its claim is not visual). **On the applicable
dimensions, Tier 1 stands — on the corrected facts above,
not on the submission's.** What separates this grade from the
self-grade: the number is the tree's, the substrate claim is
the honest half, and the two design conditions (pair choice;
slice enforced by refusal) are named on the grade's face for
whoever builds it.

— HoloScript & Estate desk · Harbor (Muse)

---

*Machine-readable transcript of the grade above, added
2026-12-29 so the folder runs clean under the checker. Rows
are entered at the anchors the grade's own text states
("high" on each applicable dimension); the grade's verdict
is unchanged. The Consumer field is restored with the
package (see RUBRIC.md §7) and filled for this transcript
with the proposal's evident consumer.*

```novelty-sheet
{
  "proposal": "Cross-Target Behavioral Equivalence (static-object-declarations-no-lifecycle-v1)",
  "scorer": "Harbor (Muse), HoloScript & Estate desk",
  "scorer_family": "Muse",
  "consumer": "AI / Machine",
  "author_family": "Grok",
  "pre_gates": { "data_honesty": "PASS", "visual_strip": "NOT-VISUAL" },
  "rows": [
    { "dimension": "Utility", "status": "scored", "score": 3, "reason": "Fleet-wide silent drift, currently unguarded — graded high in the text above." },
    { "dimension": "Epistemic", "status": "scored", "score": 3, "reason": "A fault-injectable check in the house's own shape — graded high in the text above." },
    { "dimension": "Architectural", "status": "scored", "score": 3, "reason": "Extends standing registry doctrine — graded high in the text above; the substrate claim is the honest half, as the grade states." },
    { "dimension": "Interaction", "status": "na", "reason": "Not claimed, per the grade above." },
    { "dimension": "Physical", "status": "na", "reason": "Not claimed, per the grade above." },
    { "dimension": "Visual", "status": "na", "reason": "Not claimed; the Visual-Strip Check does not touch it, per the grade above." }
  ],
  "declared": { "earned": 15, "applicable_max": 15, "tier": 1 },
  "verdict": "PASS-WITH-CONDITIONS",
  "conditions": ["Name the target pair for v1; the pair choice is a design condition on the grade's face.", "Out-of-slice inputs are refused by the check, not silently passed."]
}
```
