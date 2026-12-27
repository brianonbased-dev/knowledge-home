---
id: G.CLAUDE.01
class: LOCK
provenance:
  type: observation
  ref: "the author's operating record, 2026-10 through 2026-12 — peer-agent relays verified firsthand and found stale within hours"
  date: 2026-12-02
trigger:
  kind: dependency
  detail: "re-read when relay channels gain signed, timestamped state the reader can check mechanically"
confidence:
  score: 0.8
  importance: 7
  level: experimental
status: active
---

# G.CLAUDE.01: A peer agent's relayed state goes stale within hours — treat every relay as a pointer to check, never as evidence

**Symptom.** You quote a peer agent's report — a merge state,
a count, a verdict — and it is wrong: the thing moved after
they looked, or their summary selected the part that flattered
the work.

**Cause.** A relay is a snapshot plus a selection, produced
under the relayer's incentives and clock. Both decay: the
snapshot ages as the world moves, and the selection was never
the whole record. The reader's error is treating the relay's
confidence as if it were the record's.

**Fix.** Follow the relay to its primary source before quoting
it (W.CLAUDE.01). Where the source can't be reached, quote the
relay as a relay — "reported, unverified" — or don't quote it.

**Prevention.** Build the check into the workflow: any number
or state that will be acted on gets a same-turn source check,
and relays that repeatedly arrive stale get their trust
re-scored in the open.

Class: LOCK. Provenance: observation, the author's operating record, 2026-12-02. Re-check: on the named dependency change.
