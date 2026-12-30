# HoloScript Novelty Rubric — canonical v1.1

The instrument the house scores new features, specs and
experiments with before they are built. Adopted by Joseph,
December 29, 2026 ("Before building a new feature, spec or
experiment, score it with the HoloScript Novelty Rubric"),
with the v1.1 amendments adopted the same day. This file is
the whole rubric in one place: the base scoring tool plus
the v1.1 rules. Where the older Drive documents differ from
this file, this file governs.

## 1. Hard pre-gates (pass/fail, before any scoring)

- **Data Honesty Gate.** Every visual, physical or numerical
  cue must map strictly to an observed, measured fact. No
  unmeasured leans, no barred feeds, no predictive overlays
  without receipts. A world's *looks* are exempt; its
  *claims* are not — anything that presents as data (a chart,
  a readout, a number) follows this gate even inside a world.
  Failing this gate ends the scoring: the verdict is FAIL.
- **Consumer Declaration.** Explicitly designate the
  primary audience: Human, AI / Machine, or Bridge (Both).
  (Restored 2026-12-29: this is the Gate Tool's second hard
  pre-gate, dropped in this file's first packaging; the
  Stage-0 form of the same declaration is at §7. A sheet
  carries it as its `consumer` field, and the checker
  requires it.)
- **Visual-Strip Check.** Mentally remove all 3D shaders,
  animations and styling. Does concrete workflow utility or
  epistemic validation remain? If no, the idea is marked
  **Visual Only** and its build priority is capped at
  Tier 3, whatever it scores. Worlds are exempt from this
  cap: a world is a place people enter, judged by what it
  *is* — never by what its author calls it — and scored on
  the rows a world claims (Visual, Sensory, Interaction,
  Utility-as-purpose). A weak world is shelved on its own
  scores.

## 2. Applicable-only scoring

- Score **only the dimensions the idea actually claims**
  (typically 2–4). Mark the rest **N/A** and exclude them
  from both the earned score and the maximum.
- **Rows are chosen and written down before any scoring
  starts**, and a row is never changed to N/A afterward.
  (Freeze-before-the-test, adopted as rubric Fix 1.)
- **Someone other than the idea's author does the scoring**
  whenever the score gates something. A family's score of
  its own proposal is a firsthand report, attached to the
  filing — useful, and never a gate.
- Each scored dimension uses an absolute **0–3** scale,
  multiplied by its weight: **Utility 2×, Epistemic 2×,
  all others 1×**.
- The measured-data rule binds any visual that *presents as
  data* wherever it lives, including inside a world
  (rubric Fix 2, second fence).
- **Proportion (v1.1).** The full template binds commissions
  and specs. An idea seed carries a light header only.
- **No retro-pass (v1.1).** The rubric binds new work from
  2026-12-29, and any older spec at its next genuine
  revision. Older open specs are not rewritten to fit it.
- **Counts are pinned.** Any number a proposal leans on
  (files, targets, users) is pinned to a commit and a source
  file. An unpinned count is not evidence.

## 3. Dimensions

| Dimension | Weight | 0 — None/Harm | 1 — Weak/Marginal | 2 — Solid | 3 — Durable/Differentiating |
|---|---|---|---|---|---|
| Utility Novelty | 2× | Slower or noisier than baseline | Marginal convenience; nice-to-have | Measurably faster, safer, or simpler on a real task | Eliminates an entire failure class, or compresses a multi-step loop |
| Epistemic / Verification | 2× | Unverified / "trust me" | Manual spot-checks only | Deterministic, repeatable check or clear contract | Content-addressed receipts, sealed replay, or compiler-enforced proof |
| Architectural / Substrate | 1× | Pure wrapper over legacy stack | Minor plumbing tweak | Native integration aligned with house substrate | Unlocks new feature classes legacy stacks cannot do cleanly |
| Interaction / Ergonomic | 1× | Adds unfamiliarity tax with no payoff | Usable after learning curve | Natural, lowers cognitive friction | Turns complex queries into direct intent |
| Physical / Sensory | 1× | Distracting or fatiguing | Mild polish | Purposeful cue tied to meaningful state shifts | Low-attention ambient clarity |
| Visual Clarity | 1× | Decorative screensaver / noise | Pleasant aesthetic, neutral utility | Clear visual mapping of observed state | Instant macro-pattern recognition with zero false confidence |

## 4. Tiers

| % of applicable maximum | Tier | Action |
|---|---|---|
| ≥ 80% | **Tier 1 — Build Now** | Prioritize in the active queue, with a clear pass/fail test |
| 55–79% | **Tier 2 — Scope Tightly (v1)** | Cut decorative layers; ship a minimal v1 that proves the Utility + Epistemic rows first |
| < 55%, or Visual Only | **Tier 3 — Shelf / Park** | Log the idea; revisit only if the underlying reader/substrate changes |
| Data Honesty Gate failed | **Reject / Drop** | Do not build |

## 5. Verdicts and conditions

The final line of a score sheet is one of:

- `R20: PASS` — build, at the tier the score earns.
- `R20: PASS-WITH-CONDITIONS` — build, carrying the named
  conditions. A condition is part of the verdict: cutting a
  scored requirement re-opens the score.
- `R20: FAIL` — a pre-gate failed, or the proposal as
  sketched does not stand. A FAIL names its successor when
  one exists (the revised shape that could be re-scored).
- `R20: PARK` — Tier 3. Logged, not lost.

Conditions are written in plain language on the sheet, each
one checkable by the seat that later verifies the build.

## 6. What a score is, and is not

A score ranks ideas. It does not change the house's
priorities and does not replace any approval. Novelty
proposes; receipts dispose: the tier says where an idea
stands in the queue, and the build still proves itself the
house way — green only where the same check has gone red
with a fault injected.

## 7. Stage-0 intake (restored from the v1.1 companion standard)

*Restored 2026-12-29. The first packaging of this file
condensed the rubric and dropped the Stage-0 Intake
Specification; the Consumer Declaration below is the
companion document's own text ("Novelty Rubric v1.1 —
Fine-Tuned Descriptions & Agent-Ready Idea Standard,"
§3 and §5), restored verbatim. A sheet's `consumer` field
carries this declaration, and the checker requires it.*

