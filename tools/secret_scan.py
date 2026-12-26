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
    ("xai-key", re.compile(r"\bxai-[A-Za-z0-9]{40,}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("bearer-token", re.compile(r"(?i)authorization:\s*bearer\s+[A-Za-z0-9._=-]{16,}")),
]

# The name may carry a prefix or suffix (MY_API_KEY, API_KEY_PROD) and
# may itself be quoted, as in JSON.
SECRET_NAME = (r"(?:api[_-]?key|client[_-]?secret|secret[_-]?key|access[_-]?token|"
               r"auth[_-]?token|password|passwd|private[_-]?key)")
ASSIGNMENT = re.compile(
    r"""(?i)(?<![A-Za-z0-9])""" + SECRET_NAME +
    r"""(?:[_-][A-Za-z0-9]+)*["']?\s*[:=]\s*["']([^"']{8,})["']"""
)
# Unquoted, as in a .env file: upper-case name, the whole line.
ENV_ASSIGNMENT = re.compile(
    r"^\s*(?:export\s+)?(?:[A-Z0-9]+_)*(?:API_KEY|SECRET|SECRET_KEY|TOKEN|"
    r"PASSWORD|PRIVATE_KEY)(?:_[A-Z0-9]+)*=([A-Za-z0-9_./+=-]{16,})\s*$"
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
        m = ASSIGNMENT.search(line) or ENV_ASSIGNMENT.search(line)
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
    # Made-up values, joined at run time so this file holds no key shape.
    body = "Ab3dE5gH7jK9mN1pQ3sT5vW7xY9zA2cD4fG6hJ8k"
    planted = {
        "github": 'token = "' + "ghp" + "_" + "A" * 36 + '"',
        "anthropic": "sk" + "-ant-api03-" + body,
        "openai": "sk" + "-proj-" + body,
        "google": "AI" + "za" + body[:35],
        "xai": "x" + "ai-" + body * 2,
        "plain name": "api" + '_key = "' + body + '"',
        "prefixed name": "MY_API" + '_KEY = "' + body + '"',
        "suffixed name": "API" + '_KEY_PROD = "' + body + '"',
        "json name": '{"api' + '_key": "' + body + '"}',
        "env line": "export GROK_API" + "_KEY=" + body,
    }
    clean = [
        "This file mentions tokens but holds none.",
        'MY_API_KEY = "your_key_here"',
        "GROK_API_KEY=${GROK_API_KEY}",
        "The api_key field is read from the environment.",
    ]
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "case.txt")
        for label, line in planted.items():
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            assert scan_file(path), f"selftest: planted {label} key NOT caught"
        for line in clean:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            assert not scan_file(path), f"selftest: clean line flagged: {line}"
    print("selftest OK: caught " + ", ".join(planted) +
          f"; {len(clean)} clean lines passed")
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
