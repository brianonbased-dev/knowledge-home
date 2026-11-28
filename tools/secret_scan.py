#!/usr/bin/env python3
"""Secret scan — run on every change before it lands in this repo.

Stdlib-only, so any human or AI can run it:  python3 tools/secret_scan.py [path ...]
With no arguments it scans the current directory tree. Exit 1 on any finding.
Findings print file:line:rule — never the matched value.

A genuine false positive carries the marker  secret-scan: allow  on the same
line, visible in the diff (RULES.md rule 1). There is no other allowlist.

This repo is public. Once a key is pushed, deleting it later doesn't take it
back — the scan is a gate, not a cleanup step.
"""
import os
import re
import sys

ALLOW_MARKER = "secret-scan: allow"

PATTERNS = [
    ("private-key-header", re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY-----")),
    ("github-token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}\b|\bgithub_pat_[A-Za-z0-9_]{22,}\b")),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("stripe-secret", re.compile(r"\b[sr]k_live_[A-Za-z0-9]{16,}\b|\bwhsec_[A-Za-z0-9]{16,}\b")),
    ("openai-anthropic-key", re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_-]{32,}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("bearer-token", re.compile(r"(?i)authorization:\s*bearer\s+[A-Za-z0-9._=-]{16,}")),
]

ASSIGNMENT = re.compile(
    r"""(?i)\b(?:api[_-]?key|client[_-]?secret|access[_-]?token|auth[_-]?token|password|passwd|private[_-]?key)\b\s*[:=]\s*["']([^"']{8,})["']"""
)
PLACEHOLDER_BITS = ("example", "placeholder", "changeme", "your_", "your-", "<", "xxx",
                    "redacted", "dummy", "sample", "${", "env.", "environ")


def scan_file(path):
    findings = []
    try:
        with open(path, "rb") as fh:
            raw = fh.read()
    except OSError:
        return findings
    if b"\x00" in raw[:4096]:
        return findings  # binary; not a text landing surface
    text = raw.decode("utf-8", errors="replace")
    for lineno, line in enumerate(text.splitlines(), 1):
        if ALLOW_MARKER in line:
            continue
        for name, pat in PATTERNS:
            if pat.search(line):
                findings.append((path, lineno, name))
        m = ASSIGNMENT.search(line)
        if m:
            value = m.group(1).lower()
            if not any(bit in value for bit in PLACEHOLDER_BITS):
                findings.append((path, lineno, "generic-secret-assignment"))
    return findings


def iter_files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        elif os.path.isdir(p):
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d != ".git"]
                for f in files:
                    yield os.path.join(root, f)


def selftest():
    import tempfile
    fake = "ghp_" + "A" * 36
    with tempfile.TemporaryDirectory() as d:
        bad = os.path.join(d, "bad.txt")
        good = os.path.join(d, "good.txt")
        with open(bad, "w") as fh:
            fh.write("token = \"" + fake + "\"\n")
        with open(good, "w") as fh:
            fh.write("This file mentions tokens but holds none.\n")
        bad_hits = scan_file(bad)
        good_hits = scan_file(good)
    assert bad_hits, "selftest: planted token was NOT caught"
    assert not good_hits, f"selftest: clean file flagged: {good_hits}"
    print("selftest OK: planted token caught, clean file passed")
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    paths = [a for a in argv if not a.startswith("--")] or ["."]
    findings = []
    for path in iter_files(paths):
        findings.extend(scan_file(path))
    for path, lineno, rule in findings:
        print(f"{path}:{lineno}: {rule}")
    if findings:
        print(f"secret_scan: {len(findings)} finding(s) — landing blocked")
        return 1
    print("secret_scan: clean")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
