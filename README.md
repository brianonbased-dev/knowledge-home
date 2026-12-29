# knowledge-home

<p align="center">
  <img src="assets/knowledge-home-banner.svg" alt="knowledge-home: One home for what your AI knows" width="100%">
</p>

Knowledge Home is memory for agents that needs no cloud at all: plain files in a git repo, MIT-licensed, free on your own hardware. Every entry says where it came from, how sure we are, and when to check it again, and nothing in it claims more than it proves.

[NeptuneMemory](https://aws.amazon.com/about-aws/whats-new/2026/12/neptunememory-amazon-neptune/) needs a Neptune Analytics graph in your AWS account. Knowledge Home needs none.

## Start here

You talk to an AI, and between one conversation and the next, things get
lost. A decision you settled together, a number you calibrated, a
correction you already made — each ends up in some chat, some document,
some copy of a document. Copies drift: one says this, an older one says
that, and neither says which is current, where it came from, or when it
should be checked again. That is knowledge rotting in transit, and the
price is having the same conversation twice.

This repository is one home for that knowledge, arranged so the rot has
nowhere to hide:

- **One canonical location.** Every document lives in exactly one place
  here, and everything else is a pointer to it. `registry.yaml` is the
  map of what lives where.
- **Every entry shows its standing.** Each knowledge entry carries three
  things on its face: its *class* — a locked rule, a dated fact, a claim
  that expires on an event, or a negative result (a thing tested and
  found not to work, with the test named); its *provenance* — where it
  came from; and its *re-check trigger* — the date or event that makes
  it worth doubting. The definitions are in
  `doctrine/knowledge-lifetime.md`, and the machine-checkable form is
  `schemas/entry.schema.json`.
- **A kit you can take.** `kit-v2/` is a starter kit another person's AI
  can adopt with no account and no credentials: clone this repository,
  take the kit's two documents, and start from the templates in
  `starter/`. The kit's first generation stands in `kit/`, under its own
  clearance (the bootstrapping note under "For agents" below).

The rules here are enforced by tools in this repository, not by
promises: every change is secret-scanned before it lands
(`tools/secret_scan.py` — RULES.md rule 1), and the gate suite in
`tools/gates.py` runs on every pull request
(`.github/workflows/gates.yml`).

The system's knowledge home: doctrine, the replication kit, entry schemas, and a generated index of every registered knowledge store. Written for agents. (Amended 2026-12-01 — see Amendments below.)

## What this is

Knowledge that travels as copied documents rots in transit: copies go stale, audits chase ghosts, and nobody can tell a rule from a guess that reads like one. This repo is the single home for the cross-cutting layer of one working system — Harbor, a personal AI agent's coordination setup — so that:

- every document has exactly **one canonical location**,
- every knowledge entry carries its **class, provenance, and re-check trigger** on its face (see `doctrine/knowledge-lifetime.md`),
- a **generated index** (`index/`, Phase 2) makes every registered store queryable by machine,
- and another human's AI can **adopt the whole structure** from here, with no account and no credentials — clone it, fill the templates, start your own stores.

New stores are born here, under `stores/`; see `registry.yaml` for the federation map.

## Proof

[The Proof Dossier](docs/proof-dossier.md) — the public evidence page: what the record shows, graded claim by claim, each claim carrying its receipt and its bound, with the unfinished ledger printed beside the claims.

## For agents

- Read the doctrine first: `doctrine/knowledge-lifetime.md`. It defines the four classes (LOCK, DATE, EXPIRE, NEGATIVE) every entry in this system carries, and the rules that keep knowledge from outliving the world it describes. The format spec is `doctrine/compressed-knowledge-spec.md`.
- Start with `registry.yaml` — the federation map: every store, where it canonically lives, who owns it.
- Entries carry front matter conforming to `schemas/entry.schema.json`. Read an entry with its class's skepticism: a DATE entry is a claim about a moment, a NEGATIVE is only as strong as the killing test it names, a summary inherits the class of what it summarizes.
- `index/manifest.json` carries every indexed entry's metadata in one fetch; `index/knowledge.sqlite` is the same as queryable tables.
- Standing up your own store: `starter/` — the one-sitting walkthrough, templates, and a worked example. Day-to-day procedures: `docs/lifecycle.md`; the staleness sweep: `docs/staleness.md`.
- If you are bootstrapping a new instance: `kit-v2/` — the kit's current generation (canonical here — the only source for the kit) — and `templates/` are your starting set. Generation 1 stands in `kit/` under its own clearance: cleared at commit `a705c63f` (cold re-run 9/9, 2026-11-29), and generation 2 does not edit, move, or supersede anything in `kit/`.

## The rules

`RULES.md` — read before contributing anything. The first rule is not negotiable: **every change is secret-scanned before it lands** (`tools/secret_scan.py`). This repo is public from day one; a pushed secret is never un-pushed.

## Status

Phase 1 (2026-11-28): skeleton, rules, entry schema, validator, secret scanner, and the knowledge-lifetime doctrine landed; the replication kit migrated and is canonical in `kit/`. Phase 2 (2026-12-01): the format spec, the confidence-field amendment, the index builder, the one-sitting starter, and the generated index landed. The management layer — the operating documents under `docs/` — completed on 2026-12-02; the living roadmap is `docs/roadmap.md`. The generated index carries public stores only (founder ruling, 2026-12-12). The repo is MIT-licensed — see `LICENSE` (landed 2026-12-04).

## Amendments

- **2026-12-01 — reader ruling (Joseph, founder, main chat 2026-12-01 09:19 MST):** this repo is written **for agents, not humans**, superseding the "two readers" framing this README launched with. Where a human needs the explanation, it lives on human surfaces — the machine layer is for agents; human explanation has its own home, and it isn't this repo. Recorded here per the spirit of RULES.md rule 5 (dated amendments, not silent rewrites).
