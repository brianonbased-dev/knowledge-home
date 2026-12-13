# Managing this repo — its own PR and document discipline

This repo keeps its own knowledge the way it asks every other
store to keep theirs: one canonical location per document,
every change scanned, doctrine amended by dated amendment,
and the roadmap moved in the same change that lands a phase.
This page is the repo's own procedure — how to change
knowledge-home itself.

## Changes, records, and adapters

The owner-controlled change record in `protocol/` is the portable
authority: exact head, governing specification, same-check fault
pair, non-author second-seat verdict, owner approval, and landing.
A pull request, issue, hosted review, or CI status is a forge or CI
adapter that may mirror that record; it is not the only place the
record may live. Bare Git, another forge, an archive, or a directory
can carry the same objects and events.

- **One coherent change per record.** A schema change, its
  validator change, and its spec note land together — a change to
  the machine form without its documentation is incomplete, and a
  change to the documentation without the machine it describes is
  a claim without a test.
- **The local gates are canonical:** `python3 tools/gates.py`.
  They include the secret scan required by RULES.md rule 1. Hosted
  CI, where present, calls the same command rather than defining a
  second gate set. The clean result is recorded with the change.
- **The author cannot be the second seat.** A different actor
  independently checks the exact head and records CLEAR or FAULTS.
  The owner gives final approval at that head; the coordinator
  re-reads sequence and collisions before landing.
- **Branches and commits carry their purpose.** The landing record
  carries the reasoning — the ruling, grade, or finding that moved
  it — so a later reader can re-derive the decision without asking
  the author or depending on a provider's comment history.
- **A landing is recorded only after it happens,** from the landed
  tree and its gates, never in advance.

## Document rot

Documents rot the same way entries do — a pointer to a file
that moved, a status paragraph describing a phase that
landed, a procedure naming a tool that changed. The checks:

- **Pointers are verified on every landing** that touches
  them. A move leaves a pointer in the same change
  (RULES.md rule 2) — a document moved without its pointers
  updated is an incomplete change.
- **The roadmap is amended in the same change that lands a
  phase** (docs/roadmap.md). A roadmap that disagrees with
  main is stale knowledge in the system's own home.
- **The README's status section is a snapshot, not a
  record.** When a phase lands, the snapshot moves or it is
  deleted in favor of the roadmap — it is never left
  describing a future that already happened. The cold
  dogfood caught exactly this failure (2026-12-01, stuck log
  #2) and it was fixed the same day; it is not to be repeated.

## The repo doctor — named, not yet built

The fifteen-minute-ride repo's repo doctor — doc-rot and
consistency checks over a repo's documents, parameterized so
the same tool can run on another repo — is the pattern this
home adopts when that doctor exists to adopt. It is recorded
as a roadmap item (docs/roadmap.md), not built here and not
approximated by a one-off script. Until then, the checks
above are run by hand on every landing, and any landing that
skips one is incomplete.

## Amending this page

This page is a procedure, not doctrine: it changes through the
same recorded change process, with the reasoning in the record,
like any other document. If a procedure here contradicts a
rule in RULES.md, the rule governs and the contradiction is
fixed in the same motion — a procedure never quietly
overrides a rule.
