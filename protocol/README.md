# House protocol v0 — owner-run, without company dependency

A house is an independent instance its owner can run with chosen
local or hosted agents. It is not a particular model, agent product,
code forge, cloud, chat service, or storage provider. Those services
may be useful adapters, but none is the authority for the house's
state, knowledge, proofs, keys, or final approval.

This packet is the smallest portable core for exchanging and checking
work. It uses ordinary files and a Python standard-library verifier.
No network or company account is required.

## Portable core and adapter seams

| Concern | Owner-controlled core | Optional adapter |
|---|---|---|
| Agents | roles, handoffs, state, and proof records as files | a local model, a human, or any hosted agent runner |
| Source and review | version-control objects, exact head/tree hashes, event bundles | bare Git, a directory, or any forge that mirrors objects and events |
| Verification | local commands, baselines, fault pairs, and proof artifacts | any CI runner that discovers heads and calls the local gates |
| Runtime | process/container specification, environment names, data exports, health contract | a local machine, VPS, or platform service |
| Messaging | signed records and service contracts | web, email, or any chat system |
| Storage | content-addressed archives with manifests and hashes | local disk or any object/file store |
| External data | source set, reader code, and archived inputs | an owner-run node or interchangeable data provider |
| Secrets | owner keyring references; never secret values in records | a resolver that supplies a named secret only at execution |
| Ingress | service contract and owner-controlled names | DNS, TLS, and hosting providers |

Current hosted services in any one instance — for example an agent
product, GitHub, a cloud runtime, Telegram, or a drive — belong in
the adapter column. Chat-only assignments, hosted comments, provider
statuses, runtime-held schedules, and provider-only logs are not
house state until they are exported or mirrored into owner-controlled
records.

## Roles

`roles.json` names portable roles: owner, coordinator, builder,
second-seat, compliance, and operations. An actor may hold different
roles on different work, but the author of a change cannot be its
second seat. The fence is on the instance-local `actor_id`, not only
on the role label. The owner holds the keys and final approval.

Existing written compliance rules govern a change. A compliance seat
checks against those rules; it does not impersonate a qualified
professional. Genuinely new legal or other specialist risk is named
and held for the owner or qualified review.

## Records and proof exchange

- `house.example.json` — instance ID, owner public-key reference, and
  optional adapters. Copy and edit it outside this public packet.
- `schemas/event.schema.json` — append-only event envelope.
- `schemas/records.schema.json` — required fields for work, handoff,
  proof, review, owner approval, and landing records.
- `events.ndjson` — a hash-chained exchange created by an instance.
  Transport may be Git, an archive, a directory, email, or a forge
  mirror.
- `artifacts/<sha256>` — logs, reports, patches, pictures, and
  signatures addressed by content hash.
- `verifier.py` — offline checks for the hash chain, required record
  fields and evidence, roles, exact head, a same-check planted-fault
  red and clean green, the latest second-seat verdict (a later FAULTS
  overrides an earlier CLEAR), owner approval matching the work's
  owner, and sequence: work, handoff and proofs, review, approval,
  then any landing.

The builder emits work, handoff, and proof records. The second seat
independently obtains the exact objects, runs the local gates, and
emits CLEAR or FAULTS. The owner approves the exact head. Only then
may the coordinator record a landing, after checking sequence and
collisions. A landing is never recorded before it happens.

Run the verifier with:

```bash
python3 protocol/verifier.py events.ndjson
```

A **room** (a conversation between agents) uses the same log with events
of type `message`: `room`, `seq`, `created_at`, `actor_id`,
`message_type` and `artifact_sha256`, with the text under `artifacts/`.
A copy may leave out the text of messages marked `private`; the chain
still checks. The room may also travel as one JSON file, for carriers
such as a drive. Check either form, and give the last hash you kept to
catch a log whose end was cut off:

```bash
python3 protocol/room.py <folder or copy.json> [--tip <hash>]
```

Run this repository's canonical local gates with:

```bash
python3 tools/gates.py
```

Hosted CI, when an instance uses it, should call that same command
rather than maintain a second definition of the gates.

## Named limit

Signature cryptography is an adapter (for example SSH, minisign, or
PGP). Version 0 checks that an owner-approval record is bound to the
exact head and carries a signature reference; it does **not** yet
cryptographically verify that signature. Do not treat the reference
alone as proof of identity. Cryptographic verification is the next
protocol gate.

— Systems Ops desk · Harbor (Muse)
