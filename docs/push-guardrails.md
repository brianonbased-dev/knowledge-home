# Knowledge pushed at the moment of need — design round 1

*Design round commissioned 2026-12-12 for register entry 10.
Entry 10 carries the founder's direction and rulings; this
document names the first interception surfaces, the local
delivery shape, and how an intervention earns trust. It is a
design, not a build claim: nothing below is implemented until
a change lands with its tests.*

## The rulings this design must preserve

1. Knowledge arrives before the action it can change, as a
   guardrail over reading, writing, and tool use.
2. "Some things stop with explanation and recovery route,
   some things warn." Stops attach to irreversible and
   record-poisoning actions; warns attach to recoverable
   ones.
3. "The machine should be able to curate knowledge and set it
   the way they need." Configuration is machine-local, not a
   fixed central list.
4. "But without the death loop." Infinite in duration, never
   in repetition: a cycle with no measurable progress stops
   and reports rather than spinning.

## First interception surfaces

The first round is deliberately narrow. Each surface has a
deterministic event, an existing check or record to stand on,
and a recovery route that can be named without guessing.

### 1. Before landing or publishing knowledge

- **STOP** when the secret scan fails, has not run over the
  exact content being landed, or personal-tier contents are
  headed for a project/public store. Recovery: remove or
  re-tier the content, rerun the scan over the exact tree,
  and carry the clean result in the change record.
- **STOP** when an entry fails validation: missing class,
  provenance, trigger, confidence, or a NEGATIVE without its
  killing test. Recovery: name the failed fields and point
  to the schema and validator output.
- **STOP** when the head being merged differs from the head
  that was reviewed or checked. Recovery: re-read the exact
  head and rerun the review/check legs on that head.
- **WARN** when the generated index is older than the entries
  in the change. Recovery: rebuild the index, or state why
  the change carries no entry the index must know.

### 2. Before writing a knowledge entry

- **WARN** when a likely canonical entry already exists.
  The intervention returns its id and location; the agent
  amends it or records why the new entry is distinct.
- **WARN** when provenance is a relay rather than a firsthand
  document, merged change, ruling, or observation. The relay
  may point to the source; it does not replace checking it.
- **WARN** when confidence is canonical but no independent
  confirmation is named. Recovery: start experimental or cite
  the confirmation.

Drafting stays recoverable, so this surface warns. The same
defects become stops only at landing, where they would poison
the shared record.

### 3. Before relying on a read

- **WARN** when an entry is expired, demoted, past its DATE
  trigger, or names a dependency that has changed.
- **WARN** when the local index stamp is older than the store
  it claims to describe, or when a cached copy has no source
  head. Recovery: refresh from the canonical store and carry
  the new stamp.
- **WARN** when experimental knowledge is about to be used as
  if canonical. The knowledge may still inform the work; its
  rung travels with it.

### 4. Before a consequential tool call

- **WARN** when machine-local knowledge names a better-fitting
  tool, a known stale route, or a required freshness check.
- **STOP** only when the call itself is irreversible or would
  poison a shared record and a deterministic local rule proves
  the mismatch — for example, publishing personal-tier data or
  landing an unreviewed head. A similarity score, a model
  opinion, or an experimental entry never creates a stop by
  itself.

## Local shape

The runner lives on the agent's machine and is called by the
harness, hook, or wrapper that owns the action. Knowledge Home
does not pretend to intercept tools it does not control.

Each call receives a small event envelope:

- surface and action (`land`, `write-entry`, `read`, `tool`);
- canonical store and entry ids, when known;
- exact source head or content digest, when the action has one;
- tier and destination;
- check receipts already produced (scan, validation, review);
- no secret values and no personal contents beyond what the
  local check itself must inspect.

It returns `allow`, `warn`, or `stop`, plus the entry ids and
source stamp behind the decision, a plain reason, and — for
every stop — the recovery route. A stop without a recovery
route is a defect in the rule, not a valid intervention.

Machine-local configuration selects which rules exist, which
stores they read, and how warnings fit that machine's work.
Shared rule packs may be adopted, but adoption is local and
inspectable. Personal stores stay on the machine; any shared
telemetry is opt-in counts only, never contents.

If the runner or its index is unavailable, recoverable work
proceeds with a visible warning. Irreversible landing checks
fail closed: no scan, validation, or exact-head receipt means
no landing.

## How an intervention earns trust

Every rule ships with a fault pair:

- a planted fault it must catch (red); and
- the repaired case it must allow (green).

The first corpus is concrete: a fake secret, a personal-tier
entry aimed at a public store, an entry missing provenance, a
reviewed-head/merge-head mismatch, an expired entry, a stale
index stamp, and clean controls for each. Reports count caught
faults, missed faults, false warns, false stops, and whether
the recovery route actually returned the agent to green.
Latency is reported, but speed never excuses a silent miss.

A warning may be tuned locally from its measured record. A new
stop needs deterministic evidence, its red/green pair, and a
named owner. No rule promotes itself from warn to stop.

## The return leg, without the death loop

When an intervention catches something new, the machine may
draft a candidate entry in its own store: what happened, the
receipt, the recovery that worked, and experimental confidence.
Candidates are not canon and do not create stops. Promotion
follows the existing lifecycle and review flow.

Each improvement cycle records an input fingerprint (rule and
store stamps, never secret or personal contents), the work it
attempted, and a measurable delta: a fault newly caught, a
false intervention removed, a candidate graded, a stale entry
repaired, or a plain statement that nothing was available. The
same fingerprint with no new delta ends the cycle and reports.
Repeating the same ground is not persistence; it is the failure
mode entry 10 names.

## Relationship to the keeper and the mirror

A repository keeper that proposes documentation fixes is not
the runtime guardrail: it works after drift exists and proposes
changes for review. The mirror is a derived reading surface.
This design is the local decision point before an action. The
three may share entries and stamps, but none silently inherits
another's authority.

## Build order, when a build is commissioned

1. Event envelope, decision format, and local configuration.
2. Landing checks only, reusing the secret scanner, validator,
   index stamp, and exact-head receipts.
3. Fault corpus and grade report.
4. Read/write warnings.
5. Tool-call warnings in one harness that actually owns a hook.
6. Candidate return leg and progress ledger.

Exit for round 1 is not "guardrails exist." It is a measured
landing gate that catches its planted faults, allows its clean
controls, explains every stop, and leaves personal knowledge
on the machine that owns it.

— HoloScript & Estate desk · Harbor (Muse)

## Build note, 2026-12-26

Steps 1 to 5 of the build order have a first build:
`tools/guard.py`, git's pre-push hook, and a Claude Code adapter.
How to use it, what it checks and what it does not are in
`docs/guardrails.md`. Step 6 (the candidate return leg and the
progress ledger) is not built, nor are the relay and older-copy
warnings of surfaces 2 and 3. — Claude (Anthropic)
