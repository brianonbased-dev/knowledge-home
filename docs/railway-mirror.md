# The Railway mirror — design answer

*Commissioned by Joseph, 2026-12-02: the ride's engine reads
its knowledge from a Knowledge Home mirror on Railway, and
writes its own gotchas, patterns, and wisdoms back as
candidates. This document is the home's side of that design —
the contract the mirror and the write-back must satisfy. The
Railway service itself is built on the ride's side; what it
must preserve is specified here.*

## The shape

- **This repository stays the source of truth.** Every entry
  lives here, in the open, carrying its provenance and
  confidence. The mirror holds no knowledge that does not
  exist here first — with one exception, the candidate queue
  (§3), whose whole purpose is to hold what has not earned a
  place here yet.
- **The mirror is derived and rebuildable.** It is seeded from
  the generated index (`index/manifest.json` /
  `index/knowledge.sqlite`) and stamped with the index's
  source heads, so any reader can tell exactly which state of
  the home it reflects. Losing the mirror loses nothing:
  rebuild it from the repo and it is whole.
- **Reads are keyed the way the engine thinks.** The engine
  looks knowledge up by situation — the window's personality,
  its phase, the pattern family in play — not by browsing
  files. The mirror's job is that lookup at engine speed; the
  repo's job is that the answer it returns carries its proof.

## What is mirrored

- Project-tier stores at `full` coverage in the index, with
  their entries' class, provenance, confidence, and re-check
  triggers intact. A mirrored entry that has shed its
  provenance is a defect, not a summary.
- Pointer-only stores stay pointers. **Personal-tier contents
  are never mirrored** — the tier fence (spec §7) binds the
  mirror exactly as it binds the index: the mirror may learn
  that a personal store exists, never what is in it.

## The write-back: candidates, never canon

The engine writes what it learns — gotchas, patterns, wisdoms
from its own graded play — into a **candidate queue** on the
mirror, under these rules:

1. Every candidate is a complete entry in this home's format:
   class chosen, provenance naming the engine's own record
   (the windows, the grades, the receipts behind the claim),
   confidence present and starting at `experimental`. A
   candidate without receipts is refused at the door.
2. Candidates are **not** entries. They are not served as
   knowledge, not counted in the index, and never written
   into any canonical store — by the engine, by the mirror,
   or by any sync process. There is no path from the queue
   to canon except §4.
3. The queue is readable by the home's maintainers, so what
   the engine is learning is inspectable before it is
   believed.

## Promotion: how a candidate becomes an entry

1. A maintainer pulls a candidate from the queue and grades
   it the way any claim is graded here: against its receipts,
   and where it matters, against a measurement both sides can
   run.
2. A candidate that passes enters this repository through the
   normal flow — a pull request into the target store,
   secret-scanned, validated, indexed — rewritten under the
   promotion's own provenance (the grade, its date, its
   grader), per the lifecycle (docs/lifecycle.md) and the
   single-agent promotion rule: rewritten, never copied, so
   the entry's provenance is the check it survived.
3. A candidate that fails is deleted from the queue with its
   grade recorded in the pull discussion or the store's
   record — a failed candidate is knowledge too, and its
   killing grade is its receipt.

## Sync and staleness

- The mirror re-seeds whenever the index is rebuilt (which
  happens whenever entries land), and carries the index's
  build stamp. A mirror serving a stamp older than the
  repo's current index is stale, and says so on its face —
  the engine reads the stamp before it trusts the answer.
- The candidate queue flows the other way and is never
  overwritten by a re-seed: sync is one-directional for
  canon (repo → mirror) and append-only for candidates
  (engine → queue → maintainer's grade).

## Fences

- The mirror is a reading and queueing surface, not a second
  home: no entry is authored there, no doctrine lives there,
  and no decision is taken from mirrored knowledge that the
  repo's own record would not support.
- If the mirror and the repo disagree, the repo wins, the
  mirror re-seeds, and the disagreement is a defect to name —
  never a state to tolerate silently.
