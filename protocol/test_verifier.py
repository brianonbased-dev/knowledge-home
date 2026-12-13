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


H = "a" * 40
BASE = [
    {"type": "work", "id": "w1", "head": H, "tree_hash": "b" * 40,
     "author_actor": "actor-a", "author_role": "builder",
     "owner_actor": "owner-1", "spec_refs": ["spec/1"],
     "sequence": "after w0"},
    {"type": "handoff", "work_id": "w1", "from_actor": "actor-a",
     "to_role": "second-seat", "inputs": ["objects/" + H],
     "done_test": "gates green, plants red"},
    {"type": "proof", "head": H, "check_id": "gate", "result": "red_fault",
     "command": "gates", "artifact_sha256": "1" * 64},
    {"type": "proof", "head": H, "check_id": "gate", "result": "green_clean",
     "command": "gates", "artifact_sha256": "2" * 64},
    {"type": "review", "head": H, "reviewer_actor": "actor-b",
     "reviewer_role": "second-seat", "verdict": "CLEAR",
     "evidence_refs": ["artifacts/" + "3" * 64]},
    {"type": "owner_approval", "head": H, "owner": "owner-1",
     "signature_ref": "sig/w1.asc"},
    {"type": "landing", "head": H, "landed_tree_hash": "c" * 40,
     "verifier_artifact_sha256": "4" * 64},
]


class VerifierTests(unittest.TestCase):
    def red(self, events, needle=""):
        errors = verify(chain(events))
        self.assertTrue(errors, "accepted bad chain")
        if needle:
            self.assertTrue(any(needle in e for e in errors), errors)

    def test_green(self):
        self.assertEqual(verify(chain(BASE)), [])

    def test_faults_then_clear_green(self):
        e = copy.deepcopy(BASE)
        e.insert(4, dict(e[4], verdict="FAULTS"))
        self.assertEqual(verify(chain(e)), [])

    def test_author_review_red(self):
        e = copy.deepcopy(BASE); e[4]["reviewer_actor"] = "actor-a"
        self.red(e, "author")

    def test_missing_fault_red(self):
        self.red(BASE[:2] + BASE[3:], "red_fault")

    def test_head_mismatch_red(self):
        e = copy.deepcopy(BASE); e[4]["head"] = "d" * 40
        self.red(e, "CLEAR")

    def test_broken_chain_red(self):
        e = chain(BASE); e[3]["result"] = "tampered"
        self.assertTrue(verify(e))

    def test_schema_incomplete_red(self):
        for i, field in [(0, "tree_hash"), (0, "spec_refs"), (0, "sequence"),
                         (0, "owner_actor"), (1, "done_test"), (2, "command"),
                         (2, "check_id"), (2, "artifact_sha256"),
                         (4, "evidence_refs"), (5, "signature_ref"),
                         (6, "landed_tree_hash")]:
            e = copy.deepcopy(BASE); del e[i][field]
            self.red(e, field)

    def test_empty_evidence_red(self):
        e = copy.deepcopy(BASE); e[4]["evidence_refs"] = []
        self.red(e, "evidence_refs")

    def test_clear_then_faults_red(self):
        e = copy.deepcopy(BASE)
        e.insert(5, dict(e[4], verdict="FAULTS"))
        self.red(e, "FAULTS")

    def test_approval_and_landing_before_proof_review_red(self):
        self.red([BASE[0], BASE[5], BASE[6]] + BASE[1:5], "sequence")
        self.red(BASE[:4] + [BASE[5], BASE[4], BASE[6]], "sequence")
        self.red(BASE[:5] + [BASE[6], BASE[5]], "sequence")

    def test_wrong_roles_and_owner_red(self):
        e = copy.deepcopy(BASE); e[4]["reviewer_role"] = "builder"
        self.red(e, "second-seat")
        e = copy.deepcopy(BASE); e[0]["author_role"] = "owner"
        self.red(e, "builder")
        e = copy.deepcopy(BASE); e[5]["owner"] = "someone-else"
        self.red(e, "owner")
        e = copy.deepcopy(BASE); e[1]["to_role"] = "builder"
        self.red(e, "handoff")

    def test_unknown_type_red(self):
        self.red(BASE + [{"type": "note"}], "unknown")


if __name__ == "__main__":
    unittest.main()
