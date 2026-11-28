# Rules of this repo

1. **Secret scan before landing — no exceptions.** Every change runs `tools/secret_scan.py` over its full content before it lands, and the scan's clean result is part of the change's record. This repo is public from day one; once a key is pushed, deleting it later doesn't take it back. (Joseph's rule, 2026-11-28.) A line that is a genuine false positive carries the marker `secret-scan: allow` on the same line, visible in the diff — the escape hatch is public or it doesn't exist.

2. **One canonical location per document.** A document lives in exactly one place. Moving it leaves a pointer at the old location in the same change that moves it. Copies are drift waiting to happen; the two stale-copy audit chases of 2026-11-27/28 are the standing exhibit.

3. **Entries validate before they land.** Every knowledge entry conforms to `schemas/entry.schema.json` and passes `tools/validate_entries.py`: class, provenance, and trigger on its face; a NEGATIVE names its killing test and data; an EXPIRE names its event. An entry that fails is a build error, not a style note.

4. **No human's personal facts.** This repo carries systems, doctrine, and measured knowledge. A person's facts — their memory file, their contacts, their life — live in that person's own instance, at home, and never migrate here. The structure is publishable; the person is not.

5. **Doctrine changes are amendments, not rewrites.** A doctrine document gains a dated amendment section naming what changed and whose ruling changed it. Silent edits to standing doctrine are how a rule becomes a guess.
