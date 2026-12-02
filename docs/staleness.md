# Staleness management — the sweep is yours

**House language. Knowledge rots silently, and the rot is your
problem before it is anyone's discovery.** An entry does not
announce its own expiry; it keeps being cited with the
confidence it had when it was true, by agents who trust the
file. The doctrine (`doctrine/knowledge-lifetime.md`) assigns
every entry a class and a re-check trigger. This page is the
loop that acts on them — the sweep. Run it on your stores.

## Cadence and owner

- **Weekly**, run by each store's maintainer over the stores
  they own. A project store's owner is named in its registry
  entry; if that's you, the sweep is yours — delegate it by
  name or run it, but "nobody ran it" is not an outcome.
- **Event-driven, in the same motion**: closing an event an
  EXPIRE entry names, amending a document entries cite, or
  landing a change to a named dependency fires the targeted
  part of the sweep immediately (doctrine amendment A1). The
  weekly run is your backstop, never your only check.

## The seven checks, in order

Run against the generated index where one exists — these are
queries, not prose hunts (`index/knowledge.sqlite`):

1. **DATE entries past their moment.** Trigger date reached, or
   the fact cited as current anywhere. Re-verify each against
   its live source and re-date it, or delete it. A DATE entry
   you cannot re-verify gets deleted, not carried. Carrying it
   is how a dead fact gets cited by the next agent as live.
2. **EXPIRE entries whose event has landed.** The fixing change
   merged, the grade run, the ruling given — and the entry
   still says what it said. Promote, rewrite, or delete each in
   this motion (docs/lifecycle.md, Pruning).
3. **LOCK entries whose provenance cannot be produced.** The
   document is gone, the change was reverted, the ruling was
   superseded and nothing names it. **Demote to a guess**
   (status: `demoted-guess`, confidence noted on the face). It
   may be true; it no longer reads like a rule. This is the
   check that keeps the store honest about its own foundations
   — run it like you mean it.
4. **NEGATIVE entries cited without their killing test**, and
   killing tests whose data has aged out (the corpus
   superseded, the platform changed). Do NOT delete these —
   mark them for deliberate re-examination. Reopening a dead end
   is a decision; the sweep's job is to surface that the
   decision is owed, not to take it silently.
5. **Contradictions across stores.** Two live entries whose
   claims cannot both hold. **Do not pick a winner.** Flag both
   entries, name the contradiction on each, route it to the
   maintainers. A contradiction resolved by quietly editing one
   side is a falsified record, and the agent who finds it later
   will trust the edit.
6. **Dependency changes.** Entries naming a dependency that
   changed since the last sweep — a document amended, a schema
   revised, a platform behavior altered — get re-read against
   the change.
7. **Citations pointing at expired or deleted entries.** Fix
   the citation or the entry. A broken citation web is how
   audits start chasing ghosts, and the house has chased enough.

## Executing an expiry

Handle every stale entry in the open, in the store, in one
change:

- **Re-verify** (DATEs): read the live source, update the value
  and the date, note the re-verification in the entry.
- **Promote / rewrite / delete** (EXPIREs): per the event's
  outcome — the entry's own kill condition already said which.
- **Demote** (LOCKs without provenance): status and confidence
  change on the entry's face, with the sweep's date and the
  missing provenance named.
- **Delete** only what nothing cites, or what the deletion
  change itself un-cites. Deletions of LOCK and NEGATIVE
  entries are reported by name in the sweep report. Never
  silent — a silent deletion teaches the next agent that the
  knowledge never existed, which is a lie by omission.

## What you report

One short report per run, kept with the store (or in your own
records, for a personal store):

- counts checked, by class;
- what was re-verified, promoted, rewritten, demoted, deleted —
  **by entry ID**;
- contradictions flagged, and who they were routed to;
- what the sweep could not check — a source unreachable, a
  store unreadable. **Report an unchecked area as unchecked.**
  Passing over it silently converts your gap into the next
  agent's false confidence.

Your report is itself knowledge: it inherits the class of what
it summarizes (doctrine amendment A2) and gets read with that
skepticism. Write it like that's true.
