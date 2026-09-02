from __future__ import annotations

import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from automation.bootstrap import bootstrap
from automation.codex_runner import CodexRunner, Profile
from automation.dispatcher import Config, DispatchError, Dispatcher, _completion_marker
from automation.labels import LABELS
from automation.smoke_contract import branch_for_base, fields_with_digest, issue_body
from automation.task_parser import parse_task


REPOSITORY = "ddd99-debug/single-far-field-root"
BASE = "1" * 40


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


def local_config(role: str = "B", planner: bool = False) -> Config:
    root = Path(tempfile.mkdtemp())
    profiles = {
        "math_author": Profile("math_author", "Sol", ("exec", "Sol"), ("probe", "Sol"), "workspace-write", False, False),
        "math_planner": Profile("math_planner", "Sol-planner", ("exec", "Sol-planner"), ("probe", "Sol-planner"), "read-only", False, False),
        "math_audit": Profile("math_audit", "Sol-audit", ("exec", "Sol-audit"), ("probe", "Sol-audit"), "read-only", False, False),
        "infra": Profile("infra", "Terra", ("exec", "Terra"), ("probe", "Terra"), "workspace-write", False, False),
        "mechanical": Profile("mechanical", "Luna", ("exec", "Luna"), ("probe", "Luna"), "workspace-write", False, False),
    }
    return Config(role, REPOSITORY, root / "clone", "ddd99-debug" if role == "A" else "yuezidd-eng", "gh", "codex", root / "worktrees", root / "state", root / "events", 1, 2, 3, planner, False, ["disabled"], profiles, {}, {"MATHEMATICAL": ("Validate research PR policy",), "INFRASTRUCTURE": ("Validate research PR policy", "test")})


def root_body() -> str:
    return """TASK_ID = MATH-700
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = author/math-700
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = research/MATH-700/**
FORBIDDEN_PATHS = research/OLD/**
VALIDATIONS = math_check
TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-700
ROOT_GATE_ISSUE = 61
ROOT_GATE_MARKER = <!-- sff-autopilot:root-authorize:v1:61:MATH-700 -->
EXPECTED_PR_AUTHOR = yuezidd-eng
NEW_MATHEMATICS = CANDIDATE_ONLY
""".format(base=BASE)


def pull(head: str) -> dict[str, object]:
    return {"number": 99, "state": "OPEN", "isDraft": False, "headRefOid": head, "headRefName": "author/math-700", "baseRefName": "main", "author": {"login": "yuezidd-eng"}, "headRepository": {"nameWithOwner": REPOSITORY}}


class FakeIssues:
    def __init__(self):
        self.created: list[tuple[str, str]] = []
        self.comments: list[str] = []
        self.records: dict[int, dict[str, object]] = {}
        self.reviews: list[dict[str, object]] = []
        self.merged: list[dict[str, object]] = []
        self.pulls: dict[int, dict[str, object]] = {}
        self.issue_comments_by_number: dict[int, list[dict[str, object]]] = {}

    def issue_with_marker(self, marker):
        return bool(self.issues_with_marker(marker))

    def issues_with_marker(self, marker):
        return [record for record in self.records.values() if marker in str(record.get("body", ""))]

    def create_issue(self, title, body, assignee, labels):
        self.created.append((title, body))
        number = 800 + len(self.created)
        creator = "ddd99-debug" if LABELS["B_REPAIR"] in labels or LABELS["B_AUTHOR"] in labels else "yuezidd-eng"
        self.records[number] = {
            "number": number, "title": title, "body": body,
            "author": {"login": creator}, "assignees": [{"login": assignee}],
            "labels": [{"name": label} for label in labels], "state": "OPEN",
        }
        return {"url": "https://example.invalid/issues/{}".format(number), "number": number}

    def issue_comment_with_marker(self, number, marker):
        return any(marker in body for body in self.comments)

    def issue_comments(self, number):
        rows = list(self.issue_comments_by_number.get(number, []))
        rows.extend({"body": body, "user": {"login": "ddd99-debug"}} for body in self.comments)
        return rows

    def comment_issue(self, number, body): self.comments.append(body)
    def issue(self, number): return self.records[number]
    def pull(self, number):
        if number in self.pulls:
            return self.pulls[number]
        return next(item for item in self.merged if item.get("number") == number)
    def pull_reviews(self, number): return self.reviews
    def merged_pull_requests(self): return self.merged


