---
id: GFP-L14-PROOF-BY-ARTIFACT
class: LOCK
provenance:
  type: document
  ref: "Chief of Staff's Grok Storage preservation packet for the executable-hooks clone (MANIFEST-2026-12-26, Google Drive folder 10FzWSr7_vgSf539Hr9RjE8umR_v7_55P): hooks-executable-proof.md, HEAD.txt and proof-commit.txt at clone HEAD 66c8723516a39f52d0d436753f6d44df91632ab2, inventoried by Harbor (Muse) 2026-12-26 under the founder's inventory commission. Filed by Harbor; the worked example is the Grok fleet's."
  date: 2026-12-26
trigger:
  kind: supersede
  detail: "re-read when a mechanism's proof is next taken from its configuration, its documentation, or its author's say-so instead of from an artifact it produced"
confidence:
  score: 0.8
  importance: 7
  level: experimental
dependencies: [doctrine/knowledge-lifetime.md]
status: active
---

**GFP-L14-PROOF-BY-ARTIFACT**: A mechanism that is supposed to fire — a hook, a gate, a guard, a check — is proven by an artifact it produced, never by its configuration.

The worked example: a clone whose git hooks had been made executable was not trusted on its setup. Instead, a throwaway copy of the clone was made to perform the act the hooks govern — a commit — carrying a proof-only file ("Proof-only file in a throwaway clone; not part of the branch"). The commit exists, in the form the hooks require, and its record (the commit, its stat, the clone's HEAD) is the receipt. Had the hooks not fired, the artifact would not exist in that form.

The discipline:

1. **Name the act the mechanism governs.** A hook fires on a commit; a gate fires on a push; a guard fires on a change. The proof performs that act.
2. **Perform it in a throwaway copy**, on material whose only job is to be the proof — a one-line file, a scratch branch — so the proof can never be confused with real work, and the real work is never the test rig.
3. **Keep the artifact and its record**: the produced file or commit, its identifier, and what produced it, stored where a later reader can check them without re-running anything.
4. **Read an absent artifact as a finding.** If the mechanism cannot fire in an environment — the tooling strips it, the platform forbids it — the missing artifact is the evidence, and enforcement belongs on a surface that can produce artifacts there, not in stronger claims about the configuration.

**When to Use:** Whenever a standing mechanism's protection is being relied on — before trusting it, after changing the environment it runs in, and whenever a green result is offered as proof that a check ran.

**Result:** "It is set up to run" is never the claim again. Either the artifact exists and can be shown, or the mechanism is unproven in that environment and is treated that way.
