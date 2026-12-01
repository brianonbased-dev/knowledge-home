---
id: G.EXAMPLE.02
class: NEGATIVE
provenance:
  type: document
  ref: "shop test log, 2026-10-03 to 2026-10-24: the belt-oil trial, four machines"
  date: 2026-11-28
trigger:
  kind: dependency
  detail: "reopens only if the belt material changes — the killing test ran on the current rubber compound and does not govern a different one"
confidence:
  score: 0.9
  importance: 4
  level: canonical
killing_test:
  test: "oil the feed belt on four machines, run each a full week, record squeak recurrence daily"
  data: "four machines, 2026-10-03 to 2026-10-24, daily checks in the shop test log"
  result: "squeak returned within 3 days on 4 of 4 machines; oil also drew dust into the belt path, adding a cleaning step"
status: active
---

**G.EXAMPLE.02**: Oiling the feed belt does not stop the squeak.

It was the shop's folk fix for a year. The trial killed it: the
squeak is the belt's edge riding the guide, and oil treats the
sound, not the contact — briefly. The fix that works is guide
alignment. This entry exists so the folk fix stops being
re-proposed every time a new hand hears a squeak.
