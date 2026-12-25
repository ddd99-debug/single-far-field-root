import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from replay.core import CASE, replay, validate


class ReplayTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CASE.read_bytes())

    def reject(self, reason):
        with self.assertRaisesRegex(ValueError, reason):
            validate(self.data)

    def test_original(self):
        self.assertEqual(replay().splitlines(), CASE.with_suffix(".txt").read_text().splitlines())

    def test_bytes(self):
        self.data["staged"] = "0"*64
        self.reject("input bytes")

    def test_correct_digest_wrong_scope(self):
        self.data["scope_disposition"] = "accept"
        self.reject("wrong scope")

    def test_stale(self):
        self.data["reviews"][-1][2] = self.data["submitted"]
        self.reject("stale review")

    def test_duplicate(self):
        self.data["events"].append(self.data["events"][0])
        self.reject("duplicate event")

    def test_missing_role(self):
        self.data["reviews"].pop(4)
        self.reject("review coverage")

    def test_clock(self):
        self.data["events"][4][1] = "2026-10-01T20:00:00Z"
        self.reject("chronology")

    def test_missing_dependency(self):
        self.data["antecedents"].pop()
        self.reject("delivery coverage")

    def test_wrong_patch_base(self):
        self.data["revision_input"] = self.data["fixed"]
        self.reject("revision base")

    def test_unrelated_line(self):
        self.data["finding"]["at_line"] = 1200
        self.reject("outside patch")

    def test_wrong_first_report(self):
        self.data["finding"]["reports"]["section"] = self.data["reviews"][1][3]
        self.reject("finding reports")

    def test_unconstrained_digest_at_cli(self):
        # Shape checks alone cannot tell whether an opaque digest is authentic.
        self.data["finding"]["line_sha256"] = "a"*64
        validate(self.data)
        with tempfile.TemporaryDirectory() as work:
            path = Path(work, "changed.json")
            path.write_text(json.dumps(self.data))
            p = subprocess.run([sys.executable, "-B", "-m", "replay", "case", "c093", "--input", str(path)],
                               cwd=CASE.parents[1], capture_output=True)
            self.assertEqual(p.returncode, 1)
            self.assertIn(b"fingerprint", p.stderr)
