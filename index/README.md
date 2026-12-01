# index/ — GENERATED. Never hand-edit.

Built by `tools/build_index.py` from this repo's stores plus every
store in `registry.yaml`:

- `manifest.json` — every registered entry's metadata in one fetch:
  id, kind, class (with any qualifier the face carries), status,
  provenance, trigger, dependencies, confidence where the face
  carries it, tier, and a resolvable location.
- `knowledge.sqlite` — the same, as queryable tables (`stores`,
  `entries`, `dependencies`, `citations`, `meta`), so the weekly
  rot sweep runs queries instead of parsing prose.

Coverage, stated on the manifest's face per store: a store is
`full` when the builder read its entries, `pointer-only` when it
holds only the location — document stores (doctrine, kit, the
register, dated state) by design, and registered stores in other
repos when no checkout was supplied for the build. Fields a
store's face does not carry are null in the index, never invented.
Registry listings are pointer rows only; a personal store is never
expanded.

If the index is ever wrong, delete it and rebuild — it is a view,
never a source.
