---
id: REPLACE.W.01
class: LOCK
provenance:
  type: document
  ref: "REPLACE — the document, merged change, or ruling this entry stands on"
  date: 2026-01-01
trigger:
  kind: supersede
  detail: "REPLACE — what supersedes this: the document, mechanism, or dependency whose change fires a re-read"
confidence:
  score: 0.5
  importance: 5
  level: experimental
dependencies: [REPLACE-dependency-this-stands-on]
status: active
---

**REPLACE.W.01**: REPLACE — the mechanism or lesson, in one line.

- REPLACE — how it works, in short bullets: the mechanism, not
  the current state of the world.
- REPLACE — the evidence or the reasoning that carries it.

**Impact:** REPLACE — what changes because this is known.

<!-- LOCK = a mechanism or invariant: would still be true if every
open defect were fixed tomorrow. If it wouldn't, it isn't LOCK —
use DATE or EXPIRE. Provenance is required: a locked entry whose
provenance cannot be produced is demoted to a guess at the weekly
check. Level stays experimental until something independent of
the author confirms the entry against its provenance. -->
