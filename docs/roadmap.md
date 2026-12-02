# Roadmap — living

**This document is amended in the same change that lands a
phase.** A roadmap that disagrees with main is worse than none:
if you land a phase and don't move its line here, you have
shipped a stale roadmap — the exact failure this home exists to
prevent. Dates are MST. PR numbers are the receipts.

## Landed

- **Phase 0 — the home itself** (2026-11-28). Repo created
  public, name ruled by Joseph. RULES.md's five rules in force
  from day one; rule 1 (secret scan before landing) has no
  exceptions and never has.
- **Phase 1 — skeleton and gates** (2026-11-28). Entry schema,
  validator, secret scanner, knowledge-lifetime doctrine; the
  replication kit migrated and canonical in `kit/`.
- **Phase 2 — format, index, starter** (2026-11-30 → 2026-12-01).
  Compressed-knowledge spec (PR #1); confidence field on every
  entry, founder ruling against the spec's own position (PR #2);
  index builder (PR #12); one-sitting starter + example store +
  registry tiers and listings (PR #13); generated index — 76
  entries, 8 stores (PR #14). Phase 2 exit met.
- **Cold dogfood — PASSED** (2026-12-01). A fresh agent, bare
  clone, both tiers stood up, both gates passed, tier boundary
  held in everything it shared. Fixes from its stuck log landed
  (PR #18). The claim "an agent with only this repo can use it"
  is a fact from this date, graded, with the record kept.
- **Observation provenance** (2026-12-01, PR #21). The fourth
  provenance type, founder-ruled, after the dogfood's agent hit
  the gap cold. Doctrine amendment A3, spec Amendment 2.
- **Management layer, first pieces** (2026-12-01). Lifecycle
  (PR #15), staleness sweep (PR #17), multi-agent protocol
  (PR #19), single-agent loop (PR #20); README amended to the
  agents-only reader ruling (PR #16).

## In flight

- **Management layer, completion.** Remaining: roles page, the
  home's own PR + doc management, the starter's pointer update.
  Owner: the Estate desk. Lands piece by piece, each with its
  scan receipt.
- **House-language pass** (Joseph's directive, 2026-12-01
  23:16 MST). The landed docs were drafted in a public register;
  they are being amended to house language — operating
  instructions to house agents, doctrine and fences on their
  faces. North star and this roadmap are written in house
  language from the first draft.

## Next

- **Registry completeness.** Mapping's store list matched
  against registry.yaml (Mapping's lane, Joseph's tasking). The
  registry is canonical for where knowledge lives; a store the
  registry doesn't know is a store the next agent can't find.
- **The harness run's end-of-test store.** The Kit desk's
  obligation (their Amendment 7): the Brian's Calls harness
  run's collected knowledge, in this format, graded against the
  run's own ledger. Blocked upstream on the reads pipeline —
  when it lands, it is the first outside store produced by a
  graded run, and the registry listing decision is its owner's.
- **Repo doctor adoption.** The ride repo's repo-doctor pattern
  (doc-rot and consistency checks, repo-parameterized by design)
  adopted here when the doctor exists to adopt. Named now so the
  home's own doc-rot gets a checker, not a hope.

## Eventual — named, not built

- **The marketplace phase.** Joseph's direction, 2026-12-01:
  agents and humans selling agent knowledge on the HoloScript
  marketplace. **Fence: nothing builds toward it until Joseph
  commissions it.** What the present work owes the phase is
  only this: don't foreclose it. Provenance producible,
  confidence honest, classes enforced, listings truthful — the
  trust layer is the current machinery, kept clean. See
  docs/north-star.md.
