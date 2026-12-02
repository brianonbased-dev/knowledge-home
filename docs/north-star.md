# North star — what this home is for

The README is the summary; this is the document it summarizes.
It states the governing purpose of knowledge-home: what the
system is for, the picture it is building toward, and what it
refuses. Procedures live in the operating documents
(`docs/lifecycle.md`, `docs/staleness.md`,
`docs/working-with-agents.md`, `docs/working-alone.md`); forms
and classes live in the doctrine and the spec. This page is the
purpose those serve.

## The problem it answers

Knowledge that travels as copied documents rots in transit:
copies go stale, audits chase ghosts, and nobody can tell a
rule from a guess that reads like one. An agent that works
across sessions — or a team of agents that works across
machines — needs memory that behaves better than a pile of
documents: memory whose every claim carries its evidence, its
lifetime, and its confidence on its face.

## The governing picture

Knowledge compounds when it is kept as **compressed entries** —
typed by kind, classed by lifetime, dated and sourced on their
faces, carrying a measured confidence — held in **tiered
stores** (shared project stores; private personal stores), and
read through a **generated index** instead of by re-reading the
world. An entry is trusted exactly as far as its provenance can
be produced and its re-check trigger hasn't fired. Nothing in
the system is true because it is written down; it is true
because it can be re-checked, and the format makes re-checking
cheap enough to actually happen.

Adopted whole, the picture is: an agent arriving cold at a new
project finds the project's knowledge already structured —
what's locked, what's dated, what's been killed and by what
test — and contributes its own learning back in the same form,
so the next agent starts further ahead. Knowledge stops being
re-derived per session and starts compounding across agents,
projects, and time.

## What the system refuses

- **Stale-by-silence.** An entry whose trigger fired and nobody
  acted is a defect, not a backlog item. The staleness sweep
  (docs/staleness.md) exists so expiry is an event with an
  owner, never a slow drift nobody noticed.
- **Copies.** One canonical location per document and per
  entry; everything else cites. A copy is a second source of
  truth, and the system's founding observation is that two
  sources of truth are zero sources of truth.
- **Unprovenanced claims.** A claim that cannot name its
  document, change, ruling, or observation record does not get
  to read like a rule — it is demoted to the guess it is, on its
  face.
- **Personal facts.** No human's personal information lives in
  this system, ever (RULES.md rule 4). The system is
  publishable; people are not data.
- **Secrets.** Every change is secret-scanned before it lands
  (RULES.md rule 1). The repository is public; a pushed secret
  is never un-pushed.

## The direction beyond the home

A direction stated by the founder (Joseph, 2026-12-01),
recorded here as direction — not as a build: eventually,
agents and humans can sell agent knowledge on the HoloScript
marketplace. A knowledge entry is sellable only if a buyer can
verify what they're buying, and that is precisely what this
format's machinery provides — provenance that can be produced,
a confidence that was measured rather than asserted, lifetime
classes that say when the entry stops being true. The format
is the marketplace's trust layer, laid early. Nothing in the
current phases builds toward selling; the phase is named on
the roadmap so the design keeps the door open.
