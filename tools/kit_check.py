#!/usr/bin/env python3
"""Kit structural check — the kit's step set, enforced.

Usage: python3 tools/kit_check.py [kit-dir]
With no arguments it checks kit-v2/. --selftest runs the fixtures:
the intact fixtures must pass every class, and each planted fixture
must fail naming the identifier, element, or check it plants.

The secret scan catches leaked keys; it cannot see breakage. A step
deleted from the kit left every gate green (demonstrated 2026-12-21),
so this leg guards the kit's structure instead. Three breakage
classes, each with its own plant in the selftest:

1. DELETED STEP (founder ruling 2026-12-21: "It has to go red when
   the kit is broken, not only when a key leaks."). The spine
   (harbor-bootstrap-kit-v2.md) carries one section per step headed
   "### Step <X> —" and the details
   (harbor-bootstrap-kit-v2-details.md) mirror them 1:1 as
   "## §<X> —", for the required set {0, A–R}. A deleted step is
   one required identifier whose section is absent from the spine,
   absent from the details, or present in one file and not the
   other; the check fails naming the identifier and the file.
   Prose edits inside a step, word-count changes, and title wording
   after the em dash are not breakage and do not fire it; a heading
   renamed out of the "Step <X> —" / "§<X> —" form is a deletion of
   that identifier. Group headers ("### Steps I–N — …") are not
   steps and are not counted.

2. EMPTIED STEP (founder ruling 2026-12-21: the check "still passes
   when a step is emptied and its heading kept … It has to go red").
   Presence of a heading is not presence of a step. Spine floor: a
   step whose body carries zero NAMED ELEMENTS is emptied. A named
   element is a bold span that leads a structural unit — a list
   item or paragraph/field lead ("- **…**", "N. **…**", "**…**" at
   a lead, blockquote forms included) — or one of the kit's two
   other standing forms: a template field (a bold span ending in
   ":" inside a blockquote) or a rule sentence (a complete bold
   sentence set off by a colon lead-in, "The rule is absolute:
   **…**"). The Detail pointer line is not an element, and a
   read-back line alone does not rescue a step. Details floor:
   each § carries the four-part skeleton — "What it is.", the
   house-runs part, "At a smaller scale.", "Failure it prevents."
   — and a § missing any part is emptied. (The house-runs part
   stands in two title forms in the kit as landed: "How Harbor
   runs it." and §O's "How the originating house runs it — …";
   either form satisfies the floor.) The floors are structural,
   never prose-policing: a step rewritten in different words with
   its named elements standing passes.

3. DROPPED CHECK / DROPPED ELEMENT (same ruling: "or a check is
   dropped from the list. It has to go red"). The expected sets are
   recorded in tools/kit_check_manifest.json, beside this tool:
   (i) the verification companion's (verification-prompt-v2.md)
   eleven check titles, in order; (ii) each spine step's named
   elements, extracted by the same extraction the emptied floor
   uses, frozen as sets. The leg fails naming the missing item
   when a manifest item is absent from the live files. Scope
   honesty: the manifest freezes today's named elements — a
   future deliberate edit that renames or drops an element or a
   check goes red until the manifest is updated in the same PR.
   That is intended (a dropped check should never pass silently,
   including by us), and updating the manifest is part of any kit
   edit that touches a named element or a check. Additions are
   not policed: a new element or check the manifest does not know
   does not fire the leg.

Classes 1–2 need no manifest and are decidable from the kit
itself; class 3 is decidable only against the recorded sets.
"""
import json
import os
import re
import sys

REQUIRED = ["0"] + [chr(c) for c in range(ord("A"), ord("R") + 1)]
SPINE_NAME = "harbor-bootstrap-kit-v2.md"
DETAILS_NAME = "harbor-bootstrap-kit-v2-details.md"
VERIFICATION_NAME = "verification-prompt-v2.md"
MANIFEST_NAME = "kit_check_manifest.json"


# ------------------------------------------------------------------
# Class 1 — deleted step (presence of the required set in both files)
# ------------------------------------------------------------------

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


# ------------------------------------------------------------------
# Shared extraction — sections and bold spans
# ------------------------------------------------------------------

