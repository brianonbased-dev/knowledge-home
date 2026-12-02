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
"""
import os
import re
import sys

CLASSES = {"LOCK", "DATE", "EXPIRE", "NEGATIVE"}
PROV_TYPES = {"document", "merged-change", "ruling", "observation"}
TRIGGER_KINDS = {"date", "event", "dependency", "supersede"}
STATUSES = {"active", "demoted-guess", "expired", "reopened"}
CONF_LEVELS = {"experimental", "canonical"}
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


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
        if not DATE_RE.match(prov.get("date", "")):
            errors.append(f"provenance.date not YYYY-MM-DD: {prov.get('date')!r}")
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


def check_file(path):
    try:
        with open(path, encoding="utf-8") as fh:
            data = parse_front_matter(fh.read())
    except (OSError, ValueError) as e:
        return [str(e)]
    return validate(data)


def selftest():
    here = os.path.dirname(os.path.abspath(__file__))
    valid = os.path.join(here, "fixtures", "valid-entry.md")
    invalid = os.path.join(here, "fixtures", "invalid-entry.md")
    v = check_file(valid)
    i = check_file(invalid)
    assert not v, f"selftest: valid fixture failed: {v}"
    assert i, "selftest: invalid fixture PASSED — validator is not enforcing"
    print(f"selftest OK: valid fixture passes; invalid fixture fails ({'; '.join(i)})")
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
