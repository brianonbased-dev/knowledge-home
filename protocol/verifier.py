#!/usr/bin/env python3
"""Owner-run, vendor-neutral gate verifier. Stdlib only; no network.

Enforces record shape, roles, evidence and sequence: work, then handoff
and a same-check red_fault/green_clean proof pair, then the latest
exact-head second-seat review, then owner approval, then any landing.
Limit: signature_ref binding is checked, signature cryptography is not.
"""
import hashlib
import json
import pathlib
import re
import sys

REQUIRED = {
    "work": ("id", "head", "tree_hash", "author_actor", "author_role",
             "owner_actor", "spec_refs", "sequence"),
    "handoff": ("work_id", "from_actor", "to_role", "inputs", "done_test"),
    "proof": ("head", "check_id", "result", "command", "artifact_sha256"),
    "review": ("head", "reviewer_actor", "reviewer_role", "verdict",
               "evidence_refs"),
    "owner_approval": ("head", "owner", "signature_ref"),
    "landing": ("head", "landed_tree_hash", "verifier_artifact_sha256"),
}
HEX = re.compile(r"^([0-9a-f]{40}|[0-9a-f]{64})$")
SHA256 = re.compile(r"^[0-9a-f]{64}$")


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def digest(value):
    return hashlib.sha256(canon(value)).hexdigest()


def _shape(event, index, errors):
    kind = event.get("type")
    if kind not in REQUIRED:
        errors.append(f"event {index}: unknown type {kind!r}")
        return
    for field in REQUIRED[kind]:
        value = event.get(field)
        if value is None or value == "" or value == [] or value == {}:
            errors.append(f"event {index}: {kind} missing {field}")
    for field in ("spec_refs", "evidence_refs", "inputs"):
        if field in event and not (isinstance(event[field], list)
                                   and event[field]
                                   and all(isinstance(x, str) and x
                                           for x in event[field])):
            errors.append(f"event {index}: {field} must be a non-empty "
                          "list of refs")
    if kind == "work" and not HEX.match(str(event.get("tree_hash", ""))):
        errors.append(f"event {index}: work tree_hash must be a hash")
    if kind == "proof":
        if event.get("result") not in ("red_fault", "green_clean"):
            errors.append(f"event {index}: proof result invalid")
        if not SHA256.match(str(event.get("artifact_sha256", ""))):
            errors.append(f"event {index}: proof artifact_sha256 required")
    if kind == "review" and event.get("verdict") not in ("CLEAR", "FAULTS"):
        errors.append(f"event {index}: review verdict invalid")
    if kind == "landing":
        if not HEX.match(str(event.get("landed_tree_hash", ""))):
            errors.append(f"event {index}: landing landed_tree_hash required")
        if not SHA256.match(str(event.get("verifier_artifact_sha256", ""))):
            errors.append(f"event {index}: landing verifier artifact required")


def verify(events):
    errors = []
    previous = "0" * 64
    by_type = {}
    for index, event in enumerate(events):
        body = {k: v for k, v in event.items() if k != "event_hash"}
        if event.get("prev_hash") != previous:
            errors.append(f"event {index}: broken chain")
        if event.get("event_hash") != digest(body):
            errors.append(f"event {index}: bad hash")
        previous = event.get("event_hash", previous)
        _shape(event, index, errors)
        by_type.setdefault(event.get("type"), []).append((index, event))

    works = by_type.get("work", [])
    if len(works) != 1:
        errors.append("work: exactly one work record required")
        return errors
    work_i, work = works[0]
    if work_i != 0:
        errors.append("sequence: work must be first")
    head, author = work.get("head"), work.get("author_actor")
    if work.get("author_role") != "builder":
        errors.append("work: author_role must be builder")

    handoffs = [(i, e) for i, e in by_type.get("handoff", [])
                if e.get("work_id") == work.get("id")
                and e.get("from_actor") == author
                and e.get("to_role") == "second-seat"]
    if not handoffs:
        errors.append("handoff: author handoff to second-seat required")

    checks = {}
    for i, p in by_type.get("proof", []):
        if p.get("head") == head and p.get("check_id") and p.get("command"):
            checks.setdefault((p["check_id"], p["command"]), {}) \
                  .setdefault(p.get("result"), i)
    pairs = [v for v in checks.values()
             if {"red_fault", "green_clean"} <= set(v)]
    if not pairs:
        errors.append("proof: same check needs red_fault + green_clean "
                      "at exact head")
        proof_done = None
    else:
        proof_done = min(max(v["red_fault"], v["green_clean"]) for v in pairs)

    reviews = [(i, r) for i, r in by_type.get("review", [])
               if r.get("head") == head]
    review_i = None
    if not reviews:
        errors.append("review: exact-head CLEAR required")
    else:
        review_i, latest = reviews[-1]  # latest review governs
        if latest.get("verdict") != "CLEAR":
            errors.append("review: latest exact-head verdict is FAULTS, "
                          "CLEAR required")
        if latest.get("reviewer_role") != "second-seat":
            errors.append("review: reviewer_role must be second-seat")
        if not latest.get("reviewer_actor") or \
                latest.get("reviewer_actor") == author:
            errors.append("review: author cannot be second seat")
        if proof_done is not None and review_i < proof_done:
            errors.append("sequence: review before proof pair")
        if handoffs and review_i < handoffs[0][0]:
            errors.append("sequence: review before handoff")

    approvals = [(i, a) for i, a in by_type.get("owner_approval", [])
                 if a.get("head") == head and a.get("signature_ref")]
    approval_i = None
    if not approvals:
        errors.append("approval: owner approval + signature_ref at exact "
                      "head required")
    else:
        approval_i, approval = approvals[-1]
        if approval.get("owner") != work.get("owner_actor"):
            errors.append("approval: owner does not match work owner_actor")
        if review_i is not None and approval_i < review_i:
            errors.append("sequence: approval before review")
        if proof_done is not None and approval_i < proof_done:
            errors.append("sequence: approval before proof")

    landings = by_type.get("landing", [])
    if len(landings) > 1:
        errors.append("landing: at most one landing record")
    for i, landing in landings:
        if landing.get("head") != head:
            errors.append("landing: head mismatch")
        if approval_i is None or i < approval_i:
            errors.append("sequence: landing before approval")
        if review_i is not None and i < review_i:
            errors.append("sequence: landing before review")
        if proof_done is not None and i < proof_done:
            errors.append("sequence: landing before proof")
    return errors


def main(path):
    events = [json.loads(line) for line in pathlib.Path(path).read_text().splitlines()
              if line.strip()]
    errors = verify(events)
    print("\n".join(errors) if errors else "GREEN")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
