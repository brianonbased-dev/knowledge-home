import contextlib
import hashlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from room import START, check, main
from verifier import canon, digest


def room():
    lines, store, previous = [], {}, START
    for seq, text in enumerate(["one é", "two", "three"], 1):
        blob = canon({"salt": str(seq), "message": {"id": f"m{seq}", "content": text}})
        name = hashlib.sha256(blob).hexdigest()
        store[name] = blob
        event = {"type": "message", "room": "r", "seq": seq, "actor_id": "a",
                 "artifact_sha256": name, "prev_hash": previous}
        if seq == 2:
            event["private"] = True
        previous = event["event_hash"] = digest(event)
        lines.append(canon(event).decode())
    return lines, store


def forge(line, **change):
    event = dict(json.loads(line), **change)
    del event["event_hash"]
    event["event_hash"] = digest(event)
    return canon(event).decode()


class RoomTests(unittest.TestCase):
    def errors(self, lines, store, **known):
        return check(lines, store.get, **known)[0]

    def test_green(self):
        lines, store = room()
        tip = json.loads(lines[-1])["event_hash"]
        self.assertEqual(check(lines, store.get, tip=tip), ([], 1, 0))

    def test_withheld_private_is_named_public_is_red(self):
        lines, store = room()
        names = [json.loads(x)["artifact_sha256"] for x in lines]
        del store[names[1]]
        self.assertEqual(check(lines, store.get), ([], 1, 1))
        del store[names[0]]
        self.assertEqual(self.errors(lines, store), ["line 1: message missing"])

    def test_changes_red(self):
        a, b, c = room()[0]
        store = room()[1]
        for lines, needle in [
            ([a.replace('"a"', '"b"'), b, c], "line 1: bad hash"),
            ([forge(a, actor_id="b"), b, c], "line 2: broken chain"),
            ([a, c], "line 2: broken chain"),
            ([b, c], "line 1: broken chain"),
            ([b, a, c], "line 1: broken chain"),
            ([a, "{", b, c], "line 2: not readable"),
            ([a.replace("{", "{ ", 1), b, c], "line 1: bad hash"),
            ([a, b, forge(c, seq=9)], "line 3: wrong number"),
            ([a, b, forge(c, seq="3")], "line 3: wrong number"),
            ([a, b, forge(c, room="x")], "line 3: another room"),
            ([a, b, forge(c, type="landing")], "line 3: unknown type"),
            ([a, b, forge(c, artifact_sha256="../x")], "line 3: message missing"),
        ]:
            with self.subTest(needle=needle, lines=len(lines)):
                self.assertIn(needle, self.errors(lines, store))

    def test_text_changed_red(self):
        lines, store = room()
        store[json.loads(lines[0])["artifact_sha256"]] += b" "
        self.assertEqual(self.errors(lines, store), ["line 1: message changed"])

    def test_cut_end_needs_a_kept_tip(self):
        lines, store = room()
        tip = json.loads(lines[-1])["event_hash"]
        self.assertEqual(self.errors(lines[:2], store), [])
        self.assertEqual(self.errors(lines[:2], store, tip=tip),
                         ["the end is not the expected one"])

    def test_folder_and_one_file(self):
        lines, store = room()
        tip = json.loads(lines[-1])["event_hash"]

        def run(*args):
            with contextlib.redirect_stdout(io.StringIO()):
                return main([str(a) for a in args])
        with tempfile.TemporaryDirectory() as root:
            root = pathlib.Path(root)
            (root / "artifacts").mkdir()
            for name, blob in store.items():
                (root / "artifacts" / name).write_bytes(blob)
            log = root / "events.ndjson"
            log.write_text("\n".join(lines) + "\n")
            self.assertEqual(run(root), 0)
            self.assertEqual(run(root, "--tip", tip), 0)
            self.assertEqual(run(root, "--tip", START), 1)
            log.write_text("\n".join(lines).replace('"a"', '"b"', 1))
            self.assertEqual(run(root), 1)

            log.write_text("")
            self.assertEqual(run(root), 1, "an empty room is not a green one")

            # A line must not reach a file outside artifacts/.
            outside = root / "outside.txt"
            outside.write_text("x")
            line = forge(lines[0], artifact_sha256="../outside.txt")
            log.write_text(line)
            with contextlib.redirect_stdout(io.StringIO()) as said:
                self.assertEqual(main([str(root)]), 1)
            self.assertIn("message missing", said.getvalue())

            copy = root / "copy.json"
            data = {"format": "house-room/1", "room": "r", "prev_hash": START,
                    "tip": tip, "events": lines,
                    "artifacts": {k: v.decode() for k, v in store.items()}}
            copy.write_text(json.dumps(data))
            self.assertEqual(run(copy), 0)
            self.assertEqual(run(copy, "--tip", START), 1)
            copy.write_text(json.dumps(dict(data, events=lines[:2])))
            self.assertEqual(run(copy), 1)


if __name__ == "__main__":
    unittest.main()
