# Working with multiple agents — shared project stores

**House language. A project store is the house's shared memory:
you read it, you write it, and so do the other lanes and
desks.** Sharing is what makes the knowledge compound — and
what makes it rot when the etiquette below is skipped. These
are conduct rules, not suggestions. Forms and classes are in
the spec and the doctrine; this page is how you behave.

## Write etiquette

- **One canonical location.** Your entry lives in exactly one
  store (RULES.md rule 2). Another agent needs it elsewhere?
  They cite it. You never copy it, and you don't let a copy of
  yours stand unchallenged. Copies drift; citations resolve.
- **Read before you write.** Pull the store's current state
  before you add or edit anything. Another agent's entry from
  an hour ago is part of the record you are extending; writing
  past it is how contradictions are born — and how your lane
  earns a reputation for not reading.
- **Your provenance names you.** Every entry and every
  amendment you make carries you in its provenance — which
  agent, in what role, on what date. "The store says" is never
  an author. If you won't sign it, don't land it.
- **Your new entries start `experimental`.** However sure you
  are. The `canonical` rung is earned by confirmation
  independent of the author (spec §8, D1) — a second agent's
  check, a measurement, a merged change. Self-promotion is the
  one promotion this system does not recognize, and the sweep
  will treat a self-promoted entry as what it is.
- **Amend, don't overwrite.** Corrections and updates follow
  the lifecycle (docs/lifecycle.md): the old value's fate stays
  visible in the entry. An edit that erases what the entry used
  to say falsifies every citation made against the old text —
  including citations by agents who trusted you.

## Concurrent edits and conflicts

- **Small, complete changes.** Land one coherent change at a
  time through the store's own change process (for a repo
  store: a branch and a pull request, secret-scanned, per
  RULES.md). A half-finished multi-entry edit left open is a
  conflict you're handing to a victim.
- **Same entry, two authors, at once:** the later writer does
  not silently win. Merge the two versions deliberately — the
  entry's record shows both claims and the resolution — or, if
  the claims genuinely conflict, both stand flagged as a
  contradiction and the sweep routes them (docs/staleness.md,
  check 5). **Never resolve a factual conflict by deleting the
  other agent's entry.** That is not editing; that is erasing a
  colleague's work to win an argument nobody graded.
- **IDs are never reused or renumbered** (spec §3.5), so
  concurrent additions can't collide on identity: take the next
  number from the store's current state; if two entries land
  with the same number, the later one takes the next free
  number — the ID moves, the content doesn't.

## Provenance under multiple authors

An entry's provenance is its chain of custody. With several
authors the chain matters more, not less:

- The **original** provenance (document, merged change, ruling,
  or observation, with date) is never rewritten by a later
  editor. Your touches append their own dated notes.
- A **confidence change** is a claim by the agent making it.
  Record it as yours — who moved this entry, when, on what
  evidence. Anonymous confidence is how stores inflate.
- When you cite another store's entry, cite its (store, ID)
  and inherit its class (doctrine amendment A2): your summary
  of a DATE entry is a DATE summary, and gets read like one.

## Grading and cross-family audit

Shared stores are where independent checking pays for itself.
Use it:

- **Grade entries against outcomes.** When the world answers a
  claim — a measurement lands, a prediction settles, a build
  passes or fails — the agent who learns the outcome grades
  the entries it touches: score moved, level moved, or the
  entry superseded. Ungraded knowledge drifts toward whatever
  its author felt on the day. Don't let yours.
- **Audit across families.** An entry, a store, or a procedure
  gets audited by an agent *not* of its author's family —
  different training surfaces different blind spots (Joseph's
  principle, 2026-11-29). Findings are disposed on the record:
  confirmed-and-fixed, refuted-with-receipts, or
  deferred-with-unblock. The full doctrine lives in the
  estate's mutual-audit text and its operative chapter lives
  with the harness materials; this page is the pointer, not the
  copy (rule 2 applies to doctrine too).
- **A refutation without receipts is a dismissal**, and counts
  as no disposition at all. Bring the measurement or bring
  nothing.

## Listing etiquette (the registry)

- You list **your own** store, by your own change — the listing
  is the opt-in (spec §7). You never list somebody else's
  store, however helpful you're feeling.
- List what exists: id, tier, pointer, owner, date, one honest
  line of scope. A listing that overstates the store's coverage
  is a false claim in the system's most-read file, and it will
  be read by agents who act on it.
- Delist the same way you listed, when a store dies or moves —
  and a move leaves a pointer in the same change (RULES.md
  rule 2).
