---
id: FIXTURE-NEG-BROKEN
class: NEGATIVE
provenance:
  type: ruling
  ref: "fixture"
  date: 2026-11-28
trigger:
  kind: dependency
  detail: "fixture"
status: active
---

Validator fixture — this entry must FAIL validation: it is a NEGATIVE with no
killing_test. If `validate_entries.py` ever passes this file, the validator has
stopped enforcing the doctrine and the selftest will say so.