class SmokeContractTests(unittest.TestCase):
    def test_exact_smoke_contract_rejects_marker_prefix_and_every_wider_allowlist(self):
        dispatcher = Dispatcher(local_config())
        body = issue_body(BASE)
        issue = {"number": 71, "body": body, "author": {"login": "yuezidd-eng"}}
        with mock.patch("automation.dispatcher.fetch_and_verify"), mock.patch("automation.dispatcher.current_head", return_value=BASE):
            dispatcher._verify_author_provenance(issue, parse_task(body), "B-author")
            for changed in (".github/**", "scripts/**", "automation/**"):
                forged = body.replace("automation/smoke-output/**", changed)
                with self.assertRaisesRegex(DispatchError, "exact current smoke"):
                    dispatcher._verify_author_provenance({**issue, "body": forged}, parse_task(forged), "B-author")
            for forged in (
                body.replace(branch_for_base(BASE), "infra/autopilot-smoke-output-static"),
                body.replace(BASE, "2" * 40),
                body.replace("smoke-test-v3", "smoke-test-v2"),
            ):
                with self.assertRaisesRegex(DispatchError, "exact current smoke"):
                    dispatcher._verify_author_provenance({**issue, "body": forged}, parse_task(forged), "B-author")
            changed_hash = body.replace(fields_with_digest(BASE)["SMOKE_CONTRACT_SHA256"], "0" * 64)
            with self.assertRaisesRegex(DispatchError, "exact current smoke"):
                dispatcher._verify_author_provenance({**issue, "body": changed_hash}, parse_task(changed_hash), "B-author")
            with self.assertRaisesRegex(Exception, "duplicate"):
                parse_task(body + "\nALLOWED_PATHS = automation/smoke-output/**\n")


class ImmutableRepairChainTests(unittest.TestCase):
    def test_full_two_request_changes_cycles_then_human_checkpoint_without_duplicate_repair(self):
        dispatcher = Dispatcher(local_config("A"))
        github = FakeIssues(); dispatcher.github = github
        source = {"number": 700, "body": root_body(), "author": {"login": "ddd99-debug"}}
        github.records[700] = source
        root = parse_task(source["body"])
        authorization, authorization_sha = dispatcher._root_authorization_payload(
            61, source["body"], root,
        )
        github.issue_comments_by_number[61] = [{
            "user": {"login": "ddd99-debug"},
            "body": dispatcher._root_authorization_comment(
                root.root_gate_marker or "", 61, root,
                authorization, authorization_sha,
            ),
        }]
        def request_changes(audit_number, audit_task, pr, finding):
            marker = _completion_marker("audit-review", audit_number, audit_task, pr["headRefOid"])
            github.reviews.append({
                "id": len(github.reviews) + 1,
                "submitted_at": "2026-09-02T00:{:02d}:00Z".format(len(github.reviews) + 1),
                "user": {"login": "ddd99-debug"}, "state": "CHANGES_REQUESTED",
                "commit_id": pr["headRefOid"],
                "body": dispatcher._audit_review_body(marker, {
                    "summary": "repair required", "findings": [finding],
                }),
            })
            return {"findings": [finding]}
        first = pull("a" * 40)
        github.pulls[99] = first
        dispatcher._create_audit_issue(root, first, source)
        audit1 = parse_task(github.created[0][1])
        finding1 = {"path": "research/MATH-700/RESULT.md", "line": 1, "requirement": "first"}
        self.assertTrue(dispatcher._create_repair_issue(github.records[801], audit1, first, request_changes(801, audit1, first, finding1)))
        repair1 = parse_task(github.created[1][1])
        second = pull("b" * 40)
        github.pulls[99] = second
        dispatcher._create_audit_issue(repair1, second, {"number": 802, "body": github.created[1][1], "author": {"login": "ddd99-debug"}})
        audit2 = parse_task(github.created[2][1])
        finding2 = {"path": "research/MATH-700/RESULT.md", "line": 2, "requirement": "second"}
        self.assertTrue(dispatcher._create_repair_issue(github.records[803], audit2, second, request_changes(803, audit2, second, finding2)))
        repair2 = parse_task(github.created[3][1])
        third = pull("c" * 40)
        github.pulls[99] = third
        dispatcher._create_audit_issue(repair2, third, {"number": 804, "body": github.created[3][1], "author": {"login": "ddd99-debug"}})
        audit3 = parse_task(github.created[4][1])
        finding3 = {"path": "research/MATH-700/RESULT.md", "line": 3, "requirement": "third"}
        self.assertFalse(dispatcher._create_repair_issue(github.records[805], audit3, third, request_changes(805, audit3, third, finding3)))
        self.assertEqual(len(github.created), 5)
        self.assertEqual(repair1.raw["REPAIR_CYCLE"], "1")
        self.assertEqual(repair2.raw["REPAIR_CYCLE"], "2")
        self.assertEqual(repair1.raw["CHAIN_ID"], repair2.raw["CHAIN_ID"])
        self.assertNotIn("REPAIR-REPAIR", repair2.task_id)
        self.assertTrue(any("No third repair issue" in comment for comment in github.comments))


