#!/usr/bin/env python3
"""Kit structural check — the kit's step set, enforced.

Usage: python3 tools/kit_check.py [kit-dir]
With no arguments it checks kit-v2/. --selftest runs the fixtures:
fixtures/kit-spine-intact.md + fixtures/kit-details-intact.md must
pass, and the two missing-step fixtures must fail naming Step Q.

The secret scan catches leaked keys; it cannot see breakage. A step
deleted from the kit left every gate green (demonstrated 2026-12-21),
so this leg guards the kit's structure instead: the spine
(harbor-bootstrap-kit-v2.md) carries one section per step headed
"### Step <X> —" and the details (harbor-bootstrap-kit-v2-details.md)
mirror them 1:1 as "## §<X> —", for the required set {0, A–R}.

A deleted step is one required identifier whose section is absent
from the spine, absent from the details, or present in one file and
not the other; the check fails naming the identifier and the file.
Prose edits inside a step, word-count changes, and title wording
after the em dash are not breakage and do not fire it; a heading
renamed out of the "Step <X> —" / "§<X> —" form is a deletion of
that identifier. Group headers ("### Steps I–N — …") are not steps
and are not counted. Scope: presence of the required set in both
files — order, additions, and duplication are not policed here.

Founder ruling 2026-12-21: "It has to go red when the kit is broken,
not only when a key leaks."
"""
import os
import sys

REQUIRED = ["0"] + [chr(c) for c in range(ord("A"), ord("R") + 1)]
SPINE_NAME = "harbor-bootstrap-kit-v2.md"
DETAILS_NAME = "harbor-bootstrap-kit-v2-details.md"


def _idents(text, prefix):
    """Identifiers from headings of the form '<prefix><X> — ...'.

    The singular form only: the spine's group headers ("### Steps
    I–N — …") do not start with the "### Step " prefix (no space
    after "Step"), so they are never counted as steps.
    """
    out = []
    for line in text.splitlines():
        if line.startswith(prefix) and " — " in line:
            ident = line[len(prefix):].split(" — ")[0].strip()
            if ident:
                out.append(ident)
    return out


def spine_idents(text):
    return _idents(text, "### Step ")


def details_idents(text):
    return _idents(text, "## §")


def check_pair(spine_path, details_path):
    """Structural errors for one spine/details pair; [] is intact."""
    try:
        with open(spine_path, encoding="utf-8") as fh:
            spine_text = fh.read()
    except OSError as e:
        return [f"cannot read the spine ({spine_path}): {e}"]
    try:
        with open(details_path, encoding="utf-8") as fh:
            details_text = fh.read()
    except OSError as e:
        return [f"cannot read the details ({details_path}): {e}"]
    spine = spine_idents(spine_text)
    details = details_idents(details_text)
    spine_set, details_set = set(spine), set(details)
    errors = []
    for ident in REQUIRED:
        if ident not in spine_set:
            errors.append(
                f"Step {ident} missing from the spine ({spine_path})")
        if ident not in details_set:
            errors.append(
                f"§{ident} missing from the details ({details_path})")
    for ident in sorted((spine_set ^ details_set) - set(REQUIRED)):
        side = "spine" if ident in spine_set else "details"
        other = "details" if ident in spine_set else "spine"
        errors.append(
            f"step identifier {ident!r} present in the {side} but not "
            f"the {other} ({spine_path} / {details_path})")
    if spine_set != details_set:
        diff = ", ".join(sorted(spine_set ^ details_set))
        errors.append(
            f"spine↔details step sets differ (mismatch on: {diff})")
    return errors


def selftest():
    here = os.path.dirname(os.path.abspath(__file__))
    fixtures = os.path.join(here, "fixtures")
    intact_spine = os.path.join(fixtures, "kit-spine-intact.md")
    intact_details = os.path.join(fixtures, "kit-details-intact.md")
    missing_spine = os.path.join(fixtures, "kit-spine-missing-step.md")
    missing_details = os.path.join(fixtures, "kit-details-missing-step.md")

    ok = check_pair(intact_spine, intact_details)
    assert not ok, f"selftest: intact fixture pair failed: {ok}"

    s = check_pair(missing_spine, intact_details)
    assert s, ("selftest: spine-missing fixture PASSED — a step "
               "deleted from the spine is not being caught")
    assert any("Step Q" in e and "spine" in e for e in s), (
        f"selftest: spine-missing fixture failed without naming "
        f"Step Q and the spine: {s}")

    d = check_pair(intact_spine, missing_details)
    assert d, ("selftest: details-missing fixture PASSED — a step "
               "deleted from the details is not being caught")
    assert any("§Q" in e and "details" in e for e in d), (
        f"selftest: details-missing fixture failed without naming "
        f"§Q and the details: {d}")

    print(f"selftest OK: intact fixture pair passes; spine-missing "
          f"fixture fails ({'; '.join(s)}); details-missing fixture "
          f"fails ({'; '.join(d)})")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    targets = [a for a in argv if not a.startswith("--")]
    kit_dir = targets[0] if targets else "kit-v2"
    spine_path = os.path.join(kit_dir, SPINE_NAME)
    details_path = os.path.join(kit_dir, DETAILS_NAME)
    errors = check_pair(spine_path, details_path)
    for e in errors:
        print(f"FAIL kit_check: {e}")
    if errors:
        print(f"kit_check: {len(errors)} structural error(s) in {kit_dir}")
        return 1
    print(f"kit_check: step set intact — all {len(REQUIRED)} identifiers "
          f"(0, A–R) present in both {spine_path} and {details_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
