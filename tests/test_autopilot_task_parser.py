from __future__ import annotations

import unittest

from automation.task_parser import TaskParseError, ensure_changed_paths, parse_task


BODY = """TASK_ID = INFRA-123
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = 0123456789abcdef0123456789abcdef01234567
TARGET_BRANCH = infra/task-parser
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**,tests/test_autopilot_*.py
FORBIDDEN_PATHS = automation/private/**
VALIDATIONS = unit,policy
"""


class TaskParserTests(unittest.TestCase):
    def test_valid_task_and_allowlist(self):
        task = parse_task(BODY)
        self.assertEqual(task.branch_class, "infra")
        ensure_changed_paths(["automation/dispatcher.py", "tests/test_autopilot_task_parser.py"], task)

    def test_protected_path_is_never_allowed(self):
        task = parse_task(BODY.replace("ALLOWED_PATHS = automation/**,tests/test_autopilot_*.py", "ALLOWED_PATHS = control/**"))
        with self.assertRaises(TaskParseError):
            ensure_changed_paths(["control/workflow.json"], task)

    def test_shell_text_is_inert_data(self):
        body = BODY + "\nCOMMENT = $(touch pwned); `whoami`; && evil\n"
        task = parse_task(body)
        self.assertIn("$(touch pwned)", task.raw["COMMENT"])

    def test_duplicate_metadata_rejected(self):
        with self.assertRaisesRegex(TaskParseError, "duplicate"):
            parse_task(BODY + "TASK_ID = OTHER-123\n")

    def test_path_traversal_rejected(self):
        with self.assertRaisesRegex(TaskParseError, "unsafe"):
            parse_task(BODY.replace("automation/**,tests/test_autopilot_*.py", "../outside/**"))

    def test_direct_main_rejected(self):
        with self.assertRaisesRegex(TaskParseError, "invalid"):
            parse_task(BODY.replace("infra/task-parser", "main"))

    def test_partial_fixed_pr_metadata_rejected(self):
        with self.assertRaisesRegex(TaskParseError, "together"):
            parse_task(BODY + "PR_NUMBER = 42\n")


if __name__ == "__main__":
    unittest.main()
