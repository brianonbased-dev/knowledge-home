#!/usr/bin/env python3
"""Entry validator — the doctrine's entry requirements, enforced.

Usage: python3 tools/validate_entries.py [file-or-dir ...]
With no arguments it validates every .md file under stores/.
--selftest runs the fixtures: fixtures/valid-entry.md must pass and
fixtures/invalid-entry.md must fail (a NEGATIVE with no killing test).

Front matter is the YAML subset this repo uses: top-level scalars, one level
of nested map, inline [a, b] lists and block lists. Anything outside that
subset is a validation error, loudly — the schema is schemas/entry.schema.json
and this script is its runnable form.

Amendment 2026-12-01 (founder ruling, spec §8 D1 resolved for the uAA2++
side): every entry also carries a confidence map — score in [0, 1],
optional importance in [1, 10], and its rung on the promotion ladder
(experimental | canonical) — enforced below like every other requirement.

Amendment 2026-12-20 (issues #67, #68): two more requirements are
enforced below. Provenance claims a past act — a document, merged
change, ruling, or observation that already happened — so a
provenance date after today is a false claim on its face and fails.
And an entry still carrying the starter templates' REPLACE
placeholder (in its front matter or its body) is an unfilled
template, not knowledge, and fails.
"""
import datetime
import os
import re
import sys

