#!/usr/bin/env python3
"""Canonical local gates for this repository. Stdlib only; no network.

Hosted CI is an adapter and should call this command instead of
maintaining a second definition of the gates.
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
COMMANDS = [
    [sys.executable, "tools/secret_scan.py", "."],
    [sys.executable, "tools/validate_entries.py", "--selftest"],
    [sys.executable, "tools/validate_entries.py", "stores"],
    [sys.executable, "tools/build_index.py", "--selftest"],
    [sys.executable, "-m", "unittest", "discover", "-s", "protocol",
     "-p", "test_*.py", "-v"],
]


def main():
    for command in COMMANDS:
        print("+", " ".join(command), flush=True)
        result = subprocess.run(command, cwd=ROOT)
        if result.returncode:
            print(f"gates: RED ({command[1]} exited {result.returncode})")
            return result.returncode
    print("gates: GREEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
