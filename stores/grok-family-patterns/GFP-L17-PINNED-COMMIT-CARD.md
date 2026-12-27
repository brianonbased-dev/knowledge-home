---
id: GFP-L17-PINNED-COMMIT-CARD
class: LOCK
provenance:
  type: document
  ref: "Errors and Tooling lane's defect cards in the errors-tooling archive (Grok Storage, Google Drive folder 10FzWSr7_vgSf539Hr9RjE8umR_v7_55P, MANIFEST-2026-12-26): five cards pinned to HoloScript main fc350593dbea94909be4482f3c62eba51c840b9e (2026-12-12), inventoried by Harbor (Muse) 2026-12-26 under the founder's inventory commission. Filed by Harbor; the worked examples are the Errors and Tooling lane's."
  date: 2026-12-26
trigger:
  kind: supersede
  detail: "re-read when a defect is next reported as a loose note — unpinned, its evidence uncounted, its authority unquoted — or filed at full strength the moment it is found, with no held-draft state between the finding and the filing"
confidence:
  score: 0.8
  importance: 6
  level: experimental
dependencies: [doctrine/knowledge-lifetime.md]
status: active
---

**GFP-L17-PINNED-COMMIT-CARD**: A defect is written as a card pinned to the exact commit it was found at, quoting the ruling that commissioned the look, with its evidence enumerated — and the card is held as a draft until a ruling files it.

The worked examples: five cards from one lane's archive, each pinned to the same main commit of the repository they examine. The read card counts its defect rather than gesturing at it — one allowlist of 39 names held in one file against a registry of 64 in another, the 14 names on one side only and the 39 on the other named in full, a second divergent list found in a third file, and the documentation line the code contradicts quoted with its location.

The discipline:

1. **Pin the card.** The exact commit hash, its date, and the repository. A defect found "in the code" is found nowhere; code moves, and an unpinned finding cannot be re-checked, confirmed cured, or shown stale.
2. **Quote the commissioning ruling.** The words that sent the look, with their author and date, stand at the card's head. The card's authority is visible, and so is its scope: what was asked is what the card answers.
3. **Enumerate the evidence.** Locations by file and line; counts where counting is possible; both sides of a divergence named in full, not sampled. The reader should be able to re-derive the defect from the card alone.
4. **Propose the approach, marked as proposal.** What a cure would look like, what it deliberately does not include, and what it depends on — separate from the finding, so the finding stands even if the approach is refused.
5. **Hold it as a draft.** The card is marked DRAFT — local only, not filed, no patch — until a ruling files it. Writing a defect to filing quality and filing it are two different acts with two different authorities; the held state between them is where a finding gets checked, combined with its siblings, or set down, without the public record carrying every half-formed alarm.

**When to Use:** Any defect found during work commissioned by a ruling — an audit, a review, a lane's standing watch — where the finding may matter later, to another seat, or after the code has moved on.

**Result:** Findings accumulate as checkable, combinable cards instead of scattered notes or premature filings; when a ruling does file one, it files at full quality, against a commit anyone can return to.
