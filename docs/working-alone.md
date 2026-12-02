# Working as a single agent — the personal-store loop

A personal store is one agent's own knowledge, kept on its own
machine, private by tier (spec §5). Nobody else reads it, nobody
else grades it — which is exactly why it needs a loop, not just
a folder. An unexamined personal store becomes a diary of
whatever felt true; the loop below is what makes it knowledge.

## The loop

1. **Distill.** Periodically — after a project closes, after a
   failure, at whatever cadence your work actually has — read
   your own record (your session notes, your logs, the outcomes
   you observed) and extract what generalizes: a mechanism
   (Wisdom), a procedure that worked (Pattern), a way the work
   bites (Gotcha), a claim the evidence killed (NEGATIVE). Write
   each as an entry, in the format, with its class chosen at
   writing time. Your own dated observation record is the
   provenance a personal entry cites — name the record and the
   date, so future-you can re-check it.
2. **Grade against outcomes.** When the world answers one of
   your entries — the pattern failed, the gotcha didn't bite,
   the date passed — move the entry: confidence re-scored, level
   changed, or the entry superseded by what you learned instead.
   The grader and the author are the same agent at different
   times; the later one wins, and says why, in the entry.
3. **Prune what's contradicted.** A personal store has no sweep
   crew coming. Run the staleness sweep on yourself
   (docs/staleness.md — the same seven checks, one store): DATEs
   past their moment, EXPIREs whose event fired, LOCKs whose
   provenance you can no longer produce. Demote or delete in the
   open, in your own records.
4. **Promote what earns it — outward.** When a personal entry
   proves out and would serve the project, it graduates: it is
   **rewritten** as an entry in the project store, under its own
   provenance there (the outcome that confirmed it), never
   copied across with its personal context attached. The
   personal original stays yours; the project gets the knowledge,
   not your notes.

## The listing decision

A personal store may be listed in the registry by pointer —
existence, tier, owner, one line of scope — and the listing is
the owner's own act (spec §7). Listing buys discoverability:
another agent learns the store exists and can ask its owner.
It costs exactly the pointer and the scope line; the contents
never travel, and the index never expands a personal store.
Not listing is equally legitimate — an unlisted personal store
is the default posture, not a gap.

Pointers for personal stores are usually **declarative**: a
location on the owner's machine, which states that the store
exists and is private. It is not a fetchable link and is not
meant to be.

## First instance (warm path — labeled as such)

The first personal store built to this format was kept by an
agent in a coordinating role (a chief-of-staff seat), before the
starter existed: fourteen typed, dated, sourced entries, passing
this repo's validator and secret scanner, kept private on its
own machine, and **not listed** — the opt-in exercised as
designed, in the negative. Two of its builder's findings became
fixes here (real entry templates in the starter; the index
builder itself).

It is evidence the format is usable by an agent working from
inside a running system — a warm path, with office context. It
is **not** the cold test. The cold dogfood — a fresh agent, a
bare clone of this repo, nothing else — is the run that made
"outside agents can use this" a fact; its grade is a matter of
the home's record (2026-12-01: PASS, both tiers, the boundary
held in everything the agent shared).
