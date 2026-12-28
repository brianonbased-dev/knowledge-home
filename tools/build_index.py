#!/usr/bin/env python3
"""Index builder — the generated index of every registered knowledge store.

Usage: python3 tools/build_index.py [--checkout repo=path ...] [--out DIR]
       python3 tools/build_index.py --selftest

Reads registry.yaml plus this repo's stores/ and writes index/manifest.json
and index/knowledge.sqlite (tables: stores, entries, dependencies,
citations, meta). The index is a view, never a source: if it is wrong,
delete it and rebuild (doctrine/compressed-knowledge-spec.md §7).

Coverage rules, per the spec:
- Front-matter entry stores (this repo's stores/*/) are validated with
  tools/validate_entries.py before indexing; an invalid entry fails the
  build loudly and nothing is written.
- Every registered store and listing must declare ``visibility: public``
  or ``visibility: private``; a missing or unknown value refuses the
  build. Public registered section stores may be parsed from an
  operator-supplied checkout. A store marked ``visibility: private``
  is ALWAYS omitted from this public index, even when a checkout
  is supplied: no store row and no entry metadata. The build
  refuses if a private-store entry reaches the manifest by any path.
- Document stores are pointer
  records: location and owner, no entry expansion.
- Registry listings are pointer rows only. A personal-tier store is
  NEVER expanded, even if a checkout of one is offered — its row is the
  pointer and the tier, and nothing else (spec §7, RULES.md rule 4).
- A stores/ directory marked tier: personal fails the build: a personal
  store living in this repo is the rule-4 violation shape.

Stdlib only, like the other tools, so any human or AI can run it.
"""
import json
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate_entries  # the enforcement source for front-matter entries

BUILDER_VERSION = "1.2"
SECTION_STORE_FILES = {"PATTERNS.md", "GOTCHAS.md", "WISDOMS.md"}
HEADING_RE = re.compile(r"^## ([PGW][\w.]*?)\.\s+(.*)$")
ANNOTATION_RE = re.compile(r"_Class:\s*(.+?)_\n", re.S)
CLASS_TOKEN_RE = re.compile(r"^(LOCK|DATE|EXPIRE|NEGATIVE)\b")
BACKTICK_RE = re.compile(r"`([^`]+)`")
CROSSREF_RE = re.compile(r"\b([PGW]\d+)\b")


class BuildError(Exception):
    pass


# ---------- registry parsing (the registry's known shape, loudly) ----------

def parse_registry(text):
    stores, listings = [], []
    section = None
    current = None
    for raw in text.splitlines():
        if raw.startswith("#") or not raw.strip():
            continue
        if raw == "stores:":
            section, current = stores, None
            continue
        if raw == "listings:":
            section, current = listings, None
            continue
        if section is None:
            raise BuildError(f"registry: content before any section: {raw!r}")
        if raw.startswith("  - "):
            current = {}
            section.append(current)
            raw = "    " + raw[4:]
        if raw.startswith("    ") and current is not None and ":" in raw:
            k, v = raw.strip().split(":", 1)
            current[k.strip()] = v.strip().strip('"\'')
            continue
        raise BuildError(f"registry: line outside the known shape: {raw!r}")
    return stores, listings


# ---------- entry collection ----------

def kind_of(entry_id):
    m = re.match(r"^([A-Z])", entry_id or "")
    return m.group(1) if m else None


def fm_entry_row(store_id, tier, repo_label, path, data, body):
    prov = data.get("provenance") or {}
    trig = data.get("trigger") or {}
    conf = data.get("confidence")
    conf_row = None
    if isinstance(conf, dict):
        def num(x, cast):
            try:
                return cast(x)
            except (TypeError, ValueError):
                return None
        conf_row = {"score": num(conf.get("score"), float),
                    "importance": num(conf.get("importance"), int),
                    "level": conf.get("level")}
    citations = sorted(set(BACKTICK_RE.findall(prov.get("ref", ""))) |
                       set(CROSSREF_RE.findall(body)))
    return {
        "store": store_id, "id": data.get("id"), "kind": kind_of(data.get("id", "")),
        "class": data.get("class"), "class_note": None,
        "status": data.get("status"), "tier": tier,
        "provenance": {"type": prov.get("type"), "ref": prov.get("ref"),
                       "date": prov.get("date")},
        "trigger": {"kind": trig.get("kind"), "detail": trig.get("detail")},
        "dependencies": data.get("dependencies") or [],
        "killing_test": bool(data.get("killing_test")),
        "confidence": conf_row,
        "citations": citations,
        "location": {"repo": repo_label, "path": path, "anchor": None},
    }