class PostMergeAuditProofTests(unittest.TestCase):
    def _fixture(self):
        dispatcher = Dispatcher(local_config(planner=True)); github = FakeIssues(); dispatcher.github = github
        raw = dict(parse_task(root_body()).raw)
        raw["ROOT_GATE_MARKER"] = dispatcher._root_authorization_marker(61, raw["TASK_ID"])
        root = parse_task(dispatcher._task_body(raw))
        source = {"number": 700, "body": dispatcher._task_body(raw), "author": {"login": "ddd99-debug"}}
        github.records[700] = source
        payload, digest = dispatcher._root_authorization_payload(61, source["body"], root)
        github.issue_comments_by_number[61] = [{"user": {"login": "ddd99-debug"}, "body": dispatcher._root_authorization_comment(raw["ROOT_GATE_MARKER"], 61, root, payload, digest)}]
        final = "d" * 40
        pr = pull(final)
        dispatcher._create_audit_issue(root, pr, source)
        audit_body = github.created[0][1]
        audit = parse_task(audit_body)
        pr.update({
            "state": "MERGED", "mergedAt": "2026-01-01T00:00:00Z",
            "mergeCommit": {"oid": "e" * 40},
            "body": "NEW_MATHEMATICS = CANDIDATE_ONLY\nCANONICAL_CONTROL_WRITE = FORBIDDEN\nAUTO_MERGE_MATH = FALSE",
        })
        github.records.update({61: {"number": 61, "state": "OPEN"}, 900: {"number": 900, "body": audit_body, "author": {"login": "ddd99-debug"}}})
        marker = _completion_marker("audit-review", 900, audit, final)
        github.merged = [pr]
        return dispatcher, github, final, marker

    def test_exact_head_owner_approval_is_required_before_one_planner_trigger(self):
        cases = (
            lambda _final, _marker: [],
            lambda final, marker: [{"user": {"login": "collaborator"}, "state": "APPROVED", "commit_id": final, "body": marker}],
            lambda _final, marker: [{"user": {"login": "ddd99-debug"}, "state": "APPROVED", "commit_id": "f" * 40, "body": marker}],
            lambda final, marker: [{"user": {"login": "ddd99-debug"}, "state": "COMMENTED", "commit_id": final, "body": marker}],
            lambda final, _marker: [{"user": {"login": "ddd99-debug"}, "state": "APPROVED", "commit_id": final, "body": "approval without canonical marker"}],
        )
        with mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.verify_base"):
            for make_reviews in cases:
                dispatcher, github, final, marker = self._fixture()
                github.reviews = make_reviews(final, marker)
                dispatcher._post_merge_planner_trigger()
                self.assertEqual(len([title for title, _ in github.created if title.startswith("AUTOPILOT planner")]), 0)
            dispatcher, github, final, marker = self._fixture()
            github.reviews = [{"user": {"login": "ddd99-debug"}, "state": "APPROVED", "commit_id": final, "body": marker + "\napproved"}]
            dispatcher._post_merge_planner_trigger(); dispatcher._post_merge_planner_trigger()
        triggers = [(title, body) for title, body in github.created if title.startswith("AUTOPILOT planner")]
        self.assertEqual(len(triggers), 1)
        self.assertIn("MERGE_SHA = " + "e" * 40, triggers[0][1])


