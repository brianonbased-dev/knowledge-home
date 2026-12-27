"""starter/small-model.md stays small, and names only things that exist."""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAP = 3000  # characters; a starting point until a real small model runs it


def problems(text):
    out = []
    if len(text) > CAP:
        out.append(f"{len(text)} characters (maximum {CAP})")
    named = set(re.findall(
        r"\b(?:starter|tools|protocol|docs)/[\w./-]*\w|\bAGENTS\.md", text))
    if not named:
        out.append("names no files; the check read nothing")
    out += [f"names a missing file: {p}" for p in sorted(named)
            if not os.path.isfile(os.path.join(ROOT, p))]
    return out


class SmallModelPage(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(ROOT, "starter", "small-model.md"),
                  encoding="utf-8") as fh:
            self.text = fh.read()

    def test_page(self):
        self.assertEqual(problems(self.text), [])

    def test_faults_are_caught(self):
        self.assertTrue(problems(self.text + "x" * CAP))
        self.assertTrue(problems(self.text + "\ntools/not_here.py\n"))
        self.assertTrue(problems("no files at all"))


if __name__ == "__main__":
    unittest.main()