def _sections(text, prefix):
    """{identifier: body lines} for required headings, in order.

    A section runs from its heading to the next required heading;
    non-step sections in between are absorbed into the preceding
    section's body, which is harmless for presence checks.
    """
    lines = text.splitlines()
    heads = []
    for i, ln in enumerate(lines):
        if ln.startswith(prefix) and " — " in ln:
            ident = ln[len(prefix):].split(" — ")[0].strip()
            if ident in REQUIRED:
                heads.append((ident, i))
    out = {}
    for j, (ident, i) in enumerate(heads):
        end = heads[j + 1][1] if j + 1 < len(heads) else len(lines)
        out[ident] = lines[i:end]
    return out


_BOLD = re.compile(r"\*\*(.+?)\*\*", re.S)
_LIST_MARKER = re.compile(r"([-*+]|\d+\.)\s*")


def _bold_spans(body_lines):
    """Yield (title, kind) for each bold span in a section body.

    The body is first normalized: blockquote markers ("> ") are
    stripped line by line so a span's position is judged on the
    text a reader sees. kind is one of:
      "lead"  — the span leads a structural line: after the quote
                markers and an optional list marker, it is the
                line's first content;
      "field" — a template field: the span ends in ":" and stands
                inside a blockquote;
      "rule"  — a rule sentence: a complete bold sentence (ends
                in ".") set off by a colon lead-in on its line;
      "inline"— anything else (not a named element).
    Titles are whitespace-folded, as a reader sees them.
    """
    stripped = []
    in_quote = []
    for ln in body_lines:
        s = ln
        quote = False
        while s.lstrip().startswith(">"):
            quote = True
            s = s.lstrip()[1:]
            if s.startswith(" "):
                s = s[1:]
        stripped.append(s)
        in_quote.append(quote)
    joined = "\n".join(stripped)
    starts = []
    pos = 0
    for s in stripped:
        starts.append(pos)
        pos += len(s) + 1
    for m in _BOLD.finditer(joined):
        title = " ".join(m.group(1).split())
        # Which line does the span start on, and what precedes it?
        line_idx = max(i for i, st in enumerate(starts) if st <= m.start())
        line_start = starts[line_idx]
        prefix = joined[line_start:m.start()]
        lead = (not prefix.strip()
                or bool(_LIST_MARKER.fullmatch(prefix.strip())))
        if lead:
            kind = "lead"
        elif in_quote[line_idx] and title.endswith(":"):
            kind = "field"
        elif (title.endswith(".")
              and joined[max(line_start, 0):m.start()].rstrip()
              .endswith(":")):
            kind = "rule"
        else:
            kind = "inline"
        yield title, kind


def spine_elements(text):
    """{identifier: [named element titles, in order]} for the spine.

    The same extraction the emptied floor uses; the manifest
    freezes these sets for the dropped-element leg.
    """
    out = {}
    for ident, body in _sections(text, "### Step ").items():
        els = []
        for title, kind in _bold_spans(body[1:]):
            if kind in ("lead", "field", "rule") and title not in els:
                els.append(title)
        out[ident] = els
    return out


# ------------------------------------------------------------------
# Class 2 — emptied step (substance floors)
# ------------------------------------------------------------------

# The details' four-part skeleton. The house-runs part stands in
# two title forms in the kit as landed (see the module docstring);
# either satisfies the floor.
DETAILS_PARTS = ("What it is.", "house-runs", "At a smaller scale.",
                 "Failure it prevents.")
HOUSE_RUNS_FORMS = ("How Harbor runs it.",)


def _details_part_present(titles, part):
    if part == "house-runs":
        return any(t in HOUSE_RUNS_FORMS
                   or t.startswith("How the originating house runs it")
                   for t in titles)
    return part in titles


def details_missing_parts(text):
    """{identifier: [missing skeleton parts]} for the details."""
    out = {}
    for ident, body in _sections(text, "## §").items():
        titles = [t for t, _ in _bold_spans(body[1:])]
        missing = [p for p in DETAILS_PARTS
                   if not _details_part_present(titles, p)]
        if missing:
            out[ident] = missing
    return out


