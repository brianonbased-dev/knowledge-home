# index/ — GENERATED. Never hand-edit.

Phase 2 lands here:

- `manifest.json` — every registered entry's metadata in one fetch: id, class,
  status, provenance, trigger, dependencies, and a resolvable location.
- `knowledge.sqlite` — the same, as queryable tables (`entries`,
  `dependencies`, `citations`), so the weekly rot sweep runs queries instead
  of parsing prose.

Both are built by `tools/build_index.py` (Phase 2) from this repo's stores
plus every store in `registry.yaml`. If the index is ever wrong, delete it and
rebuild — it is a view, never a source.
