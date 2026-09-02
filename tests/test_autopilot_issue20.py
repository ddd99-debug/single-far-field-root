from __future__ import annotations

import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import unittest
from unittest import mock

from automation.codex_runner import CodexError, CodexRunner, Profile
from automation.dispatcher import Config, DispatchError, Dispatcher, _completion_marker
from automation.task_parser import parse_task


REPOSITORY = "ddd99-debug/single-far-field-root"
BASE = "a" * 40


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


def config(role: str = "B", planner: bool = True) -> Config:
    root = Path(tempfile.mkdtemp())
    profiles = {
        "math_author": Profile("math_author", "gpt-5.6-sol", ("exec", "--model", "gpt-5.6-sol"), ("exec", "--model", "gpt-5.6-sol"), "workspace-write", False, False),
        "math_planner": Profile("math_planner", "gpt-5.6-sol", ("exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "read-only"), ("exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "read-only"), "read-only", False, False),
        "math_audit": Profile("math_audit", "gpt-5.6-sol", ("exec", "--model", "gpt-5.6-sol"), ("exec", "--model", "gpt-5.6-sol"), "read-only", False, False),
        "infra": Profile("infra", "gpt-5.6-terra", ("exec", "--model", "gpt-5.6-terra"), ("exec", "--model", "gpt-5.6-terra"), "workspace-write", False, False),
        "mechanical": Profile("mechanical", "gpt-5.6-luna", ("exec", "--model", "gpt-5.6-luna"), ("exec", "--model", "gpt-5.6-luna"), "workspace-write", False, False),
    }
    return Config(role, REPOSITORY, root / "clone", "ddd99-debug" if role == "A" else "yuezidd-eng", "gh", "codex", root / "worktrees", root / "state", root / "events", 1, 2, 3, planner, False, ["disabled"], profiles, {}, {
        "MATHEMATICAL": ("Validate research PR policy",),
        "INFRASTRUCTURE": ("Validate research PR policy", "test"),
    })


def math_body(marker: str) -> str:
    return """TASK_ID = MATH-820
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = author/math-820
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = research/MATH-820/**
TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-820
VALIDATIONS = math_check
ROOT_GATE_ISSUE = 82
ROOT_GATE_MARKER = {marker}
EXPECTED_PR_AUTHOR = yuezidd-eng
NEW_MATHEMATICS = CANDIDATE_ONLY
""".format(base=BASE, marker=marker)


class AuthorizationGitHub:
    def __init__(self, comments): self.comments = comments
    def issue_comments(self, number): return self.comments


class Issue20AuthorizationTests(unittest.TestCase):
    def _valid(self):
        dispatcher = Dispatcher(config())
        marker = dispatcher._root_authorization_marker(82, "MATH-820")
        body = math_body(marker)
        task = parse_task(body)
        encoded, digest = dispatcher._root_authorization_payload(82, body, task)
        comment = {"user": {"login": "ddd99-debug"}, "body": dispatcher._root_authorization_comment(marker, 82, task, encoded, digest)}
        dispatcher.github = AuthorizationGitHub([comment])
        return dispatcher, body, task, comment

    def test_owner_comment_binds_full_author_body_and_all_math_boundaries(self):
        dispatcher, body, task, comment = self._valid()
        dispatcher._verify_root_owner_authorization({"body": body}, task)

        with self.assertRaisesRegex(DispatchError, "authorization"):
            dispatcher._verify_root_owner_authorization({"body": body + "\nextra prose"}, task)

        copied = {"user": {"login": "collaborator"}, "body": comment["body"]}
        dispatcher.github = AuthorizationGitHub([copied])
        with self.assertRaisesRegex(DispatchError, "matching owner"):
            dispatcher._verify_root_owner_authorization({"body": body}, task)

        dispatcher, body, task, comment = self._valid()
        dispatcher.github = AuthorizationGitHub([{**comment, "body": comment["body"].replace("TARGET_BRANCH = author/math-820", "TARGET_BRANCH = author/other")}])
        with self.assertRaisesRegex(DispatchError, "visible contract"):
            dispatcher._verify_root_owner_authorization({"body": body}, task)

        changed = parse_task(body.replace("BASE_COMMIT = " + BASE, "BASE_COMMIT = " + "b" * 40))
        dispatcher.github = AuthorizationGitHub([comment])
        with self.assertRaises(DispatchError):
            dispatcher._verify_root_owner_authorization({"body": body}, changed)


