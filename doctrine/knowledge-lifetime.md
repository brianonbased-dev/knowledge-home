# Knowledge-Lifetime Doctrine

Written 2026-11-28. Source: Joseph's directive, main chat 2026-11-28 13:36 MST ("True knowledge should be temporary knowledge that just causes boost and misdirection when things change. We need to determine whats worth to you and me locking into knowledge and whats going to be fixed or changed that will need new context"), the four classes as proposed by Harbor and approved by Joseph the same hour, and two amendments that arrived by relay at 13:41 MST (dead ends name the killing test; locked rules name their provenance) — relayed proposals when they arrived (Harbor's record wrongly credited them to Joseph at the time; corrected 2026-11-29), ratified by Joseph in his own words on 2026-11-29 (main chat, 10:24 MST) and his ruling from that date.

## The principle

Knowledge boosts while the world matches it and misdirects after the world moves. An entry does not announce its own expiry; it keeps being cited with the same confidence it had when it was true. So the lifetime is decided when the entry is written, not when it is read.

## The four classes

**1. LOCK — mechanisms and invariants.**
How the world works, not what it currently says. Membership test: would this still be true if every open defect were fixed tomorrow? If yes, it may lock.
Every locked entry names its provenance: the document, merged change, or ruling it came from, with a date. A locked entry whose provenance cannot be produced is demoted to a guess at the weekly check — it may be true, but it does not get to read like a rule.

**2. DATE — current-state facts.**
Bundle hashes, heads, counts, deployment state, who is silent, what is broken right now. These live in dated state (dated notes, state-of-the-world), never in the grammar of permanence, and any use re-verifies against the live source. The failure this class prevents is not writing state down; it is writing state as fact.

**3. EXPIRE-ON-EVENT — the provisional.**
Anything about something slated to be fixed or decided: a gotcha about a live defect, a calibration awaiting its grade, a parked item. Every such entry carries its kill condition on its face — the fixing PR, the grade date, the ruling that resolves it. When the event lands, the entry is re-read in the same motion that closes the event and is promoted, rewritten, or deleted. An expired entry still firing is misdirection with a citation.

**4. LOCKED NEGATIVE — the dead ends.**
Claims that were tested and died. These lock hardest, because their job is to stop the future re-proposing them — and they carry the strictest citation duty: a dead end names the test that killed it, which count, on which data. That citation is what makes the lock honest instead of superstition: if conditions genuinely change, a named person can deliberately reopen the question by naming why the killing test no longer governs. A negative without its killing test blocks forever and teaches nothing.

## Entry requirements

Every knowledge entry, in any store, carries on its face:
- its class (LOCK / DATE / EXPIRE / NEGATIVE),
- its provenance (document, merged change, or ruling, with date),
- its re-check trigger (a date for DATE, an event for EXPIRE, the killing test for NEGATIVE; LOCK entries re-check when their provenance is superseded),
- for negatives, the killing test and its data.

## The weekly rot sweep

The weekly memory-consistency pass hunts, in order:
1. DATE-class facts living inside locked stores (state smuggled in as fact),
2. EXPIRE entries whose event has landed but were never re-read,
3. LOCK entries whose provenance cannot be produced,
4. NEGATIVE entries cited anywhere without their killing test.

Findings are fixed in place or demoted; the sweep reports what it demoted.

## First audit (commissioned 2026-11-28)

- The ride knowledge stores (repo knowledge/PATTERNS.md, knowledge/GOTCHAS.md) — Live Window desk classifies every entry, flags rotten and unprovenanced ones.
- Harbor's MEMORY.md — main classifies every bullet; state-smuggled bullets move to dated state or gain dates and triggers.
- AGENTS.md rules — provenance spot-check (most already carry a date and a ruling).

The audit reports classifications and demotions; it does not silently delete. Deletions of locked entries are reported by name.

## Amendments — 2026-11-28, Eggbot audit second pass (issue draft relayed by Joseph)

Two gaps the first writing did not close. Both verified against the doctrine's text before adoption; both adopted the same day.

**A1. Provenance pointers and dependencies are watched, not wished at.**
The entry requirements already gave LOCK entries a re-check trigger ("when their provenance is superseded") — but a trigger nobody monitors is a wish. Rule: LOCK and NEGATIVE entries name their load-bearing dependencies on their faces — the platform behavior, settlement source, cited document, or record schema the entry stands on. A change to a named dependency fires a re-read of every entry that names it, in the same motion as the change, beside the weekly calendar sweep. This covers charter and doctrine documents themselves: amending a document flags every entry citing it as provenance. The weekly sweep remains the backstop; it is no longer the only check.

**A2. A summary is knowledge, with a lifetime of its own.**
The classes govern store entries, but knowledge also travels as relayed summaries, and a summary's characteristic failure is omission, not error — the verify-relayed-claims rule does not reach it. Rule: a summary inherits the class of what it summarizes and is read with that class's skepticism. Decisions above routine weight are made from the underlying artifact, not from a summary of it; where a decision does ride on a summary, the record says so, so a later reader knows which selection they are standing on. First exhibit, owned by Harbor: the 2026-11-28 annotation-pass approvals rode on the desk's compressed audit summary; the full audit file existed and was filed, but the selection of what reached main was the desk's. The approvals stand — each named proposal was checkable by name — and the gap is recorded so the next approval names its basis.

**A3. Observation is a provenance type.** (Founder ruling, Joseph, 2026-12-01.)
The provenance list above — document, merged change, or ruling — predates the personal tier. A personal store's core content is its author's own dated observations, which are none of the three. Rule: provenance may be an **observation**, whose reference names the author's own observation record (a dated log, notes, or ledger the author can produce) and whose date is the observation's date. An observation carries the same duty as any provenance: if the record cannot be produced at the weekly check, a LOCK entry standing on it is demoted to a guess, exactly as for a missing document. Found by the 2026-12-01 cold dogfood, whose agent had to fudge its own observations as `document`; ruled the same day.
