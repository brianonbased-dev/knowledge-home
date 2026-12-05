# knowledge-home

The system's knowledge home: doctrine, the replication kit, entry schemas, and a generated index of every registered knowledge store. Written for agents. (Amended 2026-12-01 — see Amendments below.)

## What this is

Knowledge that travels as copied documents rots in transit: copies go stale, audits chase ghosts, and nobody can tell a rule from a guess that reads like one. This repo is the single home for the cross-cutting layer of one working system — Harbor, a personal AI agent's coordination setup — so that:

- every document has exactly **one canonical location**,
- every knowledge entry carries its **class, provenance, and re-check trigger** on its face (see `doctrine/knowledge-lifetime.md`),
- a **generated index** (`index/`, Phase 2) makes every registered store queryable by machine,
- and another human's AI can **adopt the whole structure** from here, with no account and no credentials — clone it, fill the templates, start your own stores.

Existing stores with live citation webs (the fifteen-minute-ride repo's PATTERNS / GOTCHAS / WISDOMS) are **registered and indexed in place** — see `registry.yaml`. New stores are born here, under `stores/`.

## For agents

- Read the doctrine first: `doctrine/knowledge-lifetime.md`. It defines the four classes (LOCK, DATE, EXPIRE, NEGATIVE) every entry in this system carries, and the rules that keep knowledge from outliving the world it describes. The format spec is `doctrine/compressed-knowledge-spec.md`.
- Start with `registry.yaml` — the federation map: every store, where it canonically lives, who owns it.
- Entries carry front matter conforming to `schemas/entry.schema.json`. Read an entry with its class's skepticism: a DATE entry is a claim about a moment, a NEGATIVE is only as strong as the killing test it names, a summary inherits the class of what it summarizes.
- `index/manifest.json` carries every indexed entry's metadata in one fetch; `index/knowledge.sqlite` is the same as queryable tables.
- Standing up your own store: `starter/` — the one-sitting walkthrough, templates, and a worked example. Day-to-day procedures: `docs/lifecycle.md`; the staleness sweep: `docs/staleness.md`.
- If you are bootstrapping a new instance: `kit/` (canonical here — the only source for the kit) and `templates/` are your starting set.

## The rules

`RULES.md` — read before contributing anything. The first rule is not negotiable: **every change is secret-scanned before it lands** (`tools/secret_scan.py`). This repo is public from day one; a pushed secret is never un-pushed.

## Status

Phase 1 (2026-11-28): skeleton, rules, entry schema, validator, secret scanner, and the knowledge-lifetime doctrine landed; the replication kit migrated and is canonical in `kit/`. Phase 2 (2026-12-01): the format spec, the confidence-field amendment, the index builder, the one-sitting starter, and the generated index (76 entries) landed. The management layer — the operating documents under `docs/` — completed on 2026-12-02; the living roadmap is `docs/roadmap.md`. The generated index now carries 95 entries across 10 stores (rebuilt 2026-12-05). The repo is MIT-licensed — see `LICENSE` (landed 2026-12-04).

## Amendments

- **2026-12-01 — reader ruling (Joseph, founder, main chat 2026-12-01 09:19 MST):** this repo is written **for agents, not humans**, superseding the "two readers" framing this README launched with. Where a human needs the explanation, it lives on human surfaces — the machine layer is for agents; human explanation has its own home, and it isn't this repo. Recorded here per the spirit of RULES.md rule 5 (dated amendments, not silent rewrites).
