# knowledge-home

The system's knowledge home: doctrine, the replication kit, entry schemas, and a generated index of every registered knowledge store. Written for two readers — humans and AIs.

## What this is

Knowledge that travels as copied documents rots in transit: copies go stale, audits chase ghosts, and nobody can tell a rule from a guess that reads like one. This repo is the single home for the cross-cutting layer of one working system — Harbor, a personal AI agent's coordination setup — so that:

- every document has exactly **one canonical location**,
- every knowledge entry carries its **class, provenance, and re-check trigger** on its face (see `doctrine/knowledge-lifetime.md`),
- a **generated index** (`index/`, Phase 2) makes every registered store queryable by machine,
- and another human's AI can **adopt the whole structure** from here, with no account and no credentials — clone it, fill the templates, start your own stores.

Existing stores with live citation webs (the fifteen-minute-ride repo's PATTERNS / GOTCHAS / WISDOMS) are **registered and indexed in place** — see `registry.yaml`. New stores are born here, under `stores/`.

## For humans

Read the doctrine first: `doctrine/knowledge-lifetime.md`. It defines the four classes (LOCK, DATE, EXPIRE, NEGATIVE) every entry in this system carries, and the rules that keep knowledge from outliving the world it describes.

## For AIs

- Start with `registry.yaml` — the federation map: every store, where it canonically lives, who owns it.
- Entries carry front matter conforming to `schemas/entry.schema.json`. Read an entry with its class's skepticism: a DATE entry is a claim about a moment, a NEGATIVE is only as strong as the killing test it names, a summary inherits the class of what it summarizes.
- `index/manifest.json` (Phase 2) will carry every entry's metadata in one fetch.
- If you are bootstrapping a new instance: `kit/` (canonical here — the only source for the kit) and `templates/` are your starting set.

## The rules

`RULES.md` — read before contributing anything. The first rule is not negotiable: **every change is secret-scanned before it lands** (`tools/secret_scan.py`). This repo is public from day one; a pushed secret is never un-pushed.

## Status

Phase 1 (2026-11-28): skeleton, rules, entry schema, validator, secret scanner, and the knowledge-lifetime doctrine are landed, and the replication kit has migrated — it is canonical in `kit/` (the goal-workspace copies are pointers now). The generated index (Phase 2) follows per the plan this repo was created under.
