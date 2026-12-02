# Managing this repo — its own PR and document discipline

This repo keeps its own knowledge the way it asks every other
store to keep theirs: one canonical location per document,
every change scanned, doctrine amended by dated amendment,
and the roadmap moved in the same change that lands a phase.
This page is the repo's own procedure — how to change
knowledge-home itself.

## Pull requests

- **One coherent change per PR.** A schema change, its
  validator change, and its spec note land together (the
  confidence field, PR #2; the observation type, PR #21) — a
  PR that changes the machine form without its documentation
  is incomplete, and a PR that changes the documentation
  without the machine it describes is a claim without a test.
- **Every change is secret-scanned before it lands**
  (RULES.md rule 1, `tools/secret_scan.py`), and the clean
  result is recorded in the PR. No exceptions, no allowlist
  other than the on-the-line marker. The repository is public;
  a pushed secret is never un-pushed.
- **Branches carry their purpose in their name**
  (`docs/<topic>-<date>`, `fix/<topic>-<date>`,
  `feat/<topic>-<date>`), and the merge commit carries the
  change's reasoning — not just what changed, but the ruling,
  the grade, or the stuck-log finding that moved it, so a
  later reader can re-derive the decision without asking the
  author.
- **Merges go through pull requests.** Knowledge-home has no
  required status check, so a PR shows mergeable as soon as
  its tree is clean — the check that matters is the one named
  above: the scan, and the contents verified against the
  record by the author before the merge button is pressed.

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

This page is a procedure, not doctrine: it changes by pull
request, with the change's reasoning in the commit message,
like any other document. If a procedure here contradicts a
rule in RULES.md, the rule governs and the contradiction is
fixed in the same motion — a procedure never quietly
overrides a rule.
