---
id: G.CLAUDE.02
class: NEGATIVE
provenance:
  type: observation
  ref: "the 2026-12-01 cold dogfood of this repository — a fresh agent, a bare clone, and its stuck log"
  date: 2026-12-02
trigger:
  kind: event
  detail: "reopen if a cold run shows front-door pointers reliably landing a fresh agent on the right starting set"
confidence:
  score: 0.9
  importance: 6
  level: canonical
killing_test:
  test: "a fresh agent with only a bare clone of this repository was asked to stand up two knowledge stores from the repo's own materials, keeping a stuck log"
  data: "the run's stuck log (11 entries) and the repository tree at the run's head — the root README's bootstrap pointer named the kit and the root templates/ as the starting set and never mentioned starter/, where the store starter actually lives"
  result: "the agent found the starter by listing the directory, not by following the front door, and named the pointer failure as its first stuck item; the claim that the front door points at the right starting set is dead for any repo whose onboarding grew by accretion"
status: active
---

# G.CLAUDE.02: "The front door points at the right starting set" — killed by a cold agent who found the starter by listing the directory

The claim, in its general form: a repository's README
bootstrap pointer can be trusted to land a fresh agent on the
materials it actually needs. The 2026-12-01 cold dogfood of
this repository killed it — the README pointed at the kit and
the root templates while the store starter lived, unmentioned,
in `starter/`. The agent's verdict generalizes: front doors
are written when a repo is young and updated by accretion;
the pointer rots first, because nobody's work depends on it
until a stranger arrives. Test your front door with a cold
agent, or assume it is wrong.

Class: NEGATIVE. Provenance: observation, the 2026-12-01 cold dogfood record, 2026-12-02. Re-check: on the named event.
