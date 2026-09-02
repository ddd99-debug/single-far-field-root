from __future__ import annotations

import unittest
import os
from pathlib import Path
import stat
import sys
import tempfile

from automation.codex_runner import CodexRunner, Profile, redact, validate_schema, CodexError
from automation.dispatcher import Config, DispatchError, Dispatcher, _completion_marker
from automation.github_cli import GitHubCLI, GitHubError
from automation.task_parser import parse_task, TaskParseError


def fake_python_executable(root: Path, name: str, source: str) -> Path:
    script = root / (name + ".py")
    script.write_text(source, encoding="utf-8")
    if os.name == "nt":
        binary = root / (name + ".cmd")
        binary.write_text('@"{}" "%~dp0{}.py" %*\r\n'.format(sys.executable, name), encoding="utf-8")
    else:
        binary = root / name
        binary.write_text(source, encoding="utf-8")
        binary.chmod(binary.stat().st_mode | stat.S_IXUSR)
    return binary


def config(role="B", login="yuezidd-eng"):
    profiles = {
        "math_author": Profile("math_author", "Sol", ("exec", "Sol"), ("probe", "Sol"), "workspace-write", False, False),
        "math_planner": Profile("math_planner", "Sol-planner", ("exec", "Sol-planner"), ("probe", "Sol-planner"), "read-only", False, False),
        "math_audit": Profile("math_audit", "Sol-audit", ("exec", "Sol-audit"), ("probe", "Sol-audit"), "read-only", False, False),
        "infra": Profile("infra", "Terra", ("exec", "Terra"), ("probe", "Terra"), "workspace-write", False, False),
        "mechanical": Profile("mechanical", "Luna", ("exec", "Luna"), ("probe", "Luna"), "workspace-write", False, False),
    }
    return Config(
        role=role, repository="ddd99-debug/single-far-field-root", clone_path=Path("/nonexistent"),
        github_login=login, gh_binary="gh", codex_binary="codex",
        worktree_root=Path("/tmp/worktrees"), state_dir=Path(tempfile.mkdtemp()), event_dir=Path(tempfile.mkdtemp()),
        max_jobs=1, max_repairs=2, max_chain=3, planner_enabled=False, rethlas_enabled=False,
        rethlas_command=["disabled"], profiles=profiles, validations={}, required_checks={"MATHEMATICAL": ("Validate research PR policy",), "INFRASTRUCTURE": ("Validate research PR policy", "test")},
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

    def test_rethlas_hook_is_a_hard_checkpoint(self):
        with self.assertRaisesRegex(DispatchError, "never executes Rethlas"):
            Dispatcher(config("A", "ddd99-debug"))._rethlas({}, parse_task("""TASK_ID = RETHLAS-301
DEVICE = A
ACCOUNT = ddd99-debug
BASE_BRANCH = main
BASE_COMMIT = 0123456789abcdef0123456789abcdef01234567
TARGET_BRANCH = rethlas/checkpoint
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = TRUE
ALLOWED_PATHS = certs/**
"""))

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
            binary = fake_python_executable(
                Path(temporary), "codex",
                "#!/usr/bin/env python3\nimport sys\nprint('codex-cli 0.144.0' if sys.argv[1:] == ['--version'] else 'exec --model --output-schema --output-last-message')\n",
            )
            profile = Profile("math_author", "Sol", ("exec",), ("probe",), "workspace-write", False, False)
            runner = CodexRunner(str(binary), {"math_author": profile}, Path(temporary) / "events")
            with self.assertRaisesRegex(CodexError, "does not select"):
                runner.validate_profile("math_author")

    def test_systemd_unavailable_fallback_is_documented_without_cron(self):
        installer = (Path(__file__).resolve().parents[1] / "automation" / "install_device_b.sh").read_text(encoding="utf-8")
        self.assertIn("systemctl --user", installer)
        self.assertIn("Fallback", installer)
        self.assertNotIn("crontab", installer)

    def test_profiles_are_distinctly_invoked_and_token_environment_is_sanitized(self):
        with tempfile.TemporaryDirectory() as temporary:
            log = Path(temporary) / "log"
            binary = fake_python_executable(Path(temporary), "codex", """#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
Path(os.environ['PROFILE_LOG']).write_text((Path(os.environ['PROFILE_LOG']).read_text() if Path(os.environ['PROFILE_LOG']).exists() else '') + ' '.join(sys.argv[1:]) + '\\n')
if sys.argv[1] == '--version': print('codex-cli 0.144.0')
elif sys.argv[1] == '--help' or sys.argv[1:3] == ['exec', '--help']: print('exec --model --config <key=value> --sandbox --output-schema --output-last-message')
elif sys.argv[1] == 'exec':
 payload = {'verdict':'SUCCESS','summary':str(os.getenv('GITHUB_TOKEN')),'commit_message':'x','tests':[],'pr_title':'x','pr_body':'x'}
 if '--output-schema' in sys.argv:
  schema = json.loads(Path(sys.argv[sys.argv.index('--output-schema') + 1]).read_text())
  if schema['required'] == ['verdict']: payload = {'verdict':'DRY_RUN_OK'}
  Path(sys.argv[sys.argv.index('--output-last-message') + 1]).write_text(json.dumps(payload))
 else: print(json.dumps(payload))
else: raise SystemExit(2)
""")
            profiles = {
                "infra": Profile("infra", "Terra", ("exec", "--model", "Terra", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write"), ("exec", "--model", "Terra", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write"), "workspace-write", False, False),
                "math_author": Profile("math_author", "gpt-5.6-sol", ("exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write"), ("exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write"), "workspace-write", False, False),
            }
            prior = os.environ.copy(); os.environ.update({"PROFILE_LOG": str(log), "GITHUB_TOKEN": "ghp_abcdefghijklmnopqrstuvwxyz123456"})
            try:
                runner = CodexRunner(str(binary), profiles, Path(temporary) / "events")
                schema = {"type":"object", "additionalProperties":False, "required":["verdict","summary","commit_message","tests","pr_title","pr_body"], "properties":{"verdict":{"type":"string","enum":["SUCCESS"]},"summary":{"type":"string"},"commit_message":{"type":"string"},"tests":{"type":"array"},"pr_title":{"type":"string"},"pr_body":{"type":"string"}}}
                result = runner.run("task", schema, "infra", "profile-test")
            finally:
                os.environ.clear(); os.environ.update(prior)
            self.assertEqual(result["summary"], "None")
            self.assertIn("exec --model Terra", log.read_text(encoding="utf-8"))
            self.assertNotIn("ghp_", (Path(temporary) / "events" / "profile-test.json").read_text(encoding="utf-8"))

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
        with self.assertRaisesRegex(DispatchError, "hash-bound"):
            dispatcher._audit(fixed_issue, parse_task(body))

    def test_author_audit_repair_reaudit_contract_chain(self):
        original_body = """TASK_ID = MATH-501
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = 0123456789abcdef0123456789abcdef01234567
TARGET_BRANCH = author/math-501
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = research/MATH-501/**
FORBIDDEN_PATHS = research/OLDER/**
VALIDATIONS = math_check
TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-501
ROOT_GATE_ISSUE = 61
ROOT_GATE_MARKER = <!-- sff-autopilot:root-authorize:v1:61:MATH-501 -->
EXPECTED_PR_AUTHOR = yuezidd-eng
"""
        class FakeGitHub:
            def __init__(self, source):
                self.created = []; self.source = source; self.records = {source["number"]: source}; self.reviews = []; self.comments = {}; self.pr = None
            def issue_with_marker(self, marker): return bool(self.issues_with_marker(marker))
            def issues_with_marker(self, marker): return [item for item in self.records.values() if marker in str(item.get("body", ""))]
            def create_issue(self, title, body, assignee, labels):
                number = 600 + len(self.created)
                creator = "ddd99-debug" if "agent:B-repair" in labels else "yuezidd-eng"
                record = {"number": number, "title": title, "body": body, "author": {"login": creator}, "assignees": [{"login": assignee}], "labels": [{"name": label} for label in labels], "state": "OPEN"}
                self.created.append((title, body)); self.records[number] = record
                return {"url": "https://example.invalid/issues/{}".format(number), "number": number}
            def issue(self, number):
                return self.records[number]
            def issue_comments(self, number): return self.comments.get(number, [])
            def pull(self, number):
                if self.pr is None or self.pr["number"] != number: raise GitHubError("fixture PR absent")
                return self.pr
            def pull_reviews(self, _number): return self.reviews
        source = {"number": 501, "body": original_body, "author": {"login": "ddd99-debug"}}
        dispatcher = Dispatcher(config("A", "ddd99-debug"))
        fake = FakeGitHub(source); dispatcher.github = fake
        task = parse_task(original_body)
        authorization, authorization_sha = dispatcher._root_authorization_payload(
            61, original_body, task,
        )
        fake.comments[61] = [{
            "user": {"login": "ddd99-debug"},
            "body": dispatcher._root_authorization_comment(
                task.root_gate_marker or "", 61, task,
                authorization, authorization_sha,
            ),
        }]
        pr = {"number": 99, "headRefOid": "b" * 40, "headRefName": "author/math-501", "baseRefName": "main", "isDraft": False, "state": "OPEN", "author": {"login": "yuezidd-eng"}, "headRepository": {"nameWithOwner": "ddd99-debug/single-far-field-root"}}
        fake.pr = pr
        dispatcher._create_audit_issue(task, pr, source)
        audit = parse_task(fake.created[0][1])
        restored, payload = dispatcher._read_root_contract(audit)
        self.assertEqual(restored.allowed_paths, task.allowed_paths)
        self.assertEqual(restored.validation_names, ("math_check",))
        findings = [{"path": "research/MATH-501/RESULT.md", "line": 1, "requirement": "repair"}]
        audit_issue = fake.records[600]
        review_marker = _completion_marker("audit-review", 600, audit, "b" * 40)
        fake.reviews = [{
            "id": 1, "submitted_at": "2026-09-02T00:00:00Z",
            "user": {"login": "ddd99-debug"}, "state": "CHANGES_REQUESTED",
            "commit_id": "b" * 40,
            "body": dispatcher._audit_review_body(review_marker, {"summary": "repair", "findings": findings}),
        }]
        dispatcher._create_repair_issue(audit_issue, audit, pr, {"findings": findings})
        repair = parse_task(fake.created[1][1])
        self.assertEqual(repair.allowed_paths, task.allowed_paths)
        self.assertEqual(repair.forbidden_paths, task.forbidden_paths)
        self.assertEqual(repair.validation_names, task.validation_names)
        self.assertEqual(repair.research_root, task.research_root)
        repair_source = fake.records[601]
        dispatcher._create_audit_issue(repair, {**pr, "headRefOid": "c" * 40}, repair_source)
        re_audit = parse_task(fake.created[2][1])
        re_author, _ = dispatcher._read_root_contract(re_audit)
        self.assertEqual(re_author.allowed_paths, task.allowed_paths)
        self.assertEqual(re_author.research_root, task.research_root)

    def test_post_merge_label_alone_does_not_trigger(self):
        class FakeGitHub:
            def __init__(self): self.created = []; self.pr = None
            def merged_pull_requests(self):
                self.pr = {"number": 70, "state": "MERGED", "isDraft": False,
                           "mergedAt": "2026-09-02T00:00:00Z", "headRefOid": "b" * 40,
                           "headRefName": "author/math-70", "baseRefName": "main",
                           "author": {"login": "yuezidd-eng"},
                           "headRepository": {"nameWithOwner": "ddd99-debug/single-far-field-root"},
                           "labels": [{"name": "autopilot:merge-ready"}, {"name": "human:merge-required"}],
                           "body": "NEW_MATHEMATICS = ALLOWED_CANDIDATE",
                           "mergeCommit": {"oid": "c" * 40}}
                return [self.pr]
            def pull(self, number):
                if self.pr is None or self.pr["number"] != number:
                    raise AssertionError("unexpected merged PR read")
                return self.pr
            def issue_with_marker(self, marker): return any(marker in body for _, body in self.created)
            def create_issue(self, title, body, assignee, labels): self.created.append((title, body)); return {"url": "https://example.invalid"}
        dispatcher = Dispatcher(config())
        dispatcher.config = config(); object.__setattr__(dispatcher.config, "planner_enabled", True)
        fake = FakeGitHub(); dispatcher.github = fake
        dispatcher._post_merge_planner_trigger(); dispatcher._post_merge_planner_trigger()
        self.assertEqual(len(fake.created), 0)

    def test_named_checks_fail_closed_for_pending_failed_or_non_exact_head(self):
        class Checks(GitHubCLI):
            def __init__(self, payload):
                super().__init__("unused", "ddd99-debug/single-far-field-root")
                self.payload = payload
            def named_checks(self, head):
                return self.payload
        head = "a" * 40
        Checks({"required": {"status": "completed", "conclusion": "success"}}).require_named_checks(head, ("required",), wait_seconds=0)
        with self.assertRaisesRegex(GitHubError, "failed"):
            Checks({"required": {"status": "completed", "conclusion": "failure"}}).require_named_checks(head, ("required",), wait_seconds=0)
        with self.assertRaisesRegex(GitHubError, "missing or pending"):
            Checks({"required": {"status": "in_progress", "conclusion": None}}).require_named_checks(head, ("required",), wait_seconds=0)
        with self.assertRaisesRegex(GitHubError, "full exact"):
            Checks({}).require_named_checks("abc", ("required",), wait_seconds=0)


if __name__ == "__main__":
    unittest.main()
