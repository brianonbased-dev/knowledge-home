#!/usr/bin/env python3
"""Offline check of a room record. Stdlib only; no network.

A room is a House protocol event log whose events are messages. verifier.py
checks one piece of work and its approval; this checks a conversation. Both
use the same chain and the same digest.

    python3 protocol/room.py <folder>      events.ndjson and artifacts/<sha256>
    python3 protocol/room.py <copy.json>   the same room in one file
    python3 protocol/room.py <room> --tip <hash kept elsewhere>

Limits: nothing here proves who wrote a message, because events are not
signed. A log with its newest lines cut off passes unless --tip is given.
"""
import hashlib
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from verifier import canon, digest  # noqa: E402

START = "0" * 64
FORMAT = "house-room/1"
SHA256 = re.compile(r"[0-9a-f]{64}")


def check(lines, artifact, previous=START, tip=None):
    """Return (errors, first line number, withheld private messages)."""
    errors, last, first, withheld = [], None, 0, 0
    start = previous
    for number, line in enumerate(lines, 1):
        def wrong(what):
            errors.append(f"line {number}: {what}")
        try:
            event = json.loads(line)
            if not isinstance(event, dict):
                raise ValueError
        except ValueError:
            wrong("not readable")
            previous = ""
            continue
        body = {k: v for k, v in event.items() if k != "event_hash"}
        if event.get("prev_hash") != previous:
            wrong("broken chain")
        if event.get("event_hash") != digest(body) or canon(event).decode() != line:
            wrong("bad hash")
        if event.get("type") != "message":
            wrong("unknown type")
        seq = event.get("seq")
        if type(seq) is not int or (
                seq != last["seq"] + 1 if last else start == START and seq != 1):
            wrong("wrong number")
            seq = seq if type(seq) is int else 0
        if last and event.get("room") != last["room"]:
            wrong("another room")
        first = first or seq
        last = {"room": event.get("room"), "seq": seq}
        previous = event.get("event_hash")
        name = str(event.get("artifact_sha256"))
        # The name must be a plain hash, never a path.
        text = artifact(name) if SHA256.fullmatch(name) else None
        if text is None:
            if event.get("private") is True:
                withheld += 1
            else:
                wrong("message missing")
        elif hashlib.sha256(text).hexdigest() != name:
            wrong("message changed")
    if tip is not None and tip != previous:
        errors.append("the end is not the expected one")
    return errors, first, withheld


def open_room(place):
    """Return (lines, artifact reader, hash before the first line, own tip)."""
    place = pathlib.Path(place)
    if place.is_dir():
        def read(name):
            path = place / "artifacts" / name
            return path.read_bytes() if path.is_file() else None
        log = (place / "events.ndjson").read_text(encoding="utf-8")
        return [x for x in log.split("\n") if x], read, START, None
    copy = json.loads(place.read_text(encoding="utf-8"))
    if copy.get("format") != FORMAT:
        raise SystemExit(f"not a room copy: {place}")

    def read(name):
        text = copy["artifacts"].get(name)
        return None if text is None else text.encode()
    return copy["events"], read, copy["prev_hash"], copy["tip"]


def main(argv):
    tip = None
    if "--tip" in argv:
        at = argv.index("--tip")
        tip = argv[at + 1]
        argv = argv[:at] + argv[at + 2:]
    lines, read, previous, own_tip = open_room(argv[0])
    if not lines:
        print("nothing to check: the room is empty")
        return 1
    errors, first, withheld = check(lines, read, previous, tip or own_tip)
    print("\n".join(errors) if errors else "GREEN")
    print(f"{len(lines)} messages from number {first}, "
          f"{withheld} private ones without their text")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
