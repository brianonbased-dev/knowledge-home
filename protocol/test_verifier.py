import copy
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from verifier import digest, verify


def chain(events):
    previous = "0" * 64
    output = []
    for event in events:
        event = dict(event, prev_hash=previous)
        event["event_hash"] = digest(event)
        previous = event["event_hash"]
        output.append(event)
    return output


BASE = [
    {"type": "work", "id": "w1", "head": "abc", "author_actor": "actor-a",
     "author_role": "builder"},
    {"type": "proof", "head": "abc", "check_id": "gate",
     "result": "red_fault", "artifact_sha256": "1"},
    {"type": "proof", "head": "abc", "check_id": "gate",
     "result": "green_clean", "artifact_sha256": "2"},
    {"type": "review", "head": "abc", "reviewer_actor": "actor-b",
     "reviewer_role": "second-seat", "verdict": "CLEAR"},
    {"type": "owner_approval", "head": "abc", "owner": "owner",
     "signature_ref": "sig/w1.asc"},
]


class VerifierTests(unittest.TestCase):
    def test_green(self):
        self.assertEqual(verify(chain(BASE)), [])

    def test_author_review_red_even_under_second_seat_role(self):
        events = copy.deepcopy(BASE)
        events[3]["reviewer_actor"] = "actor-a"
        self.assertTrue(any("author" in e for e in verify(chain(events))))

    def test_missing_fault_red(self):
        self.assertTrue(any("red_fault" in e
                            for e in verify(chain(BASE[0:1] + BASE[2:]))))

    def test_head_mismatch_red(self):
        events = copy.deepcopy(BASE)
        events[3]["head"] = "other"
        self.assertTrue(any("CLEAR" in e for e in verify(chain(events))))

    def test_broken_chain_red(self):
        events = chain(BASE)
        events[2]["result"] = "tampered"
        self.assertTrue(verify(events))


if __name__ == "__main__":
    unittest.main()