def collect_fm_store(root, store_id, tier, repo_label, dirpath, rel):
    rows, errors = [], []
    for name in sorted(os.listdir(dirpath)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(dirpath, name)
        with open(path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        if not text.startswith("---"):
            continue
        try:
            data = validate_entries.parse_front_matter(text)
        except ValueError as e:
            errors.append(f"{rel}/{name}: {e}")
            continue
        errs = validate_entries.validate(data)
        if errs:
            errors.extend(f"{rel}/{name}: {e}" for e in errs)
            continue
        body = text.split("\n---", 1)[-1]
        rows.append(fm_entry_row(store_id, tier, repo_label, f"{rel}/{name}", data, body))
    return rows, errors


def store_tier(dirpath):
    readme = os.path.join(dirpath, "README.md")
    if os.path.isfile(readme):
        with open(readme, encoding="utf-8", errors="replace") as fh:
            head = fh.read(2000)
        m = re.search(r"^tier:\s*(\w+)", head, re.M)
        if m:
            return m.group(1).lower()
    return "project"


def moved_to(dirpath):
    """Target of a moved store's pointer README, or None.

    A renamed store leaves a pointer at the old location (RULES.md
    rule 2): a README whose first line is ``moved-to: stores/<name>``.
    """
    readme = os.path.join(dirpath, "README.md")
    if not os.path.isfile(readme):
        return None
    with open(readme, encoding="utf-8", errors="replace") as fh:
        first = fh.readline()
    m = re.match(r"moved-to:\s*(\S*)\s*$", first)
    return m.group(1) if m else None


def check_moved(root, name, dirpath, target):
    """A pointer holds nothing else, and points at a real store."""
    extra = sorted(n for n in os.listdir(dirpath) if n != "README.md")
    if extra:
        raise BuildError(
            f"stores/{name} is marked moved-to but still holds "
            f"{', '.join(extra)}; a pointer holds no entries")
    m = re.fullmatch(r"stores/([A-Za-z0-9._-]+)", target)
    dest = os.path.join(root, "stores", m.group(1)) if m else None
    if (dest is None or m.group(1) in (name, ".", "..")
            or not os.path.isfile(os.path.join(dest, "README.md"))
            or moved_to(dest) is not None):
        raise BuildError(
            f"stores/{name} is marked moved-to '{target}', which is not "
            "a live store in this repo")


def store_visibility(dirpath):
    readme = os.path.join(dirpath, "README.md")
    if os.path.isfile(readme):
        with open(readme, encoding="utf-8", errors="replace") as fh:
            head = fh.read(2000)
        m = re.search(r"^visibility:\s*(\w+)", head, re.M)
        if m:
            return m.group(1).lower()
    return None


ENTRY_START_RE = re.compile(
    r"(?m)^## ([PGW][\w.]*?)\.\s+(.*)$|^\*\*([PGW][\w.]*?)\.\s+(?s:(.*?))\*\*")


def collect_section_store(store_id, tier, repo_label, filepath, rel):
    """Section stores carry entries in two grammars, both measured in the
    section stores: heading entries (`## P1. Title` — PATTERNS, WISDOMS) and
    bold-lead entries (`**G1. Title**` under topic headings — GOTCHAS).
    Each entry closes with its annotation line; fields the annotation
    does not carry stay null."""
    with open(filepath, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    starts = []
    for m in ENTRY_START_RE.finditer(text):
        entry_id = m.group(1) or m.group(3)
        title = (m.group(2) or m.group(4)).strip()
        starts.append((m.start(), entry_id, title))
    rows = []
    for i, (pos, entry_id, title) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else len(text)
        # No cut at topic headings: a trailing entry's annotation can sit
        # below the next topic heading. Annotations stay
        # in entry order, so the first one in the span is the entry's own.
        block = text[pos:end]
        # The annotation line, parsed by its labeled segments — the faces
        # vary in the wild (measured 2026-12-01): class text carries
        # qualifiers ("LOCK, with an embedded NEGATIVE (...)"), the third
        # segment is "Re-check:" or "Kill condition:", and NEGATIVEs carry
        # "Killing test:" / "Killing data:" in place of Provenance.
        cls, class_note, status = None, None, "active"
        prov_ref, recheck, trig_kind, killing = None, None, None, False
        ann = ANNOTATION_RE.search(block + "\n")
        if ann:
            flat = re.sub(r"\s+", " ", ann.group(1))
            segments = [s.strip() for s in flat.split(" · ")]
            class_text = segments[0]
            m = CLASS_TOKEN_RE.match(class_text)
            if m:
                cls = m.group(1)
                class_note = class_text[m.end():].strip(" ,") or None
                if "demoted" in class_text:
                    status = "demoted-guess"
            for seg in segments[1:]:
                label, _, rest = seg.partition(":")
                rest = rest.strip()
                if label == "Provenance":
                    prov_ref = rest
                elif label.startswith("Killing"):
                    killing = True
                elif label == "Kill condition":
                    recheck, trig_kind = rest, "event"
                elif label == "Re-check":
                    recheck = rest
            if cls == "NEGATIVE":
                killing = True
        citations = sorted(set(BACKTICK_RE.findall(prov_ref or "")) |
                           set(CROSSREF_RE.findall(block)))
        anchor = re.sub(r"[^a-z0-9]+", "-", (entry_id + " " + title).lower()).strip("-")
        rows.append({
            "store": store_id, "id": entry_id, "kind": kind_of(entry_id),
            "class": cls, "class_note": class_note, "status": status, "tier": tier,
            "provenance": {"type": "document" if prov_ref else None,
                           "ref": prov_ref, "date": None},
            "trigger": {"kind": trig_kind, "detail": recheck},
            "dependencies": [], "killing_test": killing, "confidence": None,
            "citations": citations,
            "location": {"repo": repo_label, "path": rel, "anchor": anchor},
        })
    return rows


def git_head(path):
    try:
        out = subprocess.run(["git", "-C", path, "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=10)
        if out.stdout.strip():
            return out.stdout.strip()
    except Exception:
        pass
    marker = os.path.join(path, ".source-head")
    if os.path.isfile(marker):
        with open(marker, encoding="utf-8") as fh:
            return fh.read().strip() or None
    return None


def refuse_private_entries(entries, private_store_ids):
    leaked = sorted({e.get("store") for e in entries} & set(private_store_ids))
    if leaked:
        raise BuildError(
            "private-store entry metadata refused for the public index: "
            + ", ".join(leaked))


def require_visibility(records, kind):
    for record in records:
        if record.get("visibility", "").lower() not in {"public", "private"}:
            raise BuildError(
                f"registry {kind} {record.get('id')!r} must declare "
                "visibility: public or visibility: private")


# ---------- the build ----------

def build(root, checkouts):
    """checkouts: {repo_name: local_path}. Returns the manifest dict."""
    with open(os.path.join(root, "registry.yaml"), encoding="utf-8") as fh:
        reg_stores, reg_listings = parse_registry(fh.read())
    require_visibility(reg_stores, "store")
    require_visibility(reg_listings, "listing")
    stores_out, entries_out, errors = [], [], []
    private_store_ids = {s.get("id") for s in reg_stores
                         if s.get("visibility", "").lower() == "private"}

    # This repo's own born-here stores: stores/*/
    stores_dir = os.path.join(root, "stores")
    if os.path.isdir(stores_dir):
        for name in sorted(os.listdir(stores_dir)):
            dirpath = os.path.join(stores_dir, name)
            if not os.path.isdir(dirpath):
                continue
            target = moved_to(dirpath)
            if target is not None:
                check_moved(root, name, dirpath, target)
                continue  # a pointer, not a store: no row
            visibility = store_visibility(dirpath)
            if visibility != "public":
                raise BuildError(
                    f"stores/{name} must declare visibility: public in its "
                    "README.md; private stores are never held in this repo")
            tier = store_tier(dirpath)
            if tier == "personal":
                raise BuildError(
                    f"stores/{name} is marked tier: personal — a personal store "
                    "living in this repo is the RULES.md rule 4 violation shape; "
                    "personal stores are listed by pointer, never held here")
            rows, errs = collect_fm_store(root, name, tier, "this repo",
                                          dirpath, f"stores/{name}")
            errors.extend(errs)
            entries_out.extend(rows)
            stores_out.append({"id": name, "tier": tier, "location": f"stores/{name}",
                               "coverage": "full", "entry_count": len(rows),
                               "source": "this repo"})

    # Registered stores
    for s in reg_stores:
        sid, loc = s.get("id"), s.get("location", "")
        tier = s.get("tier", "project")
        if sid in private_store_ids:
            continue  # omitted entirely: no row, no entry metadata
        if loc.startswith("this repo"):
            stores_out.append({"id": sid, "tier": tier, "location": loc,
                               "coverage": "pointer-only",
                               "entry_count": None,
                               "source": "this repo",
                               "reason": "document store — pointer record per spec §7"})
            continue
        repo_name, _, rel = loc.partition(", ")
        base = SECTION_STORE_FILES.__contains__(os.path.basename(rel))
        checkout = checkouts.get(repo_name)
        if checkout and base:
            fpath = os.path.join(checkout, rel)
            if os.path.isfile(fpath):
                rows = collect_section_store(sid, tier, repo_name, fpath, rel)
                entries_out.extend(rows)
                stores_out.append({"id": sid, "tier": tier, "location": loc,
                                   "coverage": "full", "entry_count": len(rows),
                                   "source": f"checkout {repo_name}@{git_head(checkout)}",
                                   "status_source": "presence in the store file; "
                                   "fields the annotation face does not carry "
                                   "(confidence, dependencies, trigger kind, "
                                   "provenance date) are null"})
                continue
        reason = ("document deposit — not entry-formatted"
                  if not base else "no checkout supplied for the registered repo")
        stores_out.append({"id": sid, "tier": tier, "location": loc,
                           "coverage": "pointer-only", "entry_count": None,
                           "source": None, "reason": reason})

    refuse_private_entries(entries_out, private_store_ids)
    if errors:
        raise BuildError("invalid entries refuse the build:\n" +
                         "\n".join(f"  {e}" for e in errors))

    # Listings: pointer rows only, never expanded (spec §7).
    listings_out = []
    for l in reg_listings:
        if l.get("visibility", "").lower() == "private":
            continue
        listings_out.append({"id": l.get("id"), "tier": l.get("tier"),
                             "pointer": l.get("pointer"), "owner": l.get("owner"),
                             "listed": l.get("listed"), "scope": l.get("scope"),
                             "coverage": "pointer-only"})

    entries_out.sort(key=lambda r: (r["store"], r["id"]))
    stores_out.sort(key=lambda r: r["id"])
    return {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "builder": f"tools/build_index.py {BUILDER_VERSION}",
        "spec": "doctrine/compressed-knowledge-spec.md",
        "stores": stores_out,
        "listings": listings_out,
        "entries": entries_out,
    }


def write_outputs(manifest, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    db_path = os.path.join(out_dir, "knowledge.sqlite")
    if os.path.exists(db_path):
        os.remove(db_path)
    db = sqlite3.connect(db_path)
    db.executescript("""
        CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
        CREATE TABLE stores (id TEXT PRIMARY KEY, tier TEXT, location TEXT,
                             coverage TEXT, entry_count INTEGER, source TEXT);
        CREATE TABLE entries (store TEXT, id TEXT, kind TEXT, class TEXT,
                              status TEXT, tier TEXT, prov_type TEXT,
                              prov_ref TEXT, prov_date TEXT, trig_kind TEXT,
                              trig_detail TEXT, conf_score REAL,
                              conf_importance INTEGER, conf_level TEXT,
                              killing_test INTEGER, path TEXT, anchor TEXT,
                              PRIMARY KEY (store, id));
        CREATE TABLE dependencies (store TEXT, entry_id TEXT, dependency TEXT);
        CREATE TABLE citations (store TEXT, entry_id TEXT, citation TEXT);
    """)
    db.execute("INSERT INTO meta VALUES ('generated_at', ?)", (manifest["generated_at"],))
    db.execute("INSERT INTO meta VALUES ('builder', ?)", (manifest["builder"],))
    for s in manifest["stores"]:
        db.execute("INSERT INTO stores VALUES (?,?,?,?,?,?)",
                   (s["id"], s["tier"], s["location"], s["coverage"],
                    s["entry_count"], s.get("source")))
    for e in manifest["entries"]:
        conf = e["confidence"] or {}
        db.execute("INSERT INTO entries VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                   (e["store"], e["id"], e["kind"], e["class"], e["status"],
                    e["tier"], e["provenance"]["type"], e["provenance"]["ref"],
                    e["provenance"]["date"], e["trigger"]["kind"],
                    e["trigger"]["detail"], conf.get("score"),
                    conf.get("importance"), conf.get("level"),
                    1 if e["killing_test"] else 0,
                    e["location"]["path"], e["location"]["anchor"]))
        for d in e["dependencies"]:
            db.execute("INSERT INTO dependencies VALUES (?,?,?)", (e["store"], e["id"], d))
        for c in e["citations"]:
            db.execute("INSERT INTO citations VALUES (?,?,?)", (e["store"], e["id"], c))
    db.commit()
    db.close()


# ---------- selftest ----------

VALID_ENTRY = """---
id: W.TEST.01
class: LOCK
provenance:
  type: document
  ref: "selftest fixture document"
  date: 2026-12-01
trigger:
  kind: supersede
  detail: "re-read when the fixture document is superseded"
confidence:
  score: 0.9
  importance: 5
  level: experimental
status: active
---

**W.TEST.01**: A fixture wisdom. Impact: the selftest can run.
"""

BROKEN_ENTRY = """---
id: G.TEST.01
class: NEGATIVE
provenance:
  type: document
  ref: "selftest fixture document"
  date: 2026-12-01
trigger:
  kind: dependency
  detail: "reopen if the fixture changes"
confidence:
  score: 0.5
  level: experimental
status: active
---

A NEGATIVE with no killing test — the build must refuse it.
"""

SECTION_FILE = """# PATTERNS — fixture

## P1. A fixture pattern

The pattern's measured claim. (`research/fixture.md`)

_Class: LOCK · Provenance: `research/fixture.md` (10 cases) · Re-check: corpus supersession._
## P2. A second fixture pattern

Another claim.

_Class: LOCK · Provenance: `research/fixture.md` · Re-check: corpus supersession._
"""

GOTCHA_FILE = """# GOTCHAS — fixture

## Fixture topic

**G1. A fixture gotcha** — its shape in one line. Swapping the
fields silently corrupts the calculation. (Fixture case.)

_Class: LOCK · Provenance: fixture document · Re-check: when the fixture format changes._
"""

REGISTRY = """stores:
  - id: fixture-store-1
    visibility: public
    location: example/project, knowledge/PATTERNS.md
    citation_prefix: P
    canonical: true
    owner: fixture
    note: fixture section store.
  - id: private-patterns
    tier: project
    visibility: private
    location: example/project, knowledge/PATTERNS.md
    canonical: true
    owner: fixture
    note: private fixture store, omitted.

listings:
  - id: someones-personal
    tier: personal
    visibility: public
    pointer: their-machine.example/store
    owner: fixture owner
    listed: 2026-12-01
    scope: one fixture personal store, pointer only.
"""


def selftest():
    tmp = tempfile.mkdtemp(prefix="build-index-selftest-")
    root = os.path.join(tmp, "home")
    os.makedirs(os.path.join(root, "stores", "demo"))
    os.makedirs(os.path.join(root, "index"))
    with open(os.path.join(root, "registry.yaml"), "w") as fh:
        fh.write(REGISTRY)
    with open(os.path.join(root, "stores", "demo", "README.md"), "w") as fh:
        fh.write("# demo store\ntier: project\nvisibility: public\n")
    with open(os.path.join(root, "stores", "demo", "w-test.md"), "w") as fh:
        fh.write(VALID_ENTRY)
    project = os.path.join(tmp, "project")
    os.makedirs(os.path.join(project, "knowledge"))
    with open(os.path.join(project, "knowledge", "PATTERNS.md"), "w") as fh:
        fh.write(SECTION_FILE)
    gpath = os.path.join(project, "knowledge", "GOTCHAS.md")
    with open(gpath, "w") as fh:
        fh.write(GOTCHA_FILE)
    grows = collect_section_store("fixture-store-2", "project", "example/project",
                                  gpath, "knowledge/GOTCHAS.md")
    assert len(grows) == 1 and grows[0]["id"] == "G1" and grows[0]["class"] == "LOCK", grows

    manifest = build(root, {"example/project": project})
    ids = {(e["store"], e["id"]) for e in manifest["entries"]}
    assert ("demo", "W.TEST.01") in ids, f"front-matter entry missing: {ids}"
    assert ("fixture-store-1", "P1") in ids and ("fixture-store-1", "P2") in ids, ids
    p1 = next(e for e in manifest["entries"] if e["id"] == "P1")
    assert p1["class"] == "LOCK" and p1["confidence"] is None, p1
    assert p1["provenance"]["date"] is None, "a date the face lacks was invented"
    lst = manifest["listings"]
    assert len(lst) == 1 and lst[0]["tier"] == "personal", lst
    assert not any(e["store"] == "someones-personal" for e in manifest["entries"]), \
        "a personal listing was expanded — rule 4 breach in the builder itself"
    assert not any(s["id"] == "private-patterns" for s in manifest["stores"]), "private store row leaked"
    assert not any(e["store"] == "private-patterns" for e in manifest["entries"])
    # Full-build fault: an entry reaches collection under a private
    # registered store id by another path. Only the build's final guard
    # call can refuse it, so removing that call turns this test red.
    planted = os.path.join(root, "stores", "private-patterns")
    os.makedirs(planted)
    with open(os.path.join(planted, "README.md"), "w") as fh:
        fh.write("# planted store\ntier: project\nvisibility: public\n")
    with open(os.path.join(planted, "w-test.md"), "w") as fh:
        fh.write(VALID_ENTRY)
    try:
        build(root, {"example/project": project})
    except BuildError as e:
        assert "private-store entry metadata refused" in str(e), str(e)
    else:
        raise AssertionError("selftest: planted private entry was ACCEPTED")
    os.remove(os.path.join(planted, "w-test.md"))
    os.remove(os.path.join(planted, "README.md"))
    os.rmdir(planted)

    # Fail closed when visibility is absent.
    with open(os.path.join(root, "registry.yaml"), "w") as fh:
        fh.write(REGISTRY.replace("    visibility: public\n", "", 1))
    try:
        build(root, {"example/project": project})
    except BuildError as e:
        assert "must declare visibility" in str(e), str(e)
    else:
        raise AssertionError("selftest: unmarked store was ACCEPTED")
    # Listing declaration, unknown values, and case.
    head, sep, tail = REGISTRY.rpartition("    visibility: public\n")
    for bad, label in [
            (head + tail, "unmarked listing"),
            (REGISTRY.replace("visibility: public", "visibility: internal", 1),
             "unknown visibility")]:
        with open(os.path.join(root, "registry.yaml"), "w") as fh:
            fh.write(bad)
        try:
            build(root, {"example/project": project})
        except BuildError as e:
            assert "must declare visibility" in str(e), str(e)
        else:
            raise AssertionError(f"selftest: {label} was ACCEPTED")
    with open(os.path.join(root, "registry.yaml"), "w") as fh:
        fh.write(REGISTRY.replace("visibility: public", "visibility: PUBLIC")
                         .replace("visibility: private", "visibility: Private"))
    build(root, {"example/project": project})  # case-insensitive: green
    with open(os.path.join(root, "registry.yaml"), "w") as fh:
        fh.write(REGISTRY)

    # Born-here stores declare too.
    demo_readme = os.path.join(root, "stores", "demo", "README.md")
    with open(demo_readme, "w") as fh:
        fh.write("# demo store\ntier: project\n")
    try:
        build(root, {"example/project": project})
    except BuildError as e:
        assert "must declare visibility: public" in str(e), str(e)
    else:
        raise AssertionError("selftest: unmarked born-here store was ACCEPTED")
    with open(demo_readme, "w") as fh:
        fh.write("# demo store\ntier: project\nvisibility: public\n")

    with open(os.path.join(root, "stores", "demo", "g-test.md"), "w") as fh:
        fh.write(BROKEN_ENTRY)
    try:
        build(root, {"example/project": project})
    except BuildError as e:
        assert "killing test" in str(e), str(e)
    else:
        raise AssertionError("selftest: build ACCEPTED a NEGATIVE with no killing test")
    # A moved store: the pointer adds no row; a pointer that still
    # holds an entry, or points nowhere, refuses the build.
    for label, target, extra, ok in [
            ("clean pointer", "stores/new-name", False, True),
            ("pointer holding a file", "stores/new-name", True, False),
            ("pointer to a missing store", "stores/gone", False, False),
            ("pointer to itself", "stores/old-name", False, False),
            ("pointer to another pointer", "stores/mid-name", False, False)]:
        with tempfile.TemporaryDirectory() as root:
            for n, first in (("new-name", "tier: project\nvisibility: public"),
                             ("old-name", f"moved-to: {target}"),
                             ("mid-name", "moved-to: stores/new-name")):
                os.makedirs(os.path.join(root, "stores", n))
                with open(os.path.join(root, "stores", n, "README.md"),
                          "w", encoding="utf-8") as fh:
                    fh.write(first + "\n")
            if extra:
                with open(os.path.join(root, "stores", "old-name", "e.md"),
                          "w", encoding="utf-8") as fh:
                    fh.write("left behind\n")
            with open(os.path.join(root, "registry.yaml"), "w",
                      encoding="utf-8") as fh:
                fh.write("stores:\nlistings:\n")
            try:
                ids = [x["id"] for x in build(root, {})["stores"]]
                passed = ids == ["new-name"]
            except BuildError:
                passed = False
            assert passed is ok, f"selftest: {label}: passed={passed}"
    print("selftest OK: moved-store pointers checked; fm + public section entries indexed; personal/private "
          "stores omitted/pointer-only; full-build planted private entry and unmarked/unknown declarations RED, clean GREEN; "
          "broken NEGATIVE refused the build")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    checkouts = {}
    out_dir = os.path.join(root, "index")
    args = list(argv)
    while args:
        a = args.pop(0)
        if a == "--checkout" and args:
            repo, _, path = args.pop(0).partition("=")
            checkouts[repo] = path
        elif a == "--out" and args:
            out_dir = args.pop(0)
        else:
            print(f"unknown argument: {a}", file=sys.stderr)
            return 2
    try:
        manifest = build(root, checkouts)
    except BuildError as e:
        print(f"build_index: REFUSED — {e}", file=sys.stderr)
        return 1
    write_outputs(manifest, out_dir)
    full = sum(1 for s in manifest["stores"] if s["coverage"] == "full")
    print(f"build_index: {len(manifest['entries'])} entries across "
          f"{len(manifest['stores'])} stores ({full} fully covered, "
          f"{len(manifest['stores']) - full} pointer-only), "
          f"{len(manifest['listings'])} listings -> "
          f"{os.path.relpath(out_dir, root)}/manifest.json + knowledge.sqlite")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
