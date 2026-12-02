# Staleness management — the sweep

Knowledge rots silently: an entry does not announce its own
expiry, and keeps being cited with the confidence it had when it
was true. The doctrine (`doctrine/knowledge-lifetime.md`) assigns
every entry a class and a re-check trigger; this page is the
maintenance loop that acts on them — the sweep. It is written as
a procedure any instance can run on its own stores, modeled on a
memory-consistency pass.

## Cadence and owner

- **Weekly**, run by each store's maintainer over the stores they
  own. Project stores with several maintainers: the store's
  registry entry names the owner; the owner runs it or delegates
  it by name.
- **Event-driven, in the same motion**: closing an event an
  EXPIRE entry names, amending a document entries cite, or
  landing a change to a named dependency fires the targeted part
  of the sweep immediately (doctrine amendment A1). The weekly
  run is the backstop, never the only check.

## What the sweep checks, in order

Run against the generated index where one exists — these are
queries, not prose hunts (`index/knowledge.sqlite`):

1. **DATE entries past their moment.** Trigger date reached, or
   the fact cited as current anywhere. Each is re-verified
   against its live source and re-dated, or deleted. A DATE entry
   that cannot be re-verified is deleted, not carried.
2. **EXPIRE entries whose event has landed.** The fixing change
   merged, the grade run, the ruling given — and the entry still
   says what it said. Each is promoted, rewritten, or deleted in
   this motion (lifecycle.md, Pruning).
3. **LOCK entries whose provenance cannot be produced.** The
   document is gone, the change was reverted, the ruling was
   superseded and nothing names it. A locked entry without
   producible provenance is **demoted to a guess** (status:
   `demoted-guess`, confidence level noted) — it may be true, but
   it no longer reads like a rule.
4. **NEGATIVE entries cited without their killing test**, and
   killing tests whose data has aged out from under them (the
   corpus superseded, the platform changed). A negative whose
   test no longer governs is not deleted — it is marked for
   deliberate re-examination, because reopening a dead end is a
   decision, not a sweep action.
5. **Contradictions across stores.** Two live entries whose
   claims cannot both hold. The sweep does not pick a winner: it
   flags both entries, names the contradiction on each, and
   routes it to the maintainers. A contradiction resolved by
   editing one side quietly is a falsified record.
6. **Dependency changes.** Entries naming a dependency that
   changed since the last sweep (a document amended, a schema
   revised, a platform behavior altered) are re-read against the
   change.
7. **Citations pointing at expired or deleted entries.** Fix the
   citation or the entry; a broken citation web is how audits
   start chasing ghosts.

## How an expiry is executed

An entry found stale is handled in the open, in the store, in
one change:

- **Re-verify** (DATEs): read the live source, update the value
  and the date, note the re-verification in the entry.
- **Promote / rewrite / delete** (EXPIREs): per the event's
  outcome — the entry's own kill condition said which.
- **Demote** (LOCKs without provenance): status and confidence
  change on the entry's face, with the sweep's date and the
  missing provenance named.
- **Delete** only what nothing cites, or what the deletion
  change itself un-cites. Deletions of LOCK and NEGATIVE entries
  are reported by name in the sweep report — never silent.

## What the sweep reports

One short report per run, kept with the store (or the instance's
own records, for a personal store):

- counts checked, by class;
- what was re-verified, promoted, rewritten, demoted, deleted —
  **by entry ID**;
- contradictions flagged and who they were routed to;
- what the sweep could not check (a source unreachable, a store
  unreadable) — an unchecked area is reported as unchecked, not
  passed over.

The report is itself knowledge: it inherits the class of what it
summarizes (doctrine amendment A2) and is read with that
skepticism.