class Issue20PlannerAndCheckTests(unittest.TestCase):
    def test_planner_is_separate_read_only_profile_and_queues_one_gate_without_changes(self):
        dispatcher = Dispatcher(config())
        planner_body = """TASK_ID = PLAN-820
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = infra/plan-820
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
TASK_KIND = INFRASTRUCTURE
""".format(base=BASE)
        task = parse_task(planner_body)
        self.assertEqual(dispatcher._profile("B-planner", task), "math_planner")
        self.assertEqual(dispatcher.config.profiles["math_planner"].workspace_mode, "read-only")
        proposal = """TASK_ID = MATH-821
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = author/math-821
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = research/MATH-821/**
TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-821
PROPOSAL = TRUE
""".format(base=BASE)
        worktree = Path(tempfile.mkdtemp())
        class GitHub:
            def __init__(self): self.created = []; self.current_issue = None; self.records = {}
            def issue(self, number):
                if self.current_issue is not None and self.current_issue["number"] == number:
                    return self.current_issue
                return self.records[number]
            def issue_with_marker(self, marker): return bool(self.issues_with_marker(marker))
            def issues_with_marker(self, marker):
                return [item for item in self.records.values() if marker in str(item.get("body", ""))]
            def create_issue(self, title, body, assignee, labels):
                self.created.append((title, body, assignee, labels))
                number = 821
                self.records[number] = {
                    "number": number, "title": title, "body": body,
                    "author": {"login": "yuezidd-eng"},
                    "assignees": [{"login": assignee}],
                    "labels": [{"name": label} for label in labels], "state": "OPEN",
                }
                return {"url": "https://example.invalid/issues/821", "number": number}
            def edit_issue_labels(self, *arguments, **kwargs): pass
        class Runner:
            def __init__(self): self.profile = ""
            def run(self, *arguments, **kwargs):
                self.profile = arguments[2]
                return {
                    "verdict": "PROPOSE",
                    "proposals": [
                        proposal.replace("MATH-821", "MATH-82{}".format(index))
                        for index in range(1, 4)
                    ],
                }
        github, runner = GitHub(), Runner()
        dispatcher.github, dispatcher.codex = github, runner
        issue = {
            "number": 820, "title": "owner planner", "body": planner_body,
            "author": {"login": "ddd99-debug"},
            "labels": [
                {"name": "agent:B-planner"}, {"name": "autopilot:queued"},
                {"name": "canonical:forbidden"},
            ],
            "assignees": [{"login": "yuezidd-eng"}], "state": "OPEN",
        }
        github.current_issue = issue
        record = dispatcher.ledger.get("planner-key")
        record.state = "running"
        dispatcher.ledger.update("planner-key", record)
        with mock.patch.object(dispatcher, "_claim", return_value="planner-key"), \
             mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.verify_base"), \
             mock.patch("automation.dispatcher.audit_worktree", return_value=worktree), \
             mock.patch("automation.dispatcher.current_head", return_value=task.base_commit), \
             mock.patch("automation.dispatcher.changed_paths", return_value=[]):
            dispatcher._planner(issue, task)
        self.assertEqual(runner.profile, "math_planner")
        self.assertEqual(len(github.created), 1)
        self.assertFalse(any(worktree.iterdir()))

    def test_math_and_infrastructure_have_exact_different_required_check_sets(self):
        dispatcher = Dispatcher(config())
        mathematical = parse_task(math_body(dispatcher._root_authorization_marker(82, "MATH-820")))
        infrastructure = parse_task("""TASK_ID = INFRA-820
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = infra/checks-820
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
TASK_KIND = INFRASTRUCTURE
""".format(base=BASE))
        self.assertEqual(dispatcher.config.checks_for(mathematical), ("Validate research PR policy",))
        self.assertEqual(dispatcher.config.checks_for(infrastructure), ("Validate research PR policy", "test"))


