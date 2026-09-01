from __future__ import annotations

import tempfile
import subprocess
import sys
import unittest
from pathlib import Path

from automation.state_machine import JobLedger, StateError, process_lock, transition


class StateMachineTests(unittest.TestCase):
    def test_valid_and_invalid_transitions(self):
        self.assertEqual(transition("queued", "claimed"), "claimed")
        self.assertEqual(transition("running", "repair"), "repair")
        self.assertEqual(transition("running", "merge-ready"), "merge-ready")
        with self.assertRaises(StateError):
            transition("queued", "merge-ready")

    def test_crash_recovery_mutation_marker_is_idempotent(self):
        with tempfile.TemporaryDirectory() as temporary:
            ledger = JobLedger(Path(temporary), "B")
            key = ledger.key("owner/repo", 1, "INFRA-001", "B-author")
            self.assertTrue(ledger.mark_mutation(key, "claim"))
            self.assertFalse(ledger.mark_mutation(key, "claim"))
            self.assertEqual(ledger.get(key).state, "queued")

    def test_repair_and_chain_bounds_fail_closed(self):
        with tempfile.TemporaryDirectory() as temporary:
            ledger = JobLedger(Path(temporary), "A")
            key = ledger.key("owner/repo", 2, "MATH-001", "A-audit", "a" * 40)
            self.assertEqual(ledger.bump_repair(key, 2), 1)
            self.assertEqual(ledger.bump_repair(key, 2), 2)
            with self.assertRaisesRegex(StateError, "maximum repair"):
                ledger.bump_repair(key, 2)
            self.assertEqual(ledger.bump_chain(key, 1), 1)
            with self.assertRaisesRegex(StateError, "human checkpoint"):
                ledger.bump_chain(key, 1)

    def test_complete_cycle_lock_rejects_a_second_dispatcher_process(self):
        with tempfile.TemporaryDirectory() as temporary:
            lock = Path(temporary) / "dispatcher-B.lock"
            probe = "from pathlib import Path; from automation.state_machine import process_lock; import sys\ntry:\n with process_lock(Path(sys.argv[1])): pass\nexcept Exception: raise SystemExit(7)\n"
            with process_lock(lock):
                result = subprocess.run([sys.executable, "-c", probe, str(lock)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.assertEqual(result.returncode, 7)


if __name__ == "__main__":
    unittest.main()
