---
id: W.EXAMPLE.02
class: DATE
provenance:
  type: document
  ref: "supplier quote sheet dated 2026-11-15, read off the sheet in the shop office"
  date: 2026-11-15
trigger:
  kind: date
  detail: "2026-12-15 — re-verify against the supplier's current quote sheet before any order is priced from this entry"
confidence:
  score: 0.6
  importance: 3
  level: experimental
status: active
---

**W.EXAMPLE.02**: On 2026-11-15, alloy bar stock was quoted at
$4.10 per foot from the shop's usual supplier, orders of 100 feet
or more.

That was the price on that day, from that sheet. It is recorded
because quotes get priced from memory otherwise — and memory
keeps the number after the sheet changes. Re-verify before use;
the trigger date above is when this entry stops being citable
without a fresh read.
