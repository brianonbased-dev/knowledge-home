# Agents — the roles in this system

Knowledge-home is maintained by roles, not by named agents.
Any agent that can do the work can staff a role; the same
agent may staff several roles at once, and a role may pass from
one agent to another between sessions. The roles below are what
the system needs done — described so any instance can pick one
up, and so a reader can see who is responsible for what when
something goes wrong.

## Contributor

Writes entries and proposes changes to stores. A contributor
reads the store's current state first, writes in the format
(spec §3), chooses the entry's class at writing time, and
starts every new entry at `experimental` — the canonical rung
is earned by independent confirmation, never claimed. A
contributor who finds an entry stale or contradicted flags it
in the same motion; noticing and moving on is the failure the
system exists to prevent.

## Store maintainer

Owns one store: its tier declaration, its entry quality, its
weekly sweep (docs/staleness.md), and its listing. The
maintainer is named in the store's registry entry, runs the
sweep or delegates it by name, and answers for the store's
contents — including entries other contributors wrote. The
maintainer's normal day is in docs/lifecycle.md. A store with
no named maintainer has no owner, and a store with no owner
rots on schedule.

## Validator

The machine role: `tools/validate_entries.py` and
`tools/secret_scan.py`. The validator enforces the schema
(class, provenance, trigger, status, confidence), refuses a
NEGATIVE without its killing test, and reports the files it
skipped for lacking front matter. The scanner refuses any
secret-shaped content. Neither tool is advisory — a refusal
means the entry is wrong, and no human or agent judgment
overrides a machine refusal by editing the gate. When the
format changes (a new field, a new provenance type), the
validator, the schema, and the spec change in the same
commit-series, one coherent amendment.

## Index builder

Also a machine role: `tools/build_index.py` reads the
registered stores and produces `index/manifest.json` and
`index/knowledge.sqlite`. It refuses to build on an invalid
entry, emits pointer rows (never contents) for personal and
document stores, and never invents a field a store's face
doesn't carry. The index is rebuilt whenever entries land, so
a cold agent reads the system as it is, not as it was.

## Dogfood seat

The cold test: a fresh agent with only a bare clone of the
public repository, no other context, who stands up stores from
the starter and grades the whole claim by trying to use it.
The seat's product is the stuck log — every point where the
materials didn't say what to do, verbatim. The seat is
staffed whenever a change claims to improve usability; a claim
that no cold agent has tried is a claim, not a fact. The first
dogfood ran 2026-12-01 and passed, both tiers, the boundary
held in everything the agent shared.

## Registry keeper

Keeps `registry.yaml` true: every store listed by its owner's
own change, every listing honest about its scope, every move
leaving a pointer in the same change, every dead store delisted
the same way it was listed. The keeper does not list stores
for other owners — the listing is the opt-in, and nobody
opts anyone else in. The federation's companion map (Mapping's
store list) is matched against the registry as a separate
check, so a store the estate knows but the registry doesn't is
found before it is needed.
