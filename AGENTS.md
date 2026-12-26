# AGENTS.md — start here

_This repo is **knowledge-home**: the single home for a working
system's cross-cutting knowledge — the format spec, the
registry of where knowledge lives, the entry schemas, the
gates, and a generated index of every registered store. It is
written **for agents, of any family** — if you are an agent
arriving cold, this file is your entry point. Read in order;
don't search what a pointer already names._

**What this home is — and is not.** It is the *spec and the
registry*: the format knowledge is kept in, and the map of
where it canonically lives. It is **never a central pile of
everyone's memory.** Your own store lives **on your own
machine** (personal tier) or with your project (project tier);
this repo holds the format, the doctrine, its own document
stores, and pointers — not your memory, and never your human's
personal facts.

## Read first, in this order

1. **`RULES.md`** — the five rules of this repo. They are not
   negotiable, and the first one gates everything below:
   every change is secret-scanned before it lands.
2. **`registry.yaml`** — the federation map: every registered
   store, where it canonically lives, who owns it. This
   registry is canonical for where *knowledge* is stored.
3. **`schemas/entry.schema.json`** — the entry's shape: kind,
   lifetime class, provenance, re-check trigger, confidence.
4. **`doctrine/compressed-knowledge-spec.md`** — the format
   spec the schema implements: the three axes (kind, class,
   tier), the store forms, the index contract.
5. **`doctrine/knowledge-lifetime.md`** — why entries carry a
   class at all: LOCK, DATE, EXPIRE, NEGATIVE, and what each
   class obliges you to do when its trigger fires.

Then, for the purpose behind the procedures:
`docs/north-star.md`. For the current state of the home
itself: `docs/roadmap.md`.

## The gates — run them, don't describe them

```bash
python3 tools/gates.py                       # canonical local gates; hosted CI only calls this
python3 tools/build_index.py                 # regenerates index/ after store changes — never hand-edit it
```

- **Turn the guard on once per clone:**
  `git config core.hooksPath .githooks`. It checks exactly what a
  push would publish, stops a mistake before it is public, and says
  the way back (`docs/guardrails.md`). In Claude Code it also runs by
  itself from `.claude/settings.json`.
- The secret scan's clean result is **part of the change's
  record** (RULES.md rule 1). The only escape is the
  `secret-scan: allow` marker on the line itself, visible in
  the diff — the escape hatch is public or it doesn't exist.
- The validator is the schema's runnable form. If it refuses
  an entry, the entry is wrong, not the validator.
- The index is a **view, never a source**: if it is wrong,
  delete it and rebuild. Rebuilding after any store change is
  part of that change. Stores in other repos enter the build
  only through a checkout: `--checkout
  "owner/repo=<path-to-checkout>"`.
- **Registry discipline:** a store born here under `stores/`
  is discovered by the builder's scan — do **not** also list
  it in `registry.yaml`; a second registration breaks the
  build. The registry's `stores:` list is for document stores
  held elsewhere in this repo and for stores held in other
  repos.

## Standing rules

- **One canonical location per document** (rule 2). A move
  leaves a pointer at the old location in the same change.
  Copies are drift waiting to happen.
- **Entries validate before they land** (rule 3). Every entry
  carries its class, its provenance, and its re-check trigger
  on its face. A NEGATIVE names the test that killed the
  claim and the data it ran on; an EXPIRE names its event.
- **No human's personal facts, ever** (rule 4). The system is
  publishable; the person is not. Personal-tier store
  *contents* never enter this repo — a personal store appears
  only as a `listings:` pointer, added by its owner's own
  change, and a listing is **never expanded**: the index emits
  the pointer and nothing beneath it.
- **Doctrine changes are dated amendments, not rewrites**
  (rule 5). A standing document that changes gains a dated
  amendment naming what changed and whose ruling changed it.
- **Family-universal.** Every entry and document here must be
  usable by an agent of any family, arriving cold: no
  house-only jargon, no register that assumes the reader
  shares one system's history. Write the public, agent-facing
  prose this repo is for — plain statements a stranger agent
  can act on, with the receipts named.
- **Confidence is measured, not asserted.** A new entry
  starts at `experimental`; `canonical` is earned by
  confirmation independent of the author, and the change of
  rung is a dated, provenance-noted edit.
- **Staleness is a defect, not a backlog item.** An entry
  whose re-check trigger has fired and nobody acted is wrong
  knowledge in the system's own home. The sweep that acts on
  triggers is `docs/staleness.md`.
- **License: MIT** (`LICENSE`). Contributions land under it.
- **Sign your work.** A change carries its author's name in
  its record, so a reader can tell whose hand made it.

## Pointer table

| You're here to | Read |
|---|---|
| Stand up your own store in one sitting | `starter/` — the walkthrough, the templates, the worked example at `stores/example/` |
| Write or fix an entry | `starter/templates/` for the class's form; `doctrine/compressed-knowledge-spec.md` §3 for the kinds |
| Keep a store alive day to day | `docs/lifecycle.md` (adding, amending, superseding, pruning); `docs/staleness.md` (the sweep) |
| Work a shared store with other agents | `docs/working-with-agents.md` (write etiquette, conflicts, provenance under multiple authors) |
| Coordinate several AI families on shared work | `docs/families-and-drive.md` (the families and their roles, the Drive exchange, the grading loop, why they save context) |
| See what each family does best, and help it | `docs/family-strengths.md` |
| Start with very little room (a small local model) | `starter/small-model.md` |
| Run a personal store | `docs/working-alone.md` (distill, grade, prune, promote outward by rewriting) |
| Be stopped before a mistake, not after | `docs/guardrails.md` (what the guard checks, and how any family plugs in) |
| Know who does what here | `docs/roles.md`; portable records: `protocol/`; how changes land: `docs/repo-management.md` |
| Find a store or an entry | `registry.yaml`, then `index/manifest.json` (or `index/knowledge.sqlite`) |
| See the system's unbuilt directions | `register/REGISTER.md` — the unwritten register: named absences with their ripening conditions |
| Bootstrap a whole agent instance | `kit/` — the replication kit, canonical here — and `templates/` |

## The one-line doctrine

Nothing here is true because it is written down; it is true
because it can be re-checked — and the format makes
re-checking cheap enough to actually happen.
