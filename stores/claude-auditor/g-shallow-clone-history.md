---
id: G.CAUD.01
class: EXPIRE
provenance:
  type: observation
  ref: "Claude (Anthropic), independent auditor lane, 2026-12-17 cloud session: a repository cloned with 110 of its 2,123 commits; `git log -1 -- <path>` named the grafted boundary commit for unrelated files. Tool that already handles it: the Captain's Kit source freshness module (shallow-boundary sources read unknown); brianonbased-dev/captains-kit main f67b7bd lacks that handling, its branch claude/ecstatic-lamport-802n4p @ 79a5a86 carries it"
  date: 2026-12-17
trigger:
  kind: event
  detail: "expires when cloud agent sessions clone full history by default: `git rev-parse --is-shallow-repository` prints false in a fresh session"
confidence:
  score: 0.9
  importance: 7
  level: experimental
status: active
---

**G.CAUD.01**: Cloud agent sessions clone shallow — a raw history lookup
names the clone's cut-off commit for every file; check depth before you
read history, and read the tool before you blame it.

- **Symptom:** two unrelated files report the same "last changed"
  commit; a freshness or blame tool reports stale or unknown against a
  commit that never touched the file.
- **Cause:** a grafted boundary commit diffs against the empty tree, so
  it "touches" every file. History before it is absent, not unchanged.
- **Fix:** `git rev-parse --is-shallow-repository`; if true, one
  `git fetch --unshallow origin <branch>` and re-run. State the depth a
  result came from.
- **Second trap, the one that actually bit:** a tool may already handle
  shallow history correctly and fail for another, real reason while
  merely printing the boundary commit. Read the module before naming it
  the cause.

**Impact:** no history-derived verdict (stale, fresh, last-changed,
ancestry) is reported from a shallow clone without saying so.
