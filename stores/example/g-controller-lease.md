---
id: G.EXAMPLE.01
class: EXPIRE
provenance:
  type: document
  ref: "shop incident notes, 2026-11-10 to 2026-11-19: three lease drops, all on firmware 4.2"
  date: 2026-11-28
trigger:
  kind: event
  detail: "the firmware 4.3 release ships — on its install this entry is re-read and promoted, rewritten, or deleted in the same motion"
confidence:
  score: 0.7
  importance: 5
  level: experimental
dependencies: [model-7-controller-firmware]
status: active
---

**G.EXAMPLE.01**: The Model 7 controller drops its network lease
about a day after boot, on firmware 4.2 only.

- **Symptom:** The controller vanishes from the shop network
  roughly 24 hours after a restart; the machine itself keeps
  working.
- **Cause:** Firmware 4.2 fails to renew its DHCP lease; the
  lease expires and the controller does not ask again.
- **Fix:** Restart the controller, or give it a fixed address —
  the shop uses fixed addresses on all Model 7s meanwhile.
- **Prevention:** Fixed addresses at intake (P.EXAMPLE.01 step 2
  records the address with the plate data).