def _part_label(part):
    if part == "house-runs":
        return ("the house-runs part ('How Harbor runs it.' / "
                "'How the originating house runs it.')")
    return f"'{part}'"


def check_floors(spine_path, details_path):
    """Emptied-step errors for one spine/details pair."""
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
    errors = []
    elements = spine_elements(spine_text)
    for ident in REQUIRED:
        if ident in elements and not elements[ident]:
            errors.append(
                f"Step {ident} emptied in the spine ({spine_path}): "
                f"heading present, zero named elements in its body")
    for ident, missing in details_missing_parts(details_text).items():
        for part in missing:
            errors.append(
                f"§{ident} emptied in the details ({details_path}): "
                f"missing {_part_label(part)}")
    return errors


# ------------------------------------------------------------------
# Class 3 — dropped check / dropped element (recorded expected sets)
# ------------------------------------------------------------------

def verification_titles(text):
    """[(number, title)] for the companion's checks, in order.

    The checks live in the prompt block between the two "---"
    lines that follow the "## The prompt" heading; numbered items
    elsewhere in the file (the how-to-use list) are not checks.
    """
    lines = text.splitlines()
    try:
        start = next(i for i, ln in enumerate(lines)
                     if ln.startswith("## The prompt"))
        open_ = next(i for i in range(start, len(lines))
                     if lines[i].strip() == "---")
        close = next(i for i in range(open_ + 1, len(lines))
                     if lines[i].strip() == "---")
    except StopIteration:
        return []
    out = []
    for ln in lines[open_ + 1:close]:
        m = re.match(r"(\d+)\.\s+\*\*(.+?)\*\*", ln)
        if m:
            out.append((int(m.group(1)), " ".join(m.group(2).split())))
    return out


def load_manifest(manifest_path):
    with open(manifest_path, encoding="utf-8") as fh:
        return json.load(fh)


def _manifest_errors(manifest, ver_path, spine_path):
    """Dropped-check / dropped-element errors for one manifest
    against one verification file and one spine."""
    errors = []
    try:
        with open(ver_path, encoding="utf-8") as fh:
            ver_text = fh.read()
    except OSError as e:
        errors.append(
            f"cannot read the verification companion ({ver_path}): {e}")
        ver_text = None
    if ver_text is not None:
        live = {t for _, t in verification_titles(ver_text)}
        for entry in manifest.get("verification_checks", []):
            if entry["title"] not in live:
                errors.append(
                    f"verification check {entry['n']} "
                    f"'{entry['title']}' missing from the "
                    f"verification list ({ver_path})")
    try:
        with open(spine_path, encoding="utf-8") as fh:
            spine_text = fh.read()
    except OSError as e:
        errors.append(f"cannot read the spine ({spine_path}): {e}")
        spine_text = None
    if spine_text is not None:
        live_elements = spine_elements(spine_text)
        for ident, expected in manifest.get("spine_elements",
                                            {}).items():
            live_set = set(live_elements.get(ident, []))
            for title in expected:
                if title not in live_set:
                    errors.append(
                        f"Step {ident} element '{title}' missing "
                        f"from the spine ({spine_path})")
    return errors


def check_manifest(kit_dir, spine_path, manifest_path):
    """Dropped-check / dropped-element errors against the manifest."""
    try:
        manifest = load_manifest(manifest_path)
    except OSError as e:
        return [f"cannot read the kit check manifest "
                f"({manifest_path}): {e}"]
    except ValueError as e:
        return [f"kit check manifest is not valid JSON "
                f"({manifest_path}): {e}"]
    return _manifest_errors(
        manifest, os.path.join(kit_dir, VERIFICATION_NAME), spine_path)


def check_all(kit_dir, manifest_path=None):
    """All three classes for a kit directory; [] is intact."""
    spine_path = os.path.join(kit_dir, SPINE_NAME)
    details_path = os.path.join(kit_dir, DETAILS_NAME)
    if manifest_path is None:
        manifest_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), MANIFEST_NAME)
    errors = check_pair(spine_path, details_path)
    errors += check_floors(spine_path, details_path)
    errors += check_manifest(kit_dir, spine_path, manifest_path)
    return errors


# ------------------------------------------------------------------
# Selftest — every class carries its plant
# ------------------------------------------------------------------

