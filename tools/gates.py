#!/usr/bin/env python3
"""Canonical local gates for this repository. Stdlib only; no network.

Hosted CI is an adapter and should call this command instead of
maintaining a second definition of the gates.
"""
import pathlib
import subprocess
import tempfile
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
COMMANDS = [
    [sys.executable, "tools/secret_scan.py", "--selftest"],
    [sys.executable, "tools/secret_scan.py", "."],
    [sys.executable, "tools/validate_entries.py", "--selftest"],
    [sys.executable, "tools/validate_entries.py", "stores"],
    [sys.executable, "tools/kit_check.py", "--selftest"],
    # Actual kit, not only fixtures: the secret scan catches leaked
    # keys, but a step deleted from the real kit is breakage, not a
    # leak, and must fail here (founder ruling 2026-12-21).
    [sys.executable, "tools/kit_check.py", "kit-v2"],
    # Family editions: each edition's own content check. It goes red on
    # an emptied entry, a dropped step, a base change since the pin, a
    # base prompt missing a check, a takeover-sounding line, or a broken
    # edition limit (Hermes edition: memory-sized blocks, kept rules).
    [sys.executable, "tools/edition_check.py", "--selftest"],
    [sys.executable, "tools/edition_check.py", "--all"],
    [sys.executable, "tools/build_index.py", "--selftest"],
    # Actual repository build, not only fixtures: an unmarked or
    # invalid real store must fail here. Output goes to a temporary
    # directory in main(), so the gate never rewrites the index.
    [sys.executable, "tools/build_index.py", "--out", "{build_out}"],
    # The guard's fault corpus: each rule red on its planted fault and
    # quiet on the repaired case, including through git's own hook.
    [sys.executable, "-m", "unittest", "discover", "-s", "tools",
     "-p", "test_guard.py"],
    # The page a small local model starts from: short, and no dead names.
    [sys.executable, "-m", "unittest", "discover", "-s", "tools",
     "-p", "test_small_model.py"],
    [sys.executable, "-m", "unittest", "discover", "-s", "protocol",
     "-p", "test_*.py", "-v"],
]


def main():
    with tempfile.TemporaryDirectory(prefix="knowledge-home-gates-") as build_out:
        for template in COMMANDS:
            command = [part.format(build_out=build_out) for part in template]
            print("+", " ".join(command), flush=True)
            result = subprocess.run(command, cwd=ROOT)
            if result.returncode:
                print(f"gates: RED ({command[1]} exited {result.returncode})")
                return result.returncode
    print("gates: GREEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
