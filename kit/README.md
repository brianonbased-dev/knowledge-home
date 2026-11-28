# kit/

The replication kit — the bootstrap that brings another human's AI up to this
system's level — is canonical here.

Status (2026-11-28): **migration landed.** The canonical kit is the pair in
this directory — `harbor-bootstrap-kit.md` + `harbor-bootstrap-kit-details.md`
— migrated from Harbor's goal workspace, whose copies are now pointers to
this directory. Consumers pin a commit of this repo instead of holding
copies — copies are how the 2026-11-27/28 stale-copy audit chases happened.

Every change to this directory is secret-scanned before it lands
(RULES.md rule 1); the migration's scan result is recorded in its commits.
