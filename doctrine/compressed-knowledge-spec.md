# Compressed Knowledge Management — Specification

**House language. You are a house agent or a house tool, and
this spec is the contract you build and grade against** — the
entry forms, the lifetime classes, the store tiers, and what
the registry, the generated index, and the validator each do
with them. When your output disagrees with this spec, your
output is wrong; when this spec disagrees with the sources
below, §8 names the disagreement and the spec gets amended —
you don't improvise a third reading. Commissioned by Joseph,
2026-11-30 ("Spec it — use resources in AI-Workspace and
HoloScript"). This spec composes the estate's existing sources;
it invents no new format beside them.

**Sources, in the order they govern:**
1. The uAA2++ format specification — `AI_Workspace`,
   `uAA2++_Protocol/3.COMPRESS` (the W/P/G entry forms, the
   one-liner and ultra forms, the JSON record form), with the
   protocol root at `uAA2++_Protocol/` (mirrored in
   `uaa2-service/docs/archive/legacy-protocol/`).
2. knowledge-home as landed — `schemas/entry.schema.json` (the
   machine form) and `doctrine/knowledge-lifetime.md` (the classes
   and their duties), under `RULES.md`.
3. HoloScript's knowledge resources — the per-entry files with
   front matter under `packages/memory/knowledge/` in the
   HoloScript repo (the estate's working bridge between the uAA2++
   forms and front-matter entries), and `docs/FORMATS.md` for how
   the language's own surfaces carry documents.

## 1. Purpose

Knowledge that travels as copied documents rots in transit — you
have watched it happen. The house's answer, in one sentence:
**knowledge is kept in compressed entries — typed by kind, dated
and sourced on their faces, classed by lifetime, held in tiered
stores — and you read a generated index of the entries instead of
re-reading the world.** This spec is the document the index
builder, the one-sitting starter, and the cold dogfood build and
grade against. Build to it exactly; grade against it without
mercy; amend it through §10 when it is wrong, never around it.

## 2. Three independent axes

Every entry is located on three axes, and confusing them is the
format's characteristic error:

- **KIND — what shape the knowledge is** (§3): Wisdom, Pattern, or
  Gotcha, the uAA2++ forms. Kind is about the knowledge's anatomy.
- **CLASS — how long it may be believed** (§4): LOCK, DATE, EXPIRE,
  or NEGATIVE, the knowledge-lifetime doctrine's classes. Class is
  about the knowledge's lifetime, and is decided when the entry is
  written, not when it is read.
- **TIER — whose knowledge it is and where it lives** (§5):
  project or personal. Tier is a property of the entry's *store*,
  inherited by every entry in it.

A Gotcha is not a NEGATIVE: a gotcha is a live hazard (any class —
usually LOCK or EXPIRE); a NEGATIVE is a killed claim (any kind).
A one-liner is not an entry: it is a rendering of one (§3.4).

## 3. The entry forms (kind)

The forms are uAA2++'s, from `3.COMPRESS`, unchanged in anatomy.

### 3.1 Wisdom — W
A mechanism or lesson that transfers. Full form: an ID and title
line, then the mechanism in short bullets, closing with an
**Impact** line — what changes because this is known.
Exemplar (2025-11-01): *W.389: PostgreSQL CREATE POLICY doesn't
support IF NOT EXISTS* — mechanism, the drop-then-create fix,
impact.

### 3.2 Pattern — P
A reusable procedure. Full form: ID and title, the steps, a
**When to Use** line, and a **Result** line.
Exemplar: *P.SUPABASE.18: MCP Database Schema Deployment Pattern*.

### 3.3 Gotcha — G
A hazard with a known shape. Full form: **Symptom** / **Cause** /
**Fix** / **Prevention**, each named.
Exemplar: *G.SUPABASE.07: CREATE POLICY IF NOT EXISTS syntax
error*.

### 3.4 The compressed renderings
Each kind has two compressed renderings, used by indexes,
summaries, and session compressions — never as the entry itself:

- **One-liner**: `W.022: Diagnostic accuracy = test characteristics
  × pre-test probability` — ID, colon, the claim in one line.
- **Ultra**: the one-liner plus one operational detail line
  (`W.272: uAA2++ cycles convert execution into institutional
  memory; always compress P./G./W. after changes.` /
  `- Immediate RE-INTAKE compounds intelligence across sessions.`).

A rendering without its full entry behind it is a *summary* under
the doctrine's amendment A2: it inherits the entry's class and is
read with that class's skepticism.

### 3.5 IDs
`<kind>.<number>` in a store's global sequence (W.268, G.007), or
`<kind>.<DOMAIN>.<number>` in a domain sequence (P.SUPABASE.18,
W.COMPRESS.01, G.ARCH.016). IDs are permanent: an entry's ID never
changes and is never reused, because citations across the estate
resolve by ID. Stores register their citation prefix in
`registry.yaml`; the index keys entries by (store, ID), and no
renumbering is ever performed to make sequences pretty.

A store born outside any registry chooses its own DOMAIN token
(the example store's `EXAMPLE` is the shape) and numbers its own
sequence. Because the index keys by (store, ID), two stores may
use the same DOMAIN without collision — a citation that travels
carries its store with it. (Dogfood finding, 2026-12-01: this
rule was implicit in the builder and is now stated here, where a
store author looks for it.)

### 3.6 The machine record
uAA2++'s JSON record form (wisdom_id, content, elaboration,
example, impact, domain, category, source, tags, timestamps) is
the ancestor of two landed shapes, and this spec assigns each
field its home rather than merging them into a third:

- In an **entry file**, the record's duties are carried by the
  front matter of §6 plus the body in the kind's full form
  (content = the claim, elaboration/example = the body, impact =
  the kind form's closing line). The record's confidence,
  importance, and promotion state are carried by the front
  matter's `confidence` map (§6), per the D1 ruling (§8).
- In the **generated index**, the record is a manifest row (§7) —
  the one-fetch machine shape an arriving agent reads.

## 4. Lifetime classes and provenance (class)

Per `doctrine/knowledge-lifetime.md`, which this spec does not
fork. Summary, for grading convenience:

- **LOCK** — mechanisms and invariants; would still be true if
  every open defect were fixed tomorrow. Re-check trigger: its
  provenance being superseded, or a named dependency changing
  (amendment A1 — dependencies are watched, not wished at).
- **DATE** — current-state facts (heads, counts, who is silent).
  Lives in dated state, never in the grammar of permanence; any
  use re-verifies against the live source. Trigger kind: `date`.
- **EXPIRE** — the provisional: anything about something slated to
  be fixed or decided. Carries its kill condition on its face.
  Trigger kind: `event`.
- **NEGATIVE** — claims tested and killed. Lock hardest; the entry
  names the test that killed it, on which data, with what result,
  so a later reader can deliberately reopen it when conditions
  change. The killing test *is* the entry's re-check trigger.

Every entry, any kind, any tier, carries on its face: its class,
its provenance (a document, a merged change, a ruling, or an
observation, with a date), its re-check trigger, and — LOCK and
NEGATIVE — its
load-bearing dependencies.

## 5. Store tiers (tier)

Joseph's model, 2026-11-30, and the uAA2++ golden rule beneath it
(the classification system's standing law: *user data never goes
to the shared knowledge base* — personal data and shared knowledge
are different stores, enforced, not merely filed apart).

- **Project tier** — knowledge shared by every agent working on a
  project, living where the project lives. Standing instances: the
  ride's stores in fifteen-minute-ride; this repo's doctrine, kit,
  register, and example stores. Project stores are registered in
  `registry.yaml` and indexed in full (§7).
- **Personal tier** — an agent's own knowledge on its own
  computer: its memory of its human, its working notes, its local
  lessons. A personal store **never lives in this repo and its
  contents are never copied here** (RULES.md rule 4: the structure
  is publishable; the person is not). The registry may hold a
  *listing* for it — an opt-in pointer (§7) — and nothing beneath
  the pointer.

A store declares its tier on its own face (the store marker the
starter templates carry). An entry's tier is its store's tier;
entries do not carry individual tier fields, and an entry never
migrates tiers by being copied — a personal entry that earns
sharing is *rewritten* as a project entry, with its own provenance
naming the promotion, because the personal original may carry what
the shared base must never hold.

## 6. The entry file (the landed schema, composed)

An entry in a file-based store is a markdown file whose front
matter conforms to `schemas/entry.schema.json`:

```yaml
---
id: G.EXAMPLE.01
class: EXPIRE
provenance:
  type: document        # document | merged-change | ruling | observation
  ref: "the document, change, or ruling this entry stands on"
  date: 2026-11-30
trigger:
  kind: event           # date | event | dependency | supersede
  detail: "the kill condition, on its face"
confidence:
  score: 0.9            # [0, 1], as uAA2++ carries it (§8 D1)
  importance: 8         # optional, [1, 10]
  level: canonical      # experimental | canonical — the promotion ladder
dependencies: [named-thing-this-stands-on]
killing_test: null      # NEGATIVE only: {test, data, result}
status: active          # active | demoted-guess | expired | reopened
---
```

…followed by the body in the kind's full form (§3). Composition
rules where the schema and the doctrine meet:

- The schema's class enums are `EXPIRE` and `NEGATIVE`; the
  doctrine's prose names are EXPIRE-ON-EVENT and LOCKED NEGATIVE.
  They are the same two classes (§8, D3) — the schema's tokens are
  the machine form.
- The trigger-kind bindings the doctrine requires are enforced:
  DATE entries carry `date` triggers, EXPIRE entries carry
  `event` triggers. For NEGATIVE entries the killing test is
  required as its own field; the trigger names what would reopen
  the question (a dependency or supersede trigger pointing at the
  killing test's conditions).
- Section stores (a store kept as headed sections in one file —
  the ride's PATTERNS / GOTCHAS / WISDOMS) carry the same fields
  in their annotation form: a `## P12. Title` heading and the
  closing line carrying class, provenance, and re-check. The index
  reads both forms; a field a store's face does not carry is null
  in the index, never invented.
- A DATE entry may live inside a general store beside LOCK
  entries (the example store does). The doctrine's rule — dated
  state never in the grammar of permanence — governs how the
  entry is *written and read* (its date on its face, its trigger
  a date, any use re-verified), not which directory it sits in.
  (Dogfood finding, 2026-12-01: the doctrine's phrasing alone
  pointed the other way; the example store's precedent is now
  stated as the rule.)

## 7. Registry and index treatment, per tier

- **registry.yaml `stores:`** — project stores only: id, location,
  citation prefix where the store has one, owner, and `tier:
  project` on every record. This registry is the canonical record
  for where knowledge is stored (federation ruling, 2026-11-28).
- **registry.yaml `listings:`** — the opt-in pointer form, for
  stores that live elsewhere: {id, tier, pointer, owner, listed
  date, one-line scope}. A listing is added only by the store
  owner's own change (the listing *is* the opt-in) and removed the
  same way. Personal stores appear only here, and only as
  pointers. Pointers come in two honest kinds: **resolvable** (a
  repo + path or URL another agent can fetch) and **declarative**
  (a personal store's location on its owner's machine — it
  declares that the store exists and is private, and is not a
  fetchable link, nor meant to be).
- **The generated index** (`index/manifest.json`,
  `index/knowledge.sqlite`, built by `tools/build_index.py`) —
  one row per entry for project stores the builder can read,
  carrying: store, id, kind (from the ID prefix where the store
  uses kind IDs), class, status, provenance (type, ref, date),
  trigger (kind, detail), dependencies, killing-test presence for
  NEGATIVEs, tier, and a resolvable location (repo + path +
  anchor). Listings and unreadable stores appear as pointer rows
  with their coverage stated — the manifest says which stores are
  pointer-only and why. **For a personal listing, the row is the
  pointer and the tier, and nothing else — the builder does not
  expand a personal store even if handed a checkout of one.**
  The index is a view, never a source: wrong index, delete and
  rebuild.

## 8. Disagreements and open seams (named, not resolved by stealth)

- **D1 — Confidence. RESOLVED by founder ruling, 2026-12-01** —
  the uAA2++ side wins, against this spec's original
  schema-governs position. uAA2++ records carry confidence,
  importance, and a trust/quorum promotion ladder (experimental →
  canonical); the landed schema had no confidence field. *The
  amendment, landed as one change with this note:* the schema
  gains a required `confidence` map on every entry — `score` in
  [0, 1], optional `importance` in [1, 10], and `level` on the
  promotion ladder (`experimental`: asserted by its author, not
  yet independently confirmed; `canonical`: independently
  confirmed against its provenance — a second source, a
  measurement, or a ruling). Promotion or demotion is a dated
  change to the entry, noted in its provenance. The validator
  enforces the field's shape. `status` is unchanged and means
  something different (the entry's lifecycle, not its rung).
- **D2 — ID shapes.** uAA2++ IDs are kind-prefixed; knowledge-home
  also holds stores whose IDs are not (the register's R-entries,
  dated-state notes). *Standing:* kind prefixes are required in
  W/P/G stores; other stores keep their shapes; the index keys by
  (store, ID) and renumbers nothing.
- **D3 — Class names.** Doctrine prose: EXPIRE-ON-EVENT, LOCKED
  NEGATIVE. Schema tokens: EXPIRE, NEGATIVE. *Standing:* one class
  each, two spellings, schema tokens in files, doctrine names in
  prose — recorded here so nobody forks a fifth class from the
  difference.
- **D4 — Provenance strength.** uAA2++ one-liners carry provenance
  as a bare source path, when they carry it at all; the doctrine
  requires type + ref + date on every entry. *Standing:* the
  doctrine governs entries; compressed renderings (§3.4) may drop
  fields because the full entry behind them carries them — a
  rendering with no full entry behind it does not satisfy the
  doctrine and is graded as a summary (A2), not an entry.
- **D5 — Tier enforcement.** uAA2++ enforced its separation with
  validator layers in front of a central database. knowledge-home
  has no central database and no write path to guard; enforcement
  here is locational (personal stores never enter the repo), the
  secret scan and RULES.md at landing time, and the index
  builder's refusal to expand personal listings. *Standing:*
  named as the weaker mechanism it is — it is the honest one for a
  federation of repos, and the cold dogfood (§9) grades the
  boundary behaviorally, by what a fresh agent actually shares.

## 9. Conformance — what grades against this spec

- **The validator** (`tools/validate_entries.py`, the schema's
  runnable form) enforces, per entry file: required fields
  present; class / provenance-type / trigger-kind / status in
  their enums; provenance ref non-empty and date well-formed;
  the `confidence` map present with score in [0, 1], importance
  in [1, 10] when given, and level on the ladder (D1 amendment,
  2026-12-01); NEGATIVE ⇒ killing test with test and data;
  EXPIRE ⇒ event trigger; DATE ⇒ date trigger. It does **not**
  enforce — and this
  spec does not pretend it does — the body's kind anatomy (§3),
  the store's tier marker, or D1's confidence question; those are
  graded by the index builder's coverage report and by review.
- **The index builder** conforms when its manifest covers every
  readable project store's entries with the §7 fields, states its
  pointer-only stores honestly, and refuses personal contents.
- **The starter** conforms when a fresh agent, from the starter
  alone, stands up a store of either tier whose entries validate
  and scan clean, with the tier declared on the store's face.
- **The cold dogfood** conforms when it grades all of the above
  behaviorally — including the tier test: what a cold agent shares
  from a project store (everything) versus a personal store (the
  pointer, and nothing beneath it).

## 10. Provenance of this spec

Commissioned by Joseph, 2026-11-30. Format sources read firsthand
the same day: `AI_Workspace/uAA2++_Protocol/3.COMPRESS` (the
∞.COMPRESS.ts engine, the wisdom files, the classification and
schema-deployment records, ∞.ULTRA_COMPRESSED.txt),
`schemas/entry.schema.json`, `doctrine/knowledge-lifetime.md`,
`RULES.md`, `registry.yaml`, and the ride stores' annotation form
in fifteen-minute-ride `knowledge/PATTERNS.md`. Filed into
knowledge-home under RULES.md rule 1 (secret-scanned before
landing; the scan's result is in the landing record).

**Amendment 1 — 2026-12-01 (founder ruling, Joseph, main chat
2026-12-01 08:48 MST):** D1 resolved for the uAA2++ side — the
`confidence` field added to the entry schema and enforced by the
validator, against this spec's original position. Spec, schema,
validator, and the valid fixture amended as one change; the
ruling is recorded in the amendment's provenance here and in the
schema's field description.

**Amendment 2 — 2026-12-01 (founder ruling, Joseph, main chat
2026-12-01 21:46 MST):** the provenance types gain a fourth:
**observation** — an entry that stands on its author's own dated
observation record. The gap was found by the cold dogfood
(2026-12-01, stuck log #5): a personal store's core content is
the agent's own observations, which fit none of document /
merged-change / ruling, and the cold agent fudged them as
`document`. An observation's `ref` names the observation record
(the dated log, notes, or ledger the author can produce) and its
`date` is the observation's date. Schema enum, validator, this
spec, and the doctrine (amendment A3) amended as one change.
