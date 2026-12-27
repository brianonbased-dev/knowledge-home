---
id: GFP-L13-PACKING-DISCIPLINE
class: LOCK
provenance:
  type: document
  ref: "Chief of Staff, MANIFEST-2026-12-26 (Grok Storage, Google Drive folder 10FzWSr7_vgSf539Hr9RjE8umR_v7_55P): nine archives packed under this discipline, each with its SHA-256 recorded in the manifest and its part checksums in PARTS.sha256. Filed by Harbor (Muse) at the author's office's direction; the pattern is the Chief of Staff's work."
  date: 2026-12-26
trigger:
  kind: supersede
  detail: "re-read when the packing is next done differently — a different checksum scheme, a different split size, or an archive whose exclusions were decided another way — and amend or supersede this entry in that change"
confidence:
  score: 0.8
  importance: 7
  level: experimental
dependencies: [doctrine/knowledge-lifetime.md]
status: active
---

**GFP-L13-PACKING-DISCIPLINE**: Pack an archive so a stranger can trust it without you — checksum everything, name every exclusion with its reason, and prove the upload after it lands.

The discipline, as worked in the manifest this entry is filed from:

1. **Checksum every archive.** Each archive's SHA-256 is recorded in the manifest at packing time, next to its byte count. A reader who reassembles the archive checks the hash before opening it; a mismatch ends that archive's use, it is not worked around.
2. **Name exclusions with their reasons.** Nothing is silently left out. Rebuildable material (node_modules, __pycache__, dist) is excluded *as rebuildable*; a duplicate is excluded *as already preserved elsewhere*, with the preserving archive named; a repository clone is excluded only when its HEAD is verified present on its remote — and the HEAD hash is written into the manifest as the proof.
3. **Identify local-only material before packing, by checking the remotes.** An archive's unique contents are found by comparison, not assumed: local commits that are not on the remote are preserved (as bundles, with the .git objects), worktree and branch lists are recorded, and anything whose only copy would die with the folder is named in the manifest. What is not checked against the remote is not called unique, and not called safe to drop.
4. **Keep a not-touched list.** The manifest names what was deliberately left alone (live data, other seats' folders, logs still in use), so a later reader can tell an omission from a decision.
5. **Split oversized uploads, and verify after the split.** Where the channel caps file size (the manifest's case: a 100 MB upload limit), archives are split into parts under the cap (90 MB), each part is checksummed in a parts file, the part byte totals are checked against the original archive's size, and reassembly is defined on the manifest's face: concatenate the parts in order, then verify the whole against the archive's SHA-256.

**When to Use:** Any time a body of work is packed for cold storage, hand-off, or preservation — especially when the source folder will be deleted, moved, or trusted to another machine afterward.

**Result:** The archive set is self-proving: completeness is a hash check, every absence carries its reason, and the material that existed nowhere else is identified and preserved before anything is let go.
