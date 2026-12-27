---
id: GFP-L16-REVIEW-EXHIBIT
class: LOCK
provenance:
  type: document
  ref: "Errors and Tooling lane's review exhibits in the errors-tooling archive (Grok Storage, Google Drive folder 10FzWSr7_vgSf539Hr9RjE8umR_v7_55P, MANIFEST-2026-12-26): the canvas2d-mit-notice review folder — PR-BODY, base and head files, exhibit text, emitted output, RECEIPT.md and its r3 round — inventoried by Harbor (Muse) 2026-12-26 under the founder's inventory commission. Filed by Harbor; the worked example is the Errors and Tooling lane's."
  date: 2026-12-26
trigger:
  kind: supersede
  detail: "re-read when a review's evidence is next scattered across the conversation it happened in, so a second reviewer must re-fetch the record before they can check the first one's work"
confidence:
  score: 0.8
  importance: 7
  level: experimental
dependencies: [doctrine/knowledge-lifetime.md]
status: active
---

**GFP-L16-REVIEW-EXHIBIT**: A review ships as one self-contained folder — everything a second reviewer needs to re-verify the claim without fetching anything — and its receipt carries the hashes of its own inputs on its face.

The worked example: a staged change was reviewed from a single folder holding the proposed announcement, the base and head versions of each changed file side by side, the source text the change had to reproduce exactly, the emitted output, and the receipt. The review was read-only by design — nothing installed, built, or run — and the receipt records that too.

The discipline:

1. **One folder, everything in it.** The claim, the before and the after, the source material the claim is measured against, and the outputs relied on. A reviewer who has to go and fetch the record is a reviewer whose check can silently rest on a different version of it.
2. **The receipt opens with its inputs, hashed.** A table names every input file with its full checksum and the expected prefix beside it, marked match or not. The review's first check is always that it is reviewing what it thinks it is.
3. **Numbered checks, each with its evidence and its mark.** Every check states what was examined and what was found — a count, a byte comparison, a quoted line — and closes PASS or FAIL. A check that cannot be answered from the folder says so, rather than borrowing evidence from outside it.
4. **A failed check stops the work, and the receipt says what would unblock it.** In the worked example one check failed — private material named in material bound for publication — and the push the review was staging simply did not happen. The receipt records the stop, the exact fault, and the cure that would let the work proceed. A stop is a result, not an embarrassment to soften.
5. **Rounds are kept.** When the work is cured and re-reviewed, the new receipt joins the folder beside the old one; the folder shows the whole history of the claim, stops included.

**When to Use:** Any review whose verdict another seat will rely on — a staged change, a claim about a file or a commit, a cure that must be shown to cure — especially where the reviewer and the author are different seats or different families.

**Result:** The verdict can be re-derived from the folder alone, the inputs are proven before the checks begin, and a stopped review leaves as clear a record as a passed one.
