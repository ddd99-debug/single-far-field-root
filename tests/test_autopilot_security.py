from __future__ import annotations

import unittest
from pathlib import Path
import stat
import tempfile

from automation.codex_runner import CodexRunner, redact, validate_schema, CodexError
from automation.dispatcher import Config, DispatchError, Dispatcher
from automation.task_parser import parse_task, TaskParseError


def config(role="B", login="yuezidd-eng"):
    return Config(
        role=role, repository="ddd99-debug/single-far-field-root", clone_path=Path("/nonexistent"),
        github_login=login, gh_binary="gh", codex_binary="codex", codex_args=["exec"],
        worktree_root=Path("/tmp/worktrees"), state_dir=Path(tempfile.mkdtemp()), event_dir=Path(tempfile.mkdtemp()),
        max_jobs=1, max_repairs=2, max_chain=3, planner_enabled=False, rethlas_enabled=False,
        rethlas_command=["disabled"], profiles={"math_author":"Sol", "math_audit":"Sol", "infra":"Terra", "mechanical":"Luna"}, validations={},
    )


def issue(body, assignee="yuezidd-eng"):
    return {"number": 9, "body": body, "labels": [{"name": "agent:B-author"}], "assignees": [{"login": assignee}]}


class SecurityTests(unittest.TestCase):
    def test_credential_redaction(self):
        text = "Authorization: Bearer abc.def token=secret API_KEY=xyz password: hidden"
        result = redact(text)
        self.assertNotIn("abc.def", result)
        self.assertNotIn("secret", result)
        self.assertNotIn("hidden", result)

    def test_malformed_structured_result_rejected(self):
        schema = {"type": "object", "additionalProperties": False, "required": ["verdict"], "properties": {"verdict": {"type": "string", "enum": ["OK"]}}}
        with self.assertRaises(CodexError):
            validate_schema({"verdict": "NO", "hidden_reasoning": "x"}, schema)

    def test_b_cannot_request_rethlas(self):
        body = """TASK_ID = INFRA-301
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = 0123456789abcdef0123456789abcdef01234567
TARGET_BRANCH = infra/no-rethlas
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = TRUE
ALLOWED_PATHS = automation/**
"""
        task = parse_task(body)
        with self.assertRaisesRegex(DispatchError, "Rethlas"):
            Dispatcher(config())._validate_task_identity(issue(body), task, "B-author")

    def test_b_cannot_escalate_to_root_or_wrong_assignee(self):
        body = """TASK_ID = INFRA-304
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = 0123456789abcdef0123456789abcdef01234567
TARGET_BRANCH = root/forged
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
"""
        task = parse_task(body)
        dispatcher = Dispatcher(config())
        with self.assertRaisesRegex(DispatchError, "branch class"):
            dispatcher._validate_task_identity(issue(body), task, "B-author")
        with self.assertRaisesRegex(DispatchError, "not assigned"):
            dispatcher._validate_task_identity(issue(body, assignee="other"), task, "B-author")

    def test_unapproved_branch_prefix_rejected(self):
        body = """TASK_ID = INFRA-302
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = 0123456789abcdef0123456789abcdef01234567
TARGET_BRANCH = main/injected
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
"""
        with self.assertRaises(TaskParseError):
            parse_task(body)

    def test_model_profile_probe_failure_is_a_checkpoint(self):
        with tempfile.TemporaryDirectory() as temporary:
            binary = Path(temporary) / "codex"
            binary.write_text("#!/usr/bin/env python3\nimport sys\nprint('fake' if sys.argv[1:] == ['--version'] else 'exec')\n", encoding="utf-8")
            binary.chmod(binary.stat().st_mode | stat.S_IXUSR)
            runner = CodexRunner(str(binary), ["exec"], Path(temporary) / "events")
            with self.assertRaisesRegex(CodexError, "model-selection"):
                runner.validate_profile("Sol")

    def test_systemd_unavailable_fallback_is_documented_without_cron(self):
        installer = (Path(__file__).resolve().parents[1] / "automation" / "install_device_b.sh").read_text(encoding="utf-8")
        self.assertIn("systemctl --user", installer)
        self.assertIn("Fallback", installer)
        self.assertNotIn("crontab", installer)

    def test_stale_audit_head_is_rejected_before_runner_execution(self):
        body = """TASK_ID = INFRA-401
DEVICE = A
ACCOUNT = ddd99-debug
BASE_BRANCH = main
BASE_COMMIT = 0123456789abcdef0123456789abcdef01234567
TARGET_BRANCH = audit/stale-head
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = audit/**
PR_NUMBER = 77
PR_HEAD = 1111111111111111111111111111111111111111
"""
        class FakeGitHub:
            def edit_issue_labels(self, *args, **kwargs): pass
            def issue_comment_with_marker(self, *args, **kwargs): return False
            def comment_issue(self, *args, **kwargs): pass
            def pull(self, number): return {"state": "OPEN", "headRefOid": "2" * 40, "baseRefName": "main"}
        dispatcher = Dispatcher(config("A", "ddd99-debug"))
        dispatcher.github = FakeGitHub()
        fixed_issue = {"number": 77, "body": body, "labels": [{"name": "agent:A-audit"}, {"name": "autopilot:queued"}], "assignees": [{"login": "ddd99-debug"}]}
        with self.assertRaisesRegex(DispatchError, "stale"):
            dispatcher._audit(fixed_issue, parse_task(body))


if __name__ == "__main__":
    unittest.main()
