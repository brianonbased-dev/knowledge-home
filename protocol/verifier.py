#!/usr/bin/env python3
"""Owner-run, vendor-neutral gate verifier. Stdlib only; no network.

Limit: signature_ref binding is checked, signature cryptography is not.
"""
import hashlib
import json
import pathlib
import sys


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def digest(value):
    return hashlib.sha256(canon(value)).hexdigest()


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
        by_type.setdefault(event.get("type"), []).append(event)

    works = by_type.get("work", [])
    if len(works) != 1:
        errors.append("work: exactly one work record required")
        work = works[0] if works else {}
    else:
        work = works[0]
    head = work.get("head")
    author = work.get("author_actor")
    if not head or not author:
        errors.append("work: head/author_actor required")

    checks = {}
    for proof in by_type.get("proof", []):
        if proof.get("head") == head:
            checks.setdefault(proof.get("check_id"), set()).add(proof.get("result"))
    if not any({"red_fault", "green_clean"} <= results for results in checks.values()):
        errors.append("proof: same check needs red_fault + green_clean at exact head")

    clears = [r for r in by_type.get("review", [])
              if r.get("head") == head and r.get("verdict") == "CLEAR"]
    if not clears:
        errors.append("review: exact-head CLEAR required")
    elif not any(r.get("reviewer_actor") and r.get("reviewer_actor") != author
                 for r in clears):
        errors.append("review: author cannot be second seat")

    approvals = [a for a in by_type.get("owner_approval", [])
                 if a.get("head") == head and a.get("signature_ref")]
    if not approvals:
        errors.append("approval: owner approval + signature_ref at exact head required")
    return errors


def main(path):
    events = [json.loads(line) for line in pathlib.Path(path).read_text().splitlines()
              if line.strip()]
    errors = verify(events)
    print("\n".join(errors) if errors else "GREEN")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
