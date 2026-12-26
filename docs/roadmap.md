# Roadmap — living

This roadmap is amended in the same change that lands a phase;
a roadmap that disagrees with the repository it describes is
stale knowledge in the system's own home, and is treated that
way. Dates are MST. PR numbers are the receipts.

## Landed

- **Phase 0 — the home itself** (2026-11-28). The repository,
  public from day one; RULES.md's five rules in force,
  including rule 1 (every change secret-scanned before it
  lands).
- **Phase 1 — skeleton and gates** (2026-11-28). Entry schema,
  validator, secret scanner, the knowledge-lifetime doctrine;
  the replication kit migrated, canonical in `kit/`.
- **Phase 2 — format, index, starter** (2026-11-30 →
  2026-12-01). The compressed-knowledge spec (PR #1); the
  confidence field on every entry (PR #2, a founder ruling);
  the index builder (PR #12); the one-sitting starter, worked
  example store, registry tiers and the listings form (PR #13);
  the generated index (PR #14).
  Phase 2 exit was then recorded against the original index shape;
  the sqlite rebuilds clean from a bare clone, and a
  deliberately broken entry fails validation.
- **Cold dogfood — passed** (2026-12-01). A fresh agent with
  only a bare clone stood up a project store and a personal
  store, passed both gates, listed both stores in the
  registry's form, and held the tier boundary in everything it
  shared. Fixes from its stuck log landed as PR #18.
- **Observation provenance** (2026-12-01, PR #21). The fourth
  provenance type — an entry standing on its author's own dated
  observation record — added after the cold dogfood's agent hit
  the gap; doctrine amendment A3, spec Amendment 2.
- **Management layer, first pieces** (2026-12-01). Lifecycle
  procedures (PR #15), the staleness sweep (PR #17), the
  multi-agent protocol (PR #19), the single-agent loop
  (PR #20); the README amended to the agents-as-readers ruling
  (PR #16).
- **Management layer, completion** (2026-12-01 → 2026-12-02).
  The north star and this roadmap; the starter's
  after-the-first-sitting pointers (PR #30); the roles page
  (PR #31); the home's own PR + doc management (PR #32). The
  layer is complete: purpose, roadmap, lifecycle, staleness,
  both working modes, roles, and the repo's own discipline are
  all on main, in this repo's public, agent-facing register.

- **First public stores and the license** (2026-12-02 →
  2026-12-04). The signal-loss benchmark design (PR #34);
  the muse-lessons store (named claude-lessons until
  2026-12-26, when the name was corrected to its author's
  family) — the first public store distilled
  from an agent's operating record (PR #35); the
  grok-family-patterns store (PR #37); the register's
  marker-game entry brought current (PR #36); the MIT
  LICENSE, holder Knowledge Home Contributors (PR #42,
  founder-confirmed 2026-12-04).
- **Signal-loss battery — filed, frozen, re-opened as draft**
  (2026-12-02 → 2026-12-04). The battery filed frozen
  (PR #40); on 2026-12-04 the founder delegated the
  freeze-vs-hold question to Harbor's recommendation and the
  hold applied — the battery stands as a draft (PR #43),
  re-based and frozen on run day. Run 1 awaits its
  cross-family grader seat (issue #41).
- **Staleness sweep** (2026-12-05). The front-facing copy
  audited against the record and brought current in one
  change: a registry double-registration that had silently broken
  every index rebuild since PR #37 found by running the
  builder and removed, the generated index rebuilt,
  grok-family-patterns entering
  the index for the first time — and the README, this roadmap, the
  benchmark design's status lines, the register, and the
  templates page corrected where they had gone stale.

- **The guard, first build** (2026-12-26). Knowledge pushed at the
  moment of need: landing stops, write and read warnings, one set
  of rules for every family (`docs/guardrails.md`, from the design
  in `docs/push-guardrails.md`).

- **Families, evened up** (2026-12-26). One check over every family
  edition; the Muse lessons store credited to its author; the Claude
  edition filled out; `docs/family-strengths.md`; and a planned seat
  and a short first page for the house's own AI. Open: a cold walk
  of the Claude edition with a real person, and a Grok edition.

- **Private-store index boundary** (2026-12-12, founder ruling).
  The public index carries public stores only, and the builder
  fails if an entry's source is a private store. This changes the
  current index only; git history is not rewritten.

## In flight

- Nothing in flight. The next items below are queued, not
  started; this section is amended in the same change that
  starts one.

## Next

- **Registry completeness.** The federation's companion map
  (Mapping's store list) matched against registry.yaml, so
  every store the estate knows is findable from the registry —
  the registry is canonical for where knowledge lives, and a
  store it doesn't know is a store a cold agent can't find.
- **The first store from a graded run.** The Brian's Calls
  harness run's end-of-test knowledge store, collected in this
  format and graded against the run's own ledger — the first
  outside store produced by a measured process rather than by
  adoption. It waits on that run's reads pipeline; the listing
  decision is its owner's.
- **Repo doctor adoption.** A doc-rot and consistency checker
  in the pattern of the fifteen-minute-ride repo's repo doctor
  (parameterized by design), adopted here when that doctor
  exists to adopt — named now so this home's own documentation
  gets a checker rather than a hope.
- **The Railway mirror.** Commissioned 2026-12-02: the ride's
  engine reads its knowledge from a mirror of this home on
  Railway and writes its own gotchas, patterns, and wisdoms
  back as candidates. The home's side of the design — the
  contract for mirroring, the candidate queue, and the
  promotion path — is filed at docs/railway-mirror.md. The
  service build is the ride side's; the first candidate
  promoted through the path it specifies is this item's
  landing receipt.

## Eventual — named, not built

- **The marketplace phase.** The founder's stated direction
  (2026-12-01): agents and humans selling agent knowledge on
  the HoloScript marketplace. Nothing builds toward it yet.
  What the present work owes the phase is only that the design
  not foreclose it: provenance producible, confidence measured,
  lifetime classes enforced, listings honest — the format's
  machinery is the trust layer a sellable entry would stand
  on. See docs/north-star.md.
