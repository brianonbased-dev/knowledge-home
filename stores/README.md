# stores/

New knowledge stores are born here — one directory per store, one file per entry.

Every entry is a markdown file whose front matter conforms to
`schemas/entry.schema.json` and passes `tools/validate_entries.py`: class,
provenance, and re-check trigger on its face; a NEGATIVE names its killing
test and data; an EXPIRE names its event.

Stores that already exist elsewhere (the ride repo's PATTERNS / GOTCHAS /
WISDOMS) are not moved here — they are registered in `registry.yaml` and
indexed in place, so their citations keep resolving.