class BootstrapAndProbeTests(unittest.TestCase):
    def _repo_and_codex(self, root: Path) -> tuple[Path, Path]:
        repo = root / "repo"
        repo.mkdir(); subprocess.run(["git", "init", "--initial-branch=main", str(repo)], check=True, stdout=subprocess.DEVNULL)
        binary = fake_python_executable(root, "codex", """#!/usr/bin/env python3
import sys
a = sys.argv[1:]
if a == ['--version']: print('codex-cli 0.144.0')
elif a == ['--help']: print('exec --model --config <key=value> --sandbox --output-schema --output-last-message')
elif a == ['exec', '--help'] or (a and a[-1] == '--help'): print('exec --model --config <key=value> --sandbox --output-schema --output-last-message')
elif a and a[0] == 'exec':
 from pathlib import Path
 import json
 Path(a[a.index('--output-last-message') + 1]).write_text(json.dumps({'verdict':'DRY_RUN_OK'}))
else: raise SystemExit(2)
""")
        return repo, binary

    def test_one_command_device_a_and_b_bootstrap_write_only_role_profiles(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary); repo, binary = self._repo_and_codex(root)
            a_config = bootstrap(repo, "A", "ddd99-debug", str(binary), root / "a-config", root / "a-state")
            b_config = bootstrap(repo, "B", "yuezidd-eng", str(binary), root / "b-config", root / "b-state")
            self.assertEqual(set(Config.from_toml(a_config).profiles), {"math_audit"})
            self.assertEqual(set(Config.from_toml(b_config).profiles), {"math_author", "math_planner", "infra", "mechanical"})
            installers = (Path(__file__).resolve().parents[1] / "automation" / "install_device_a.sh").read_text(encoding="utf-8") + (Path(__file__).resolve().parents[1] / "automation" / "install_device_b.sh").read_text(encoding="utf-8")
            self.assertIn("-m automation.bootstrap", installers); self.assertIn("-m automation.dispatcher", installers); self.assertIn("--probe", installers); self.assertNotIn("Set the four exact", installers)

    def test_empty_queue_runs_zero_codex_and_profile_probe_cache_reuses_fingerprint(self):
        dispatcher = Dispatcher(local_config())
        dispatcher.config.clone_path.mkdir(parents=True); (dispatcher.config.clone_path / ".git").mkdir()
        class EmptyGitHub:
            def verify_identity(self, login): pass
            def ensure_labels(self, labels): pass
            def merged_pull_requests(self): return []
            def list_issues(self, assignee, labels): return []
        class NeverCodex:
            def validate_profile(self, name): raise AssertionError("empty queue probed Codex")
            def run(self, *args, **kwargs): raise AssertionError("empty queue invoked Codex")
        dispatcher.github = EmptyGitHub(); dispatcher.codex = NeverCodex()
        with mock.patch("automation.dispatcher.fetch_and_verify"):
            self.assertEqual(dispatcher.run_once(), 0)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary); log = root / "log"
            binary = fake_python_executable(root, "codex", """#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
if sys.argv[1:] == ['--version']: print('codex-cli 0.144.0')
elif sys.argv[1:] in (['--help'], ['exec', '--help']): print('exec --model --config <key=value> --sandbox --output-schema --output-last-message')
elif sys.argv[1:] and sys.argv[1] == 'exec':
 Path(os.environ['PROBE_LOG']).write_text((Path(os.environ['PROBE_LOG']).read_text() if Path(os.environ['PROBE_LOG']).exists() else '') + 'dry-run\\n')
 Path(sys.argv[sys.argv.index('--output-last-message') + 1]).write_text(json.dumps({'verdict':'DRY_RUN_OK'}))
else: raise SystemExit(2)
""")
            invocation = ("exec", "--model", "gpt-5.6-sol", "--config", 'model_reasoning_effort="xhigh"', "--sandbox", "workspace-write")
            profile = Profile("math_author", "gpt-5.6-sol", invocation, invocation, "workspace-write", False, False)
            prior = os.environ.copy(); os.environ["PROBE_LOG"] = str(log)
            try:
                runner = CodexRunner(str(binary), {"math_author": profile}, root / "events", profile_cache_path=root / "cache.json")
                runner.validate_profile("math_author"); runner.validate_profile("math_author")
            finally:
                os.environ.clear(); os.environ.update(prior)
            self.assertEqual(log.read_text(encoding="utf-8"), "dry-run\n")


if __name__ == "__main__":
    unittest.main()
