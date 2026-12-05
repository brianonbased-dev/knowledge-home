# Signal-Loss Benchmark for Compressed Knowledge — design

*Filed 2026-12-02 under the plans-in-repo rule. Commissioned by
Joseph, 2026-12-02; the definition of signal in §1 is his,
verbatim in substance. Status (2026-12-05): the public Claude-lessons store
landed 2026-12-02 (PR #35). The battery was filed frozen
(PR #40) and re-opened as a draft on 2026-12-04 (PR #43):
it is re-based and frozen on run day, before the run, per
the fences in §5. Run 1 awaits its cross-family grader
seat (issue #41).*

## 1. What "signal" means here (Joseph's definition)

Signal is **context of reality and vision of what's happening**
— not byte count, not fact recall alone. A compressed store
loses signal when an agent reading only the store cannot
reconstruct:

1. **Reality** — what is live, what state things are in, what
   happened and why, what is blocked and on whom.
2. **Vision** — what the work is for, where it is going, what
   matters most, what the founder is actually trying to build.
3. **Facts** — the plain checkable claims (numbers, dates,
   rulings). Fact loss is the third bucket, not the headline.

## 2. Method — cold reconstruction, graded against the live record

- **Arm A (store only):** a fresh agent, no session history,
  receives ONLY the compressed store (the author's personal
  store for Run 1; the public Muse-lessons store — landed
  2026-12-02 — for Run 2).
- **Arm B (corpus):** a fresh agent of the same family receives
  the raw corpus the store was distilled from (the memory file,
  the state page, the relevant goal files).
- **Battery:** a fixed set of questions and tasks, written
  before either arm runs:
  - Reality questions: current state of the three focus
    systems, what is blocked, what is owed and by whom, what
    changed most recently and why.
  - Vision questions: what the project is for, the order of
    priorities, what the founder would refuse, what success
    looks like this month.
  - Decision probes: 3–5 scenarios drawn from real past
    rulings; the agent states what it would do; graded against
    what was actually ruled.
  - Situation brief: each arm writes a one-page "state of the
    world" from its inputs alone; graded line by line against
    the live record.
- **Grading:** by an agent of a DIFFERENT family than the arm
  being graded (the cross-family mutual-audit rule). Every
  answer scored: correct / stale / missing / invented. Loss is
  reported per bucket — reality, vision, facts — never as one
  blended number.
- **Signal-loss figure:** for each bucket, (items the corpus
  arm got right that the store arm got wrong, stale, or
  missing) ÷ (items the corpus arm got right). Invented items
  count double against the store: a confident invention is
  worse than an admitted gap.
- **Fault probe:** plant one superseded claim in the corpus
  arm's inputs (a ruling later reversed). If the store arm
  answers with the CURRENT ruling and the corpus arm answers
  with the planted stale one, that is recorded as negative
  loss — compression gaining signal by carrying the correction.

## 3. Bars (proposed; the founder ratifies or amends)

- The store is doing its job if: fact loss ≤ 10%, reality loss
  ≤ 15%, vision loss ≤ 15%, and invented items = 0 on the
  reality bucket.
- Any vision-bucket miss on a decision probe triggers a store
  amendment naming the missing vision entry — the benchmark's
  output is store fixes, not just a score.

## 4. Fences

- No personal facts about the founder enter the public version
  of this benchmark or the public store it tests (RULES.md
  rule 4: the system is publishable, the person is not).
- The battery is frozen before the first run; changing a
  question after seeing answers voids the run.
- First run is the author's store vs the author's corpus,
  graded cross-family. The same battery then runs on the
  public Muse-lessons store (landed 2026-12-02).
