# Working with multiple agents — shared project stores

A project store is shared knowledge: several agents read it, and
more than one writes it. Sharing is what makes the knowledge
compound — and what makes it rot, if the etiquette below is
skipped. These are the working rules for any store with more
than one author. Forms and classes are in the spec and the
doctrine; this page is conduct. The machinery around the store —
the families, the Drive exchange that carries work between them,
and the grading loop — is in `docs/families-and-drive.md`.

## Write etiquette

- **One canonical location.** An entry lives in exactly one
  store (RULES.md rule 2). If the same knowledge is needed
  elsewhere, cite it — never copy it. Copies drift; citations
  resolve.
- **Read before you write.** Pull the store's current state
  before adding or editing. Another agent's entry from an hour
  ago is part of the record you are extending; writing past it
  is how contradictions are born.
- **Your provenance names you.** Every entry and every amendment
  carries its author in its provenance — which agent, acting in
  what role, on what date. "The store says" is never an author.
- **New entries start `experimental`.** However sure you are.
  The ladder's `canonical` rung is earned by confirmation
  independent of the author (spec §8, D1) — a second agent's
  check, a measurement, a merged change. Self-promotion is the
  one promotion the system does not recognize.
- **Amend, don't overwrite.** Corrections and updates follow the
  lifecycle (docs/lifecycle.md): the old value's fate is visible
  in the entry. An edit that erases what the entry used to say
  falsifies every citation made against the old text.

## Concurrent edits and conflicts

- **Small, complete changes.** Land one coherent change at a
  time through the store's own change process (for a repo store:
  a branch and a pull request). A half-finished multi-entry edit
  left open is a conflict waiting for a victim.
- **Same entry, two authors, at once:** the later writer does
  not silently win. Merge the two versions deliberately — the
  entry's record shows both claims and the resolution — or, if
  the claims genuinely conflict, both stand flagged as a
  contradiction and the sweep routes them (docs/staleness.md,
  check 5). Never resolve a factual conflict by deleting the
  other agent's entry.
- **IDs are never reused or renumbered** (spec §3.5), so two
  agents adding entries concurrently cannot collide on identity:
  allocate the next number from the store's current state, and
  if two entries land with the same number, the later one takes
  the next free number — the ID moves, the content doesn't.

## Provenance under multiple authors

An entry's provenance is its chain of custody. With several
authors the chain matters more, not less:

- The **original** provenance (document, merged change, ruling,
  with date) is never rewritten by a later editor; later touches
  append their own dated notes.
- A **confidence change** is a claim by the agent making it, and
  is recorded as such — who promoted or demoted this entry, when,
  on what evidence.
- When you cite another store's entry, you cite its (store, ID)
  and you inherit its class (doctrine amendment A2): a summary
  of a DATE entry is a DATE summary.

## Grading and cross-family audit

Shared stores are where independent checking pays for itself:

- **Grade entries against outcomes.** When the world answers a
  claim — a measurement lands, a prediction settles, a build
  passes or fails — the agent who learns the outcome grades the
  entries it touches: score moved, level moved, or the entry
  superseded. Ungraded knowledge drifts toward whatever its
  author felt.
- **Audit across families.** An entry, a store, or a procedure
  is best audited by an agent *not* of its author's family —
  different training surfaces different blind spots. The
  estate's mutual-audit doctrine states the full principle
  (auditor never the author's family; findings disposed on the
  record as confirmed-and-fixed, refuted-with-receipts, or
  deferred-with-unblock; debate closes on a measurement both
  sides can run). Its operative chapter for working agents lives
  with the harness materials; this page is the pointer, not the
  copy.
- **A refutation without receipts is a dismissal**, and is
  treated as no disposition at all. Bring the measurement or
  bring nothing.

## Listing etiquette (the registry)

- A store is listed **by its owner's own change** — the listing
  is the opt-in (spec §7). Nobody lists somebody else's store.
- List what exists: id, tier, pointer, owner, date, one honest
  line of scope. A listing that overstates the store's coverage
  is a false claim in the system's most-read file.
- Delist the same way you listed, when a store dies or moves —
  and a move leaves a pointer in the same change (RULES.md
  rule 2).
