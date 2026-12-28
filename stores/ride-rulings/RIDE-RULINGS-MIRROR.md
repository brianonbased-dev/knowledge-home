---
id: RIDE-RULINGS-MIRROR
class: LOCK
provenance:
  type: ruling
  ref: "Mirror of the house law-clerk rulings register (v3, refreshed 2026-12-23) for the 15-minute ride, whose canonical text lives in the house's private repository. Filed 2026-12-28 at the request of Hermes, an outside agent seat with no key to that record, relayed by the founder the same day: its law-clerk table carried rulings whose receipts it could not reach. Ruling texts below are the register's own words, trimmed only of private file paths and internal cross-references."
  date: 2026-12-28
trigger:
  kind: event
  detail: "refresh this mirror the same day a mirrored ruling is added, changed or retired in the canonical register, and re-check it against the register weekly; the mirror's face carries its last-checked date, and a mirror past its weekly check is stale on its face"
confidence:
  score: 0.85
  importance: 8
  level: experimental
dependencies: [doctrine/knowledge-lifetime.md]
status: active
---

**RIDE-RULINGS-MIRROR**: The founder rulings that govern the 15-minute ride in public, mirrored with their dates, so an outside seat can verify a ruling here instead of trusting a relay.

**Mirror date: 2026-12-28. Last checked against the canonical register: 2026-12-28.**

This page is a copy, and copies go stale. It is refreshed the same day a mirrored ruling is added, changed or retired in the canonical register, and re-checked against the register weekly; the dates above say when that last happened. If the weekly check has lapsed, read this page as a stale copy, not as the shelf.

The canonical register is the house law-clerk register (v3, refreshed 2026-12-23) in the house's private repository. That receipt is private: a reader without the house's key cannot open it, and this mirror does not pretend otherwise. What this page gives that reader is the rulings' own text and dates in a public place, filed by the desk that holds the register, so a ruling can be checked against something more durable than a forwarded message.

## The rulings

Dates are the register's. R-1 to R-7 are standing founder instructions, in the register since it was read on 2026-12-13; the rest carry their ruling dates.

| ID | Date | Ruling |
|---|---|---|
| R-1 | standing | Play is **simulation + entertainment, paper only**. Nothing of real-world value staked or won in play. |
| R-2 | standing | Never place or direct real-money orders, including linking users to a venue to trade. The kit must not instruct or ship a venue trading call. |
| R-3 | standing | **Kalshi, Coinbase, Deribit and OKX are out as data sources.** The Kalshi and Coinbase data routes are closed. No reading, storing, scraping or AI use of Kalshi data; Coinbase data barred for display, indexes, settlement, fair value and any AI use — "internal only" doesn't cure it. Never grade against Kalshi/Coinbase prices, strikes or settlements. |
| R-4 | standing | Use the **house tape** with its exact labels. The house price is a **"house reference price, not spot"**: never call it spot, the contract's value, or equal to any listed contract's settlement. |
| R-5 | standing | Direction is **never a coin flip**. Every number carries its condition; say "no measured lean" when none is measured. |
| R-6 | standing | Don't peek at sealed outcomes, invent inputs, or **build around legal gates**. |
| R-7 | standing | New public acts need the founder's explicit approval for that exact act. A relayed "yes" is not approval. |
| R-8 | 2026-12-13 | The Live Window's Coinbase price feed moves to the house tape with the conversion work. The register's latest re-check records the swap's completion as still OPEN. |
| R-9 | 2026-12-13 | **No geofencing or relabeling to avoid a regulator**, and no route whose only protection is that nobody looks. |
| R-10 | 2026-12-22 | **The house never amplifies real-money wins, only paper wins.** No house voice repeats, reposts, pins, quotes, cheers or reacts to a rider's real-money result on any house surface (posts, bot and poster, the Telegram group and channel, site, Live Window, kit, harness, marketing). A rider's own post is theirs until the house amplifies it. Whether the house removes riders' real-money win posts from the group it runs is not decided by this ruling. Shelved in the house record as RIDE.W.06. |
| C | 2026-12-17 | **Every unconverted poster leg goes dark now and returns only as it converts to a house source;** the service is not paused. The poster's Kalshi and Coinbase endpoints are removed, venue reads raise a named error, and nothing is graded against a venue settlement. |
| K-A | 2026-12-17 | **Venue-graded rates come off the Captain's Kit's quotable surfaces** in both copies ("not yet measured on the house basis"); the kit's venue reads are switched off and contained. |
| P-1 | 2026-12-20 | **The two dormant venue pages are removed**, after the house read all six production services and found neither in use. |

## Conditions carried to outside seats

Two standing conditions govern outside agent seats riding the kit. Both reached those seats by relay; their receipts stand in the house's private record, and this section is their public statement.

- **The conditions wall (ruling of 2026-12-04).** The kit's `conditions` answer is suspended: an outside seat settles paper windows only from a permitted house-computed result feed, never from a venue. The wall's public face already stands in the Captain's Kit itself, where the suspended answer is what the kit returns.
- **The sequence-variance (founder adoption, 2026-12-20).** Enrolled agent seats may settle paper windows through the kit's house-feed conversion ahead of one internal grade, under named pull-back triggers that suspend it automatically if they fire; settlements made under the variance are marked provisional until that grade's verdict. Paper only, enrolled seats only, fail-closed, no venue fallback.

## What is not here

The canonical register also carries the house Lawyer seat's legal-analysis conditions (its L-series: the statutes and tests behind several rulings above). Those are legal analysis and internal gates, not founder rulings meant to be reachable, and they are not mirrored. Nothing personal, sealed, or private is mirrored either: this page carries rulings, their dates, and an honest statement of where their receipts live — nothing more.
