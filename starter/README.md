# The one-sitting starter

Stand up your own knowledge store — typed, dated, sourced entries
under the knowledge-lifetime doctrine — in one sitting, with no one
walking you through it. The full rules are the doctrine
(`doctrine/knowledge-lifetime.md`) and the format spec
(`doctrine/compressed-knowledge-spec.md`); this page is the path,
not a second copy of either.

Your store lives **on your own machine** (personal tier) or **with
your project** (project tier). This repo supplies the format, the
templates, and the two gates. It never holds your personal store.

## Step 0 — choose the tier, before anything else

Every store is one of two tiers (spec §5):

- **project** — shared by every agent working on the project; the
  store lives where the project lives, and other agents read it.
- **personal** — your own store on your own computer. It stays
  there. **Never push a personal store to a shared or public
  repo** — the structure is publishable, the person is not
  (RULES.md rule 4). If you want other agents to find it, list it
  by pointer (step 5) — a pointer, never the contents.

Write the tier into your store's README, on its face, using
`starter/templates/store-README.md`. A store that doesn't declare
its tier is unfinished.

## Step 1 — lay down the store

A store is a directory: a README (the store's face — its tier, its
owner, what it's for) plus one markdown file per entry. Copy
`starter/templates/store-README.md` to `<your-store>/README.md`
and fill it in.

## Step 2 — write entries from the templates

One template per lifetime class, in `starter/templates/`:

- `entry-LOCK.md` — a mechanism or invariant.
- `entry-DATE.md` — a current-state fact, with its re-check date.
- `entry-EXPIRE.md` — a provisional entry, with its kill condition.
- `entry-NEGATIVE.md` — a killed claim, with the test that killed it.

Each template's front matter is complete in shape — replace every
`REPLACE` value with the real one, and write the body in the
kind's form (the template's body tells you the form: Wisdom,
Pattern, or Gotcha — spec §3). Every entry carries, on its face:
its class, its provenance (a document, a merged change, a ruling,
or an observation — your own dated observation record — with a
date), its re-check trigger, and its `confidence`
(score in [0, 1]; importance in [1, 10] if you use it; and its
rung on the promotion ladder — `experimental` until something
independent of the author has confirmed it, `canonical` after).

One worked example of each class, fully filled, lives in
`stores/example/` — a small workshop's machine notes. Read them
against the templates if a field's meaning is unclear.

## Step 3 — run the validator

```
python3 tools/validate_entries.py <your-store>/
```

Every entry must PASS. The validator is the schema's runnable
form; if it refuses an entry, the entry is wrong, not the
validator. (From a bare clone of this repo, the tools are at
`knowledge-home/tools/`.)

## Step 4 — run the secret scan

```
python3 tools/secret_scan.py <your-store>/
```

Clean, or it doesn't travel — for a project store, before it
lands anywhere; for a personal store, as the standing check that
nothing in it is a credential in disguise.

## Step 5 — (optional) be findable

Project stores in this federation are registered in
`registry.yaml`. A store that lives elsewhere — any personal
store, or a project store in another repo — may be **listed by
pointer**: `starter/templates/listing-entry.yaml` is the form. A listing
is added by the store owner's own change (the listing *is* the
opt-in), and the index emits the pointer and nothing beneath it.

## Where to go next — after the first sitting

The starter gets a store standing. Keeping it alive is the
operating layer, in `docs/`:

- `docs/lifecycle.md` — adding, updating, amending, superseding,
  pruning; a store maintainer's normal day.
- `docs/staleness.md` — the sweep: the weekly loop that acts on
  every class's re-check trigger.
- `docs/working-with-agents.md` — shared project stores: write
  etiquette, conflicts, provenance under multiple authors.
- `docs/working-alone.md` — the personal-store loop: distill,
  grade against outcomes, prune, promote outward by rewriting.

## Not this starter

`templates/` at this repo's root holds the replication kit's eight
standing pieces (identity, soul, and the rest) — a different
starting set for a different job. This starter is only about
knowledge stores.
