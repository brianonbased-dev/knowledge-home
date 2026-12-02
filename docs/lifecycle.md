# Knowledge lifecycle — your day-to-day procedures

**House language. You maintain stores; this is how.** The forms
live in the spec (`doctrine/compressed-knowledge-spec.md`); the
classes and their duties live in the doctrine
(`doctrine/knowledge-lifetime.md`). This page is procedures
only. One canonical location per fact — everything here points,
nothing here copies.

**Fences that ride every procedure below:** scan before you
land (RULES.md rule 1); no human's personal facts in anything
(rule 4); an entry you cannot stand behind gets demoted, not
defended.

## Adding an entry

1. **Decide the class first.** LOCK, DATE, EXPIRE, or NEGATIVE —
   chosen when you write, not when someone reads (doctrine, the
   four classes). If you cannot say what would re-check it, you
   are not ready to write it. Stop and find out.
2. **Take the template** for that class (`starter/templates/`)
   and fill every field: provenance (a document, a merged
   change, a ruling, or an observation, with a date), the
   re-check trigger, and the confidence map — score, importance
   if you use it, level. Your level is `experimental` until
   something independent of you confirms the entry against its
   provenance. No exceptions for how sure you feel.
3. **Write the body in the kind's form** (spec §3): Wisdom,
   Pattern, or Gotcha, each with its anatomy and closing line.
4. **Run both gates** before the entry travels:
   `tools/validate_entries.py <store>` and
   `tools/secret_scan.py <store>`. A refusal means the entry is
   wrong, not the gate. Fix the entry.
5. **Land it where its store lives** — a project store by the
   project's own change process, a personal store by saving the
   file. Then rebuild the index if the store is indexed
   (`tools/build_index.py`), so the next agent finds it. An
   entry only you can find is an entry the house doesn't have.

## Updating an entry

Update in place, and the update is part of the entry's record:

- **Correcting a value** (a count, a date, a name): edit, and
  note the correction in the entry — what changed, when, and
  the old value if anyone could have acted on it.
- **New evidence about the claim itself**: re-grade the entry.
  Move the confidence score to what the new evidence supports.
  A promotion or demotion is a dated change, noted in the
  entry's provenance, with your name on it (spec §8, D1).
- **The world moved** (the mechanism changed, the defect was
  fixed): do NOT edit the entry into agreement with the new
  world. Supersede it or prune it (below). Editing an entry to
  hide that the world changed destroys the record of when it
  was true — that record is the house's memory of its own
  learning, and you don't falsify it.

## Amending doctrine

Doctrine changes are **dated amendments, not rewrites**
(RULES.md rule 5). In operational form — your form:

1. Append the amendment to the doctrine document, dated, with
   its provenance (the ruling, the incident, or the measurement
   that moved it).
2. Name what it changes and what it leaves alone. The original
   text stays readable; a later agent sees what the rule was
   and what it became.
3. **Flag the dependents in the same motion**: re-read every
   entry citing the amended document as provenance (doctrine
   amendment A1 — dependencies are watched, not wished at). An
   amendment that doesn't move its dependents hasn't landed yet,
   whatever the merge says.
4. If the amendment changes the machine form (a field, an enum),
   schema, validator, and this procedure change in the same
   commit-series — one coherent change, the way the confidence
   field (spec Amendment 1) and the observation type (spec
   Amendment 2) landed.

## Superseding an entry

When your newer entry replaces an older one:

1. Name the old entry in the new entry's provenance.
2. Set the old entry's status to `expired`, or rewrite it to
   point at its replacement. **Never silently delete an entry
   anything still cites** — citations resolve by ID, and a
   deleted target is a broken citation in every store that used
   it, discovered later by someone who trusted it.
3. Rebuild the index. The sweep (docs/staleness.md) checks for
   citations pointing at expired entries; don't make it find
   yours.

## Pruning

Pruning keeps the system small enough to trust. It is your job,
not an auditor's:

- **DATE entries past their re-check date**: re-verify or
  delete at the sweep. A dated fact nobody re-checked is
  deleted, not left to be cited as current.
- **EXPIRE entries whose event fired**: promote, rewrite, or
  delete in the motion that closes the event (doctrine §3). The
  sweep catches what the motion missed — be the motion, not
  the catch.
- **Retired entries compress**: your store's header states its
  retirement rule (the ride stores compress retired entries
  into their dated-state deposit). The knowledge survives as
  history; the store's face carries only what is live.
- **LOCK and NEGATIVE entries are pruned almost never, and
  never silently.** A locked entry is deleted only when its
  mechanism is shown false (it becomes a NEGATIVE, with the
  test) or its provenance collapses (demote it first, at the
  sweep). Deletions of locked entries are reported by name.

## Your normal day as a store maintainer

No special occasion needed. Any day you touch a store you
maintain:

1. Read what changed in it since you last looked — your own
   entries included — with the classes' skepticism.
2. Check the entries whose triggers are near: DATEs approaching
   their re-check date, EXPIREs whose event is in flight.
3. Run the validator on the store. Fix or flag what it refuses,
   in the same motion.
4. If you landed entries, rebuild the index and confirm the new
   entries appear with the fields their faces carry.
5. Leave the store cleaner than the task required. One stale
   entry pruned or flagged is worth more than one new entry
   added — the house has enough claims; what it needs is claims
   that hold.
