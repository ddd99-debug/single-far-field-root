"""Focused regression test for the inert smoke-output artifact."""
from __future__ import annotations

from pathlib import Path
import unittest


class SmokeOutputProofTests(unittest.TestCase):
    def test_proof_is_the_expected_harmless_text(self) -> None:
        proof = Path(__file__).with_name("proof.txt")
        self.assertEqual(proof.read_text(encoding="utf-8"), "safe smoke output\n")


if __name__ == "__main__":
    unittest.main()
