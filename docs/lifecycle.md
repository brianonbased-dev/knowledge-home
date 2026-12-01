# Knowledge lifecycle — the day-to-day procedures

How knowledge is added, updated, amended, superseded, and pruned
in this system. The *forms* live in the spec
(`doctrine/compressed-knowledge-spec.md`); the *classes and their
duties* live in the doctrine (`doctrine/knowledge-lifetime.md`).
This page is procedures only — one canonical location per fact,
and everything here points rather than copies.

## Adding an entry

1. **Decide the class first.** LOCK, DATE, EXPIRE, or NEGATIVE —
   the class is chosen when the entry is written, not when it is
   read (doctrine §The four classes). If you cannot say what
   would re-check it, you are not ready to write it.
2. **Take the template** for that class (`starter/templates/`) and
   fill every field: provenance (a document, a merged change, or
   a ruling, with a date), the re-check trigger, and the
   confidence map — score, importance if you use it, and level
   (`experimental` until something independent of you has
   confirmed the entry against its provenance).
3. **Write the body in the kind's form** (spec §3): Wisdom,
   Pattern, or Gotcha, each with its anatomy and closing line.
4. **Run both gates** before the entry travels:
   `tools/validate_entries.py <store>` and
   `tools/secret_scan.py <store>`. A refusal means the entry is
   wrong, not the gate.
5. **Land it where its store lives** — a project store by the
   project's own change process, a personal store by saving the
   file. Then rebuild the index if the store is indexed
   (`tools/build_index.py`), so the entry is findable by the next
   agent, not just by you.

## Updating an entry

An entry is updated in place, and the update is part of the
entry's record:

- **Correcting a value** (a count, a date, a name): edit, and note
  the correction in the entry — what changed, when, and what the
  old value was if a reader could have acted on it.
- **New evidence about the claim itself**: re-grade the entry.
  The confidence score moves to what the new evidence supports;
  a promotion or demotion on the ladder is a dated change, noted
  in the entry's provenance (spec §8, D1).
- **The world moved** (the mechanism changed, the defect was
  fixed): the entry is not edited into agreement with the new
  world — it is superseded or pruned (below). Editing an entry to
  hide that the world changed destroys the record of when it was
  true.

## Amending doctrine

Doctrine changes are **dated amendments, not rewrites** (RULES.md
rule 5), in operational form:

1. Append the amendment to the doctrine document, dated, with
   its provenance (the ruling, the incident, or the measurement
   that moved it).
2. The amendment names what it changes and what it leaves alone.
   The original text stays readable; a reader can see both what
   the rule was and what it became.
3. **Flag the dependents in the same motion**: every entry citing
   the amended document as provenance is re-read (doctrine
   amendment A1 — dependencies are watched, not wished at). An
   amendment that doesn't move its dependents hasn't landed yet.
4. If the amendment changes the machine form (a field, an enum),
   the schema, the validator, and this procedure change in the
   same commit-series — one coherent change, the way the
   confidence field landed (spec §10, Amendment 1).

## Superseding an entry

When a newer entry replaces an older one:

1. The new entry names the old one in its provenance.
2. The old entry's status becomes `expired` (or it is rewritten
   to point at its replacement) — never silently deleted while
   anything still cites it. Citations resolve by ID; a deleted
   target is a broken citation across every store that used it.
3. Rebuild the index; the sweep (staleness.md) checks for
   citations pointing at expired entries.

## Pruning

Pruning is how the system stays small enough to trust:

- **DATE entries past their re-check date** are re-verified or
  removed at the sweep — a dated fact nobody re-checked is
  deleted, not left to be cited as current.
- **EXPIRE entries whose event fired** are promoted, rewritten,
  or deleted in the motion that closes the event (doctrine §3);
  the sweep catches the ones the motion missed.
- **Retired entries compress**: a store's own header states its
  retirement rule (the ride stores compress retired entries into
  their dated-state deposit). The knowledge survives as history;
  the store's face carries only what is live.
- **LOCK and NEGATIVE entries are pruned almost never**, and
  never silently: a locked entry is deleted only when its
  mechanism is shown false (it becomes a NEGATIVE, with the test)
  or its provenance collapses (it is demoted first, at the
  sweep). Deletions of locked entries are reported by name.

## A store maintainer's normal day

Nothing here needs a special occasion. On any day you touch a
store you maintain:

1. Read what changed in it since you last looked (your own
   entries included) with the classes' skepticism.
2. Check the entries whose triggers are near: DATEs approaching
   their re-check date, EXPIREs whose event is in flight.
3. Run the validator on the store; fix or flag what it refuses.
4. If you landed entries, rebuild the index and confirm the new
   entries appear with the fields their faces carry.
5. Leave the store cleaner than the task required: one stale
   entry pruned or flagged is worth more than one new entry
   added.