def _fx(fixtures, name):
    return os.path.join(fixtures, name)


def selftest():
    here = os.path.dirname(os.path.abspath(__file__))
    fixtures = os.path.join(here, "fixtures")
    intact_spine = _fx(fixtures, "kit-spine-intact.md")
    intact_details = _fx(fixtures, "kit-details-intact.md")
    missing_spine = _fx(fixtures, "kit-spine-missing-step.md")
    missing_details = _fx(fixtures, "kit-details-missing-step.md")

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

    # Class 2 — emptied step. The floors fixtures carry the full
    # structure in miniature: every step has named elements, every
    # § has the four-part skeleton.
    fl_spine = _fx(fixtures, "kit-spine-elements-intact.md")
    fl_details = _fx(fixtures, "kit-details-skeleton-intact.md")
    okf = check_floors(fl_spine, fl_details)
    assert not okf, f"selftest: floors-intact fixtures failed: {okf}"

    e = check_floors(_fx(fixtures, "kit-spine-emptied-step.md"),
                     fl_details)
    assert e, ("selftest: emptied-step fixture PASSED — a step "
               "emptied to its heading is not being caught")
    assert any("Step K" in x and "emptied" in x for x in e), (
        f"selftest: emptied-step fixture failed without naming "
        f"Step K emptied: {e}")

    g = check_floors(fl_spine,
                     _fx(fixtures, "kit-details-emptied-section.md"))
    assert g, ("selftest: emptied-section fixture PASSED — a § "
               "gutted of a skeleton part is not being caught")
    assert any("§K" in x and "emptied" in x for x in g), (
        f"selftest: emptied-section fixture failed without naming "
        f"§K emptied: {g}")

    # Class 3 — dropped check / dropped element, against the
    # fixture manifest (the fixture kit's own recorded sets).
    fx_manifest = _fx(fixtures, "kit-manifest-fixture.json")
    fx_manifest_data = load_manifest(fx_manifest)
    ver_intact = _fx(fixtures, "kit-verification-intact.md")
    okm = _manifest_errors(fx_manifest_data, ver_intact, fl_spine)
    assert not okm, f"selftest: manifest-intact fixtures failed: {okm}"

    c = _manifest_errors(
        fx_manifest_data,
        _fx(fixtures, "kit-verification-dropped-check.md"), fl_spine)
    assert c, ("selftest: dropped-check fixture PASSED — a check "
               "dropped from the list is not being caught")
    assert any("check 7" in x and "A gate, live." in x for x in c), (
        f"selftest: dropped-check fixture failed without naming "
        f"check 7: {c}")

    el = _manifest_errors(
        fx_manifest_data, ver_intact,
        _fx(fixtures, "kit-spine-dropped-element.md"))
    assert el, ("selftest: dropped-element fixture PASSED — an "
                "element dropped from a step is not being caught")
    assert any("Step K" in x and "Fault suites." in x for x in el), (
        f"selftest: dropped-element fixture failed without naming "
        f"Step K's 'Fault suites.': {el}")

    print(f"selftest OK: intact fixture pair passes; spine-missing "
          f"fixture fails ({'; '.join(s)}); details-missing fixture "
          f"fails ({'; '.join(d)}); emptied-step fixture fails "
          f"({'; '.join(e)}); emptied-section fixture fails "
          f"({'; '.join(g)}); dropped-check fixture fails "
          f"({'; '.join(c)}); dropped-element fixture fails "
          f"({'; '.join(el)})")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    targets = [a for a in argv if not a.startswith("--")]
    kit_dir = targets[0] if targets else "kit-v2"
    spine_path = os.path.join(kit_dir, SPINE_NAME)
    details_path = os.path.join(kit_dir, DETAILS_NAME)
    errors = check_all(kit_dir)
    for e in errors:
        print(f"FAIL kit_check: {e}")
    if errors:
        print(f"kit_check: {len(errors)} structural error(s) in {kit_dir}")
        return 1
    print(f"kit_check: kit intact — all {len(REQUIRED)} identifiers "
          f"(0, A–R) present in both {spine_path} and {details_path}, "
          f"no step emptied, no check or element dropped")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