class Issue20BootstrapTests(unittest.TestCase):
    def _runner(self, mode: str):
        temporary = tempfile.TemporaryDirectory()
        root = Path(temporary.name)
        binary = fake_python_executable(root, "codex", """#!/usr/bin/env python3
import json, sys
from pathlib import Path
a = sys.argv[1:]
if a == ['--version']: print('codex-cli 0.144.0')
elif a == ['--help'] or a == ['exec', '--help']: print('exec --model --config <key=value> --sandbox --output-schema --output-last-message')
elif a and a[0] == 'exec':
    mode = {mode!r}
    if mode == 'signed-out': raise SystemExit(7)
    if mode == 'model-rejected' and '--model' in a: raise SystemExit(8)
    out = Path(a[a.index('--output-last-message') + 1])
    out.write_text('not json' if mode == 'malformed' else json.dumps({{'verdict':'DRY_RUN_OK'}}))
else: raise SystemExit(2)
""".format(mode=mode))
        invocation = ("exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "read-only")
        profile = Profile("math_planner", "gpt-5.6-sol", invocation, invocation, "read-only", False, False)
        return temporary, CodexRunner(str(binary), {"math_planner": profile}, root / "events", profile_cache_path=root / "cache.json")

    def test_real_profile_dry_run_fails_closed_for_signin_model_and_json_failures(self):
        for mode, expression in (("signed-out", "dry run failed"), ("model-rejected", "dry run failed"), ("malformed", "malformed JSON")):
            temporary, runner = self._runner(mode)
            with temporary, self.assertRaisesRegex(CodexError, expression):
                runner.validate_profile("math_planner")

    def test_real_profile_dry_run_succeeds_once_then_uses_nonsecret_fingerprint_cache(self):
        temporary, runner = self._runner("success")
        with temporary:
            runner.validate_profile("math_planner")
            runner.validate_profile("math_planner")
            cache = json.loads(runner.profile_cache_path.read_text(encoding="utf-8"))
            self.assertEqual(set(cache["math_planner"]), {"fingerprint", "structured_mode", "version"})


class Issue20FinalReviewAndInstallerTests(unittest.TestCase):
    def test_later_owner_changes_requested_at_same_head_overrides_canonical_approval(self):
        dispatcher = Dispatcher(config())
        marker = dispatcher._root_authorization_marker(82, "MATH-820")
        source_body = math_body(marker)
        source_task = parse_task(source_body)
        pr = {
            "number": 820, "headRefOid": "c" * 40, "headRefName": "author/math-820",
            "baseRefName": "main", "isDraft": False, "state": "OPEN", "author": {"login": "yuezidd-eng"},
            "headRepository": {"nameWithOwner": REPOSITORY},
            "body": "NEW_MATHEMATICS = CANDIDATE_ONLY\nCANONICAL_CONTROL_WRITE = FORBIDDEN\nAUTO_MERGE_MATH = FALSE",
        }
        class GitHub:
            def __init__(self): self.created = []; self.reviews = []; self.records = {}
            def issue_with_marker(self, marker): return bool(self.issues_with_marker(marker))
            def issues_with_marker(self, marker):
                return [item for item in self.records.values() if marker in str(item.get("body", ""))]
            def create_issue(self, title, body, assignee, labels):
                self.created.append((title, body, assignee, labels))
                number = 900
                self.records[number] = {
                    "number": number, "title": title, "body": body,
                    "author": {"login": "yuezidd-eng"},
                    "assignees": [{"login": assignee}],
                    "labels": [{"name": label} for label in labels], "state": "OPEN",
                }
                return {"url": "https://example.invalid/issues/900", "number": number}
            def pull_reviews(self, number): return self.reviews
            def issue(self, number): return self.records[number]
        github = GitHub(); dispatcher.github = github
        github.records[700] = {"number": 700, "body": source_body, "author": {"login": "ddd99-debug"}}
        dispatcher._create_audit_issue(source_task, pr, {"number": 700, "body": source_body, "author": {"login": "ddd99-debug"}})
        audit_body = github.created[0][1]
        audit = parse_task(audit_body)
        audit_marker = _completion_marker("audit-review", 900, audit, pr["headRefOid"])
        github.reviews = [
            {"id": 4, "submitted_at": "2026-01-01T00:00:00Z", "user": {"login": "ddd99-debug"}, "state": "APPROVED", "commit_id": pr["headRefOid"], "body": audit_marker},
            {"id": 5, "submitted_at": "2026-01-01T00:01:00Z", "user": {"login": "ddd99-debug"}, "state": "CHANGES_REQUESTED", "commit_id": pr["headRefOid"], "body": "later request changes"},
        ]
        with mock.patch.object(dispatcher, "_verify_root_owner_authorization"):
            self.assertIsNone(dispatcher._approved_root_for_merged_pr(pr))
            github.reviews.pop()
            self.assertEqual(dispatcher._approved_root_for_merged_pr(pr).task_id, "MATH-820")
            github.reviews.append({"id": 6, "submitted_at": "2026-01-01T00:02:00Z", "user": {"login": "ddd99-debug"}, "state": "CHANGES_REQUESTED", "commit_id": "d" * 40, "body": "stale head"})
            self.assertEqual(dispatcher._approved_root_for_merged_pr(pr).task_id, "MATH-820")

    def test_installers_stage_disabled_and_persist_absolute_systemd_paths(self):
        root = Path(__file__).resolve().parents[1]
        for name in ("install_device_a.sh", "install_device_b.sh"):
            installer = (root / "automation" / name).read_text(encoding="utf-8")
            self.assertIn("--enable", installer)
            self.assertIn('if [ "$enable" -eq 1 ]', installer)
            self.assertIn("CHECKPOINT: systemctl --user is unavailable", installer)
            self.assertNotIn("crontab", installer)
        service = (root / "automation" / "systemd" / "sff-autopilot@.service").read_text(encoding="utf-8")
        self.assertIn("WorkingDirectory=@REPO@", service)
        self.assertIn("ExecStart=/bin/bash @SCRIPT@", service)
        self.assertIn("SFF_AUTOPILOT_PYTHON=@PYTHON@", service)


if __name__ == "__main__":
    unittest.main()
