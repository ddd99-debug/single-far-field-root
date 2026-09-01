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

    def test_math_author_can_write_only_its_fresh_declared_tree(self):
        body = BODY.replace("TASK_ID = INFRA-123", "TASK_ID = MATH-123").replace("TARGET_BRANCH = infra/task-parser", "TARGET_BRANCH = author/math-123").replace("ALLOWED_PATHS = automation/**,tests/test_autopilot_*.py", "ALLOWED_PATHS = research/MATH-123/**") + """TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-123
ROOT_GATE_ISSUE = 88
ROOT_GATE_MARKER = <!-- sff-autopilot:root-authorize:88:MATH-123:0123456789abcdef0123456789abcdef01234567 -->
"""
        task = parse_task(body)
        ensure_changed_paths(["research/MATH-123/RESULT.md"], task, "B-author")
        with self.assertRaises(TaskParseError):
            ensure_changed_paths(["research/MATH-122/RESULT.md"], task, "B-author")
        with self.assertRaises(TaskParseError):
            ensure_changed_paths(["control/workflow.json"], task, "B-author")

    def test_math_proposal_requires_root_authorization_before_execution(self):
        body = BODY.replace("TASK_ID = INFRA-123", "TASK_ID = MATH-124").replace("TARGET_BRANCH = infra/task-parser", "TARGET_BRANCH = author/math-124").replace("ALLOWED_PATHS = automation/**,tests/test_autopilot_*.py", "ALLOWED_PATHS = research/MATH-124/**") + """TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-124
"""
        with self.assertRaisesRegex(TaskParseError, "root-gate"):
            parse_task(body)
        proposal = parse_task(body + "PROPOSAL = TRUE\n")
        self.assertEqual(proposal.task_kind, "MATHEMATICAL")

    def test_math_allowlist_cannot_mix_another_path(self):
        body = BODY.replace("TASK_ID = INFRA-123", "TASK_ID = MATH-125").replace("TARGET_BRANCH = infra/task-parser", "TARGET_BRANCH = author/math-125").replace("ALLOWED_PATHS = automation/**,tests/test_autopilot_*.py", "ALLOWED_PATHS = research/MATH-125/**,automation/**") + """TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-125
ROOT_GATE_ISSUE = 88
ROOT_GATE_MARKER = <!-- sff-autopilot:root-authorize:88:MATH-125:0123456789abcdef0123456789abcdef01234567 -->
"""
        with self.assertRaisesRegex(TaskParseError, "exactly"):
            parse_task(body)


if __name__ == "__main__":
    unittest.main()
