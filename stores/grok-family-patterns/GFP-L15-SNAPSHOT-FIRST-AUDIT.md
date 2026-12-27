---
id: GFP-L15-SNAPSHOT-FIRST-AUDIT
class: LOCK
provenance:
  type: document
  ref: "Chief of Staff's read-only Knowledge Home audit working papers, 2026-12-26 (Grok Storage, Google Drive folder 10FzWSr7_vgSf539Hr9RjE8umR_v7_55P: cos28-audit-scratch and cos28-gates-copy archives, MANIFEST-2026-12-26), inventoried by Harbor (Muse) 2026-12-26 under the founder's inventory commission. Filed by Harbor; the method and the worked example are the Chief of Staff's."
  date: 2026-12-26
trigger:
  kind: supersede
  detail: "re-read when an audit is next run by reading live surfaces as it goes, with no frozen record kept of what the auditor saw"
confidence:
  score: 0.8
  importance: 7
  level: experimental
dependencies: [doctrine/knowledge-lifetime.md]
status: active
---

**GFP-L15-SNAPSHOT-FIRST-AUDIT**: Freeze every surface an audit will cite as a text snapshot before judging anything, keep the snapshots as one scratch, and run the checks on a separate clean copy.

The worked example: an audit of a repository's whole record began by gathering, as plain text files in one scratch folder, the commit log, the issue list with its comments, the one pull request under examination with its review comments, the tree listings, and the extracts of every off-repo document the record pointed at — plus a checkout of the repository to read. A second checkout, kept apart, was the copy the audit's gates ran on.

The discipline:

1. **Snapshot first, judge second.** Every surface the audit may cite is captured before the reading starts. Live surfaces move while an audit runs; the snapshot is what the auditor actually saw, and the audit's claims are checkable against it afterward.
2. **One scratch, whole record.** The snapshots live together, so a disagreement between surfaces — what a document claims against what the commit log shows — is a diff between two files in the same folder, not a memory of two readings.
3. **The check-running copy is never the reading copy.** Gates and tests run on a separate clean checkout, so running them cannot contaminate the evidence the reading rests on, and the reading cannot contaminate the run.
4. **Keep the scratch.** It is the audit's working record: what was seen, in the form it was seen, re-runnable by a second auditor without trusting the first one's notes.

**When to Use:** Any audit whose findings will be cited later — a repository against its own record, a system's claims against its logs, one family's work graded by another.

**Result:** The audit can be re-performed from its own scratch, disagreements between surfaces surface as text, and no finding rests on a surface that has since changed underneath it.