CLASSES = {"LOCK", "DATE", "EXPIRE", "NEGATIVE"}
PROV_TYPES = {"document", "merged-change", "ruling", "observation"}
TRIGGER_KINDS = {"date", "event", "dependency", "supersede"}
STATUSES = {"active", "demoted-guess", "expired", "reopened"}
CONF_LEVELS = {"experimental", "canonical"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# The starter templates' placeholder is the token REPLACE in marker
# form: followed by '.', '-', an em dash, whitespace, or the end of
# the value (REPLACE.W.01, REPLACE-dependency-…, "REPLACE — …").
# Case-sensitive on purpose: the ordinary verb "replace" in prose is
# not a placeholder, and neither is REPLACE( or a backticked mention.
PLACEHOLDER_RE = re.compile(r"REPLACE(?=[\s.\-—]|$)")


def parse_front_matter(text):
    if not text.startswith("---\n"):
        raise ValueError("no front matter (file must start with ---)")
    end = text.find("\n---", 4)
    if end < 0:
        raise ValueError("front matter not closed")
    body = text[4:end]
    data = {}
    current_key = None
    for raw in body.splitlines():
        if not raw.strip():
            continue
        if raw.startswith("  - ") and current_key:
            data.setdefault(current_key, [])
            if not isinstance(data[current_key], list):
                raise ValueError(f"mixed scalar/list at {current_key}")
            data[current_key].append(raw[4:].strip().strip('"\''))
            continue
        if raw.startswith("  ") and current_key:
            sub = raw.strip()
            if ":" not in sub:
                raise ValueError(f"unparseable nested line: {raw!r}")
            k, v = sub.split(":", 1)
            if not isinstance(data.get(current_key), dict):
                data[current_key] = {}
            data[current_key][k.strip()] = v.strip().strip('"\'')
            continue
        if ":" not in raw:
            raise ValueError(f"unparseable line: {raw!r}")
        k, v = raw.split(":", 1)
        current_key = k.strip()
        v = v.strip()
        if v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            data[current_key] = [x.strip().strip('"\'') for x in inner.split(",")] if inner else []
        elif v in ("null", "~", ""):
            data[current_key] = None if v else ""
        else:
            data[current_key] = v.strip('"\'')
    return data


def validate(data):
    errors = []
    for key in ("id", "class", "provenance", "trigger", "status", "confidence"):
        if key not in data or data[key] in (None, ""):
            errors.append(f"missing required field: {key}")
    cls = data.get("class")
    if cls and cls not in CLASSES:
        errors.append(f"class not in {sorted(CLASSES)}: {cls!r}")
    prov = data.get("provenance")
    if isinstance(prov, dict):
        if prov.get("type") not in PROV_TYPES:
            errors.append(f"provenance.type not in {sorted(PROV_TYPES)}: {prov.get('type')!r}")
        if not prov.get("ref"):
            errors.append("provenance.ref is empty")
        prov_date = prov.get("date", "")
        if not DATE_RE.match(prov_date):
            errors.append(f"provenance.date not YYYY-MM-DD: {prov_date!r}")
        else:
            # Provenance claims a past act: the source existed before
            # the entry that stands on it. A date after today is a
            # false claim on its face (#67).
            try:
                parsed = datetime.date.fromisoformat(prov_date)
            except ValueError:
                errors.append(
                    f"provenance.date is not a real calendar date: {prov_date!r}")
            else:
                today = datetime.date.today()
                if parsed > today:
                    errors.append(
                        f"provenance.date is in the future: {prov_date} "
                        f"(today is {today.isoformat()}); provenance claims "
                        "a past act, so its date cannot be after today")
    elif "provenance" in data:
        errors.append("provenance must be a map with type, ref, date")
    trig = data.get("trigger")
    if isinstance(trig, dict):
        if trig.get("kind") not in TRIGGER_KINDS:
            errors.append(f"trigger.kind not in {sorted(TRIGGER_KINDS)}: {trig.get('kind')!r}")
        if not trig.get("detail"):
            errors.append("trigger.detail is empty")
    elif "trigger" in data:
        errors.append("trigger must be a map with kind, detail")
    if data.get("status") and data["status"] not in STATUSES:
        errors.append(f"status not in {sorted(STATUSES)}: {data['status']!r}")
    conf = data.get("confidence")
    if isinstance(conf, dict):
        raw_score = conf.get("score")
        try:
            score = float(raw_score)
            if not 0.0 <= score <= 1.0:
                errors.append(f"confidence.score outside [0, 1]: {raw_score!r}")
        except (TypeError, ValueError):
            errors.append(f"confidence.score not a number in [0, 1]: {raw_score!r}")
        if conf.get("level") not in CONF_LEVELS:
            errors.append(f"confidence.level not in {sorted(CONF_LEVELS)}: {conf.get('level')!r}")
        raw_imp = conf.get("importance")
        if raw_imp not in (None, ""):
            try:
                imp = int(raw_imp)
                if not 1 <= imp <= 10:
                    errors.append(f"confidence.importance outside [1, 10]: {raw_imp!r}")
            except (TypeError, ValueError):
                errors.append(f"confidence.importance not an integer in [1, 10]: {raw_imp!r}")
    elif "confidence" in data and conf not in (None, ""):
        errors.append("confidence must be a map with score, level, and optional importance")
    if cls == "NEGATIVE":
        kt = data.get("killing_test")
        ok = (isinstance(kt, str) and kt.strip()) or (
            isinstance(kt, dict) and kt.get("test") and kt.get("data"))
        if not ok:
            errors.append("NEGATIVE entry must name its killing test and data")
    if cls == "EXPIRE" and isinstance(trig, dict) and trig.get("kind") != "event":
        errors.append("EXPIRE entry's trigger.kind must be event")
    if cls == "DATE" and isinstance(trig, dict) and trig.get("kind") != "date":
        errors.append("DATE entry's trigger.kind must be date")
    return errors


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from _strings(v)
    elif isinstance(value, list):
        for v in value:
            yield from _strings(v)


def placeholder_errors(data, body):
    """An entry still carrying the starter templates' REPLACE
    placeholder was copied and never filled in: it is a template,
    not knowledge (#68). Front-matter values and the body are both
    checked; the marker form is PLACEHOLDER_RE, so ordinary prose
    using the word "replace" is untouched."""
    errors = []
    for key, value in data.items():
        if any(PLACEHOLDER_RE.search(s) for s in _strings(value)):
            errors.append(
                f"starter-template placeholder (REPLACE) left in {key}: "
                "fill in the template or do not land the entry")
    if PLACEHOLDER_RE.search(body):
        errors.append(
            "starter-template placeholder (REPLACE) left in the body: "
            "fill in the template or do not land the entry")
    return errors


def check_file(path):
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        data = parse_front_matter(text)
    except (OSError, ValueError) as e:
        return [str(e)]
    end = text.find("\n---", 4)
    body = text[end + 4:] if end >= 0 else ""
    return validate(data) + placeholder_errors(data, body)


def selftest():
    here = os.path.dirname(os.path.abspath(__file__))
    valid = os.path.join(here, "fixtures", "valid-entry.md")
    invalid = os.path.join(here, "fixtures", "invalid-entry.md")
    v = check_file(valid)
    i = check_file(invalid)
    assert not v, f"selftest: valid fixture failed: {v}"
    assert i, "selftest: invalid fixture PASSED — validator is not enforcing"
    # #67: a provenance date in the future must fail — provenance
    # claims a past act, so no entry stands on a source dated later
    # than today.
    future = os.path.join(here, "fixtures", "future-entry.md")
    f = check_file(future)
    assert f, ("selftest: future-dated fixture PASSED — provenance "
               "dates are not being checked against today")
    # #68: the unedited starter templates must fail — a template
    # copied into a store and never filled in is not knowledge.
    templates = os.path.join(here, os.pardir, "starter", "templates")
    t = {}
    for name in ("entry-DATE.md", "entry-EXPIRE.md",
                 "entry-LOCK.md", "entry-NEGATIVE.md"):
        t[name] = check_file(os.path.join(templates, name))
        assert t[name], (f"selftest: unedited starter template PASSED: "
                         f"starter/templates/{name}")
    print(f"selftest OK: valid fixture passes; invalid fixture fails "
          f"({'; '.join(i)}); future-dated fixture fails "
          f"({'; '.join(f)}); all four starter templates fail "
          f"({'; '.join(f'{n}: {len(e)} error(s)' for n, e in t.items())})")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    targets = [a for a in argv if not a.startswith("--")]
    files = []
    if not targets:
        targets = ["stores"]
    for t in targets:
        if os.path.isfile(t):
            files.append(t)
        elif os.path.isdir(t):
            for root, _dirs, names in os.walk(t):
                files.extend(os.path.join(root, n) for n in names if n.endswith(".md"))
    failed = 0
    checked = 0
    skipped = 0
    for path in sorted(files):
        with open(path, encoding="utf-8", errors="replace") as fh:
            head = fh.read(4)
        if not head.startswith("---"):
            skipped += 1  # not an entry file (e.g. a directory README)
            continue
        checked += 1
        errors = check_file(path)
        if errors:
            failed += 1
            for e in errors:
                print(f"FAIL {path}: {e}")
        else:
            print(f"PASS {path}")
    print(f"validate_entries: {checked} entr{'y' if checked == 1 else 'ies'} checked, {failed} failed")
    if skipped:
        print(f"validate_entries: {skipped} file{'s' if skipped != 1 else ''} skipped "
              "(no front matter — not entry files; if one of them was meant to be "
              "an entry, its front matter is malformed and it was NOT checked)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
