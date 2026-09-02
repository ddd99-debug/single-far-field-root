from __future__ import annotations

import json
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
        self.assertEqual(transition("running", "completed"), "completed")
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
            self.assertEqual(ledger.reserve_counter(key, "repair_cycles", "repair-1", 2), 1)
            self.assertEqual(ledger.commit_counter(key, "repair_cycles", "repair-1"), 1)
            self.assertEqual(
                ledger.committed_counter_value(key, "repair_cycles", "repair-1"),
                1,
            )
            self.assertEqual(
                ledger.pending_counter_reservations("repair_cycles")[0]["phase"],
                "committed",
            )
            self.assertEqual(ledger.finalize_counter(key, "repair_cycles", "repair-1"), 1)
            self.assertEqual(ledger.reserve_counter(key, "repair_cycles", "repair-2", 2), 2)
            self.assertEqual(ledger.commit_counter(key, "repair_cycles", "repair-2"), 2)
            self.assertEqual(ledger.finalize_counter(key, "repair_cycles", "repair-2"), 2)
            with self.assertRaisesRegex(StateError, "maximum bounded counter"):
                ledger.reserve_counter(key, "repair_cycles", "repair-3", 2)
            self.assertEqual(ledger.reserve_counter(key, "chain_count", "chain-1", 1), 1)
            self.assertEqual(ledger.commit_counter(key, "chain_count", "chain-1"), 1)
            self.assertEqual(ledger.finalize_counter(key, "chain_count", "chain-1"), 1)
            with self.assertRaisesRegex(StateError, "maximum bounded counter"):
                ledger.reserve_counter(key, "chain_count", "chain-2", 1)

    def test_adversarial_ledger_fields_fail_closed(self):
        malformed = (
            {"state": "forged"},
            {"state": "queued", "mutations": "not-a-list"},
            {"state": "queued", "mutations": ["duplicate", "duplicate"]},
            {"state": "queued", "repair_cycles": -1},
            {"state": "queued", "chain_count": True},
            {"state": "queued", "head": "not-an-exact-head"},
            {"state": "queued", "authority_override": "owner"},
        )
        with tempfile.TemporaryDirectory() as temporary:
            ledger = JobLedger(Path(temporary), "B")
            key = ledger.key("owner/repo", 3, "INFRA-003", "B-author")
            for record in malformed:
                with self.subTest(record=record):
                    ledger.path.write_text(json.dumps({key: record}), encoding="utf-8")
                    with self.assertRaises(StateError):
                        ledger.get(key)

    def test_complete_cycle_lock_rejects_a_second_dispatcher_process(self):
        with tempfile.TemporaryDirectory() as temporary:
            lock = Path(temporary) / "dispatcher-B.lock"
            probe = "from pathlib import Path; from automation.state_machine import process_lock; import sys\ntry:\n with process_lock(Path(sys.argv[1])): pass\nexcept Exception: raise SystemExit(7)\n"
            with process_lock(lock):
                result = subprocess.run([sys.executable, "-c", probe, str(lock)], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.assertEqual(result.returncode, 7)


if __name__ == "__main__":
    unittest.main()