Every new idea seed, technical specification, or commission
must complete this structured template prior to entering
rubric scoring or receiving agent build time.

STAGE-0 INTAKE SPECIFICATION (v1.1 Standard)

1. COMPONENT / IDEA NAME:
   [General, reusable name — strictly no single-use-case
   filenames or brands]

2. AUTHOR & NON-AUTHOR SCORER:
   Author: [Human / Agent Name] | Scorer: [Independent
   Human / Agent (Required)]

3. CONSUMER DECLARATION:
   [ ] Human | [ ] AI / Machine | [ ] Bridge (Both)

4. DATA HONESTY STATUS:
   [ ] PASS (Observed / Measured facts only)
   [ ] World Exemption (Looks exempt; data claims strictly
   gated)
   [ ] FAIL (Unmeasured leans, ungrounded metrics, or
   speculative mocks)

5. VISUAL-STRIP CHECK:
   [ ] PASS (Concrete utility, verification, or substrate
   invariant remains)
   [ ] World Exemption (Cosmetic world layer; non-world
   claims gated)
   [ ] Visual-Only (Capped at Tier 3 Shelf / Park; do not
   build)

6. PRE-LOCKED CLAIMED ROWS (Lock before scoring; mark
   unclaimed as N/A):
   - Utility Novelty (2x):           [ ] CLAIMED  [ ] N/A
   - Epistemic / Verification (2x):  [ ] CLAIMED  [ ] N/A
   - Architectural / Substrate (1x): [ ] CLAIMED  [ ] N/A
   - Interaction / Ergonomic (1x):   [ ] CLAIMED  [ ] N/A
   - Physical / Sensory (1x):        [ ] CLAIMED  [ ] N/A
   - Visual Clarity (1x):            [ ] CLAIMED  [ ] N/A

7. TREE GROUNDING & BASELINE:
   - Git Commit / Main Hash
   - Verified Source File & Count
   - Existing Prototypes / Research Checked

8. v1 SLICE (IN-SCOPE) VS. EXPLICIT EXCLUSIONS
   (OUT-OF-SLICE):
   - In-Slice: [Tight, minimal set of behaviors guaranteed
     in v1]
   - Out-of-Slice: [Explicitly unhandled cases; MUST refuse
     with clear error]

9. FAULT-FIRST / BINARY v1 PASS/FAIL TEST:
   - Command / Input Clean / Expected Green
   - Input Injected Fault / Expected Red

10. LEGACY VS. LIVE TERM BOUNDARY:
    - Retired / Legacy Concepts
    - Live House Equivalents

The light seed header (Amendment 1 — Proportion) carries
five fields: 1. Name; **2. Consumer: Human | AI / Machine |
Bridge (Both)**; 3. Slice Bounds; 4. The One Test;
5. Baseline.
