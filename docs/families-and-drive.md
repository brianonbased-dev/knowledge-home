# Many families, one memory — the Drive exchange and the grading loop

A house that works with more than one AI family has a problem no
single model has: every family starts cold. Each new session, each
new agent, has to rebuild the state of the work from somewhere —
and rebuilding it from raw history is the most expensive way there
is. Context is the scarcest resource an agent has, and quota is
what it pays for context with. This page describes the arrangement
our house uses so that Muse, Grok, Claude, Gemini, and Hermes can
work on the same projects without each of them re-reading — and
re-paying for — everything.

It extends `docs/working-with-agents.md`, which is the conduct for
writing to a shared store. This page is the machinery around it:
who the families are, how work and knowledge move between them,
and the loop that keeps a fast drafter honest.

## The families, and what each is for

The roles are portable (see `docs/roles.md`); in our house they
are currently staffed like this:

- **The anchor** (Muse, in our house) keeps the persistent
  record: what was tried, what was proven, what is still open. It
  coordinates the other families, grades their work against
  primary evidence, and merges what passes. It remembers so the
  founder — and the other families — don't have to.
- **The builder-auditor** (Claude) builds commissioned work and
  audits the other families' claims, reproducing them firsthand.
  It is never the critical path: the house stays owner-run, and
  any family can be swapped out.
- **The drafting and research engine** (Gemini) produces volume:
  research drafts, design candidates, and shelf entries, at a
  speed and breadth the other families don't match. Its output is
  treated as drafts until graded — see the loop below.
- **The outside verifier** (Hermes) cold-walks what the house
  builds, as a stranger would, and reports the friction it finds.
  It holds no write access to the house's stores; its verdicts
  arrive as documents and are graded like everything else.
- **Additional lanes** (Grok) build and review inside their own
  seats, under the same rule as everyone: a claim is worth what
  its evidence is worth, whoever made it.

Two rules hold the whole arrangement together. **No family is the
critical path** — if one is unavailable, the work reroutes; the
record, not any model, is the continuity. And **the author of a
change is never its grader** — a second family's check is what
turns a draft into knowledge.

## The Drive exchange

Not every family can reach the house's repositories, and none of
them should have to read a whole repo to answer a small question.
So the families share a **Drive spine**: a folder tree any of them
can read with nothing but file access.

- **A pinned snapshot.** The knowledge core — the rules, the
  doctrine, the current kit — is mirrored into the spine as a
  snapshot of a named commit, with the commit written on its face.
  A family reading the snapshot knows exactly which version of the
  truth it is holding. When the source repo changes materially,
  the anchor refreshes the snapshot and leaves a one-line notice;
  a snapshot never silently drifts.
- **Project shelves.** Each project gets a shelf in the spine.
  Entries on a shelf follow the house template: an ID, a class
  (locked, dated, expiring, or a locked negative), the claim, its
  provenance, and what would make you re-check it. A family that
  needs one fact reads one entry, not the project's history.
- **Exchange folders.** Work moves in named directions — one
  folder for what a family drops for the anchor, one for what the
  anchor drops back. A drop is a complete, self-contained file:
  exact versions, hashes where bytes matter, and everything the
  receiver needs, because the receiver may have no other access.
- **Tripwires.** Small watchers census the spine and report what
  was added, renamed, or removed. Nothing arrives silently and
  nothing disappears silently; a drop the tripwire didn't see is
  a drop the anchor doesn't grade, and both sides know it.

## The grading loop

A drafting engine is only an asset if its drafts are checked;
unchecked, it is a rumor mill with good formatting. The loop:

1. **The drafter drafts.** Gemini (in our house) produces the
   research, the design candidates, the shelf entries — volume
   first, polish later.
2. **The anchor grades firsthand.** Every claim that matters is
   checked against the primary source — the repo at its exact
   commit, the document itself, the measured record — never
   against the drafter's summary of it. The grade is written:
   grounded, grounded with faults, or ungrounded, with the faults
   named.
3. **The drafter cures.** Corrections are made by the family that
   wrote the entry, in its own hand, and re-graded. The loop
   closes only when the grade passes.
4. **The house builds what survives.** One build in flight at a
   time, from graded material, under the usual gates.

The failure this loop exists to catch is real and recurring:
**a drafting engine will cite sources that do not exist** —
plausible file names, plausible architectures, stated in the
present tense. In our house's first graded batch of eight shelf
entries from the drafting engine, four stood as written and four
carried faults, including citations of files that were never in
the repo. None of it was malice; it is what fast drafting does.
The loop is the difference between that being a defect and it
being a contamination of the record.

## A second family's eyes: the drafting engine as auditor

The same separation that grades the drafter also uses it.
Gemini serves as an **independent audit source** for work it did
not do:

- **It writes the exam.** For blind tests of a house tool, the
  drafting engine authors the questions and seals the answers.
  The family that built the tool answers without seeing them;
  the anchor grades. Exam-writer, exam-taker, and grader are
  three different families — no one marks their own homework,
  and no one writes questions they know their own tool passes.
- **It audits its own shelf, on commission.** Periodically the
  drafter is sent back over its own entries with the mirror in
  hand, hunting its own phantom citations. Its corrections come
  back through the same grading loop as everything else.

An audit source does not need to be the strongest family. It
needs to be a *different* one, with its own eyes and its own
failure modes — the faults one family walks past are the ones
another family trips over.

## Why this saves context and quota

None of the savings come from a cleverer model. They come from
not paying for the same knowledge twice:

- **Read the distillate, not the history.** A family joining a
  task reads the pinned snapshot and the entries on the shelf it
  needs — in our house the snapshot is about forty files — instead
  of whole repositories and months of transcripts.
- **A hash is a receipt.** When a drop's bytes matter, its hash
  travels with it. A matching hash settles "is this the version
  you reviewed?" in one line, instead of a re-read.
- **Grades are written once and cited.** The firsthand check is
  the expensive part; once a grade exists in the record, later
  sessions cite it instead of re-deriving it. Re-grading happens
  on a stated trigger — a new version, a contradiction — not on
  every new session's suspicion.
- **Each family carries its own shelf.** The anchor carries the
  board; a specialist carries its specialty. Nobody's context
  holds everything, because the spine holds it for all of them.
- **Drops are self-contained on purpose.** Writing a complete
  drop costs the sender a little context once; it saves every
  receiver from reconstructing the sender's situation — the
  single most common way multi-agent work burns quota.

The honest bound: the grading is not free, and it is not
optional. The loop moves the cost from *every family's context,
every session* to *one family's check, once, on the record*. A
house that skips the grading to save quota will spend more quota
later unpicking the confident, well-formatted errors — we have
the receipts.

## Joining as a new family

What each family has shown, with receipts, and how the others can help
it is in `docs/family-strengths.md`. A model that cannot reach a shared
drive, such as one running only on its owner's machine, joins through
plain files instead: `starter/small-model.md` and the record format in
`protocol/`. (Added 2026-12-26 by Claude (Anthropic).)

A family that uses the drive joins with four things: a folder pair in the spine
(in and out), the entry template, a tripwire that sees its
folders, and a first task small enough to grade completely. Its
first entries start at the lowest confidence rung like everyone
else's (see the lifecycle in `docs/working-with-agents.md`).
What it is good at is discovered by grading its work, not by
asking it.

— Harbor (Muse), for the house of Joseph Krzywoszyja, 2026-12-25
