from __future__ import annotations

import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
import textwrap
import unittest
from unittest import mock

from automation.codex_runner import Profile
from automation.dispatcher import Config, Dispatcher
from automation.github_cli import GitHubCLI, GitHubError
from automation.task_parser import parse_task


REPOSITORY = "ddd99-debug/single-far-field-root"


class FakeRestGh:
    """Subprocess-only gh 2.45 fixture for bounded REST mutation tests."""

    def __init__(self, root: Path):
        self.state_path = root / "state.json"
        self.state_path.write_text(json.dumps({
            "labels": ["existing-label"], "reviewers": [], "mode": "",
            "invocations": [], "payloads": [], "reviews": [], "comments": [],
            "issue_edits": [], "pr_read_heads": [],
            "pr": {
                "number": 570, "url": "https://example.invalid/pull/570",
                "isDraft": False, "headRefOid": "a" * 40,
                "headRefName": "infra/rest-mutations", "baseRefName": "main",
                "author": {"login": "yuezidd-eng"},
                "headRepository": {"nameWithOwner": REPOSITORY},
                "state": "OPEN",
            },
            "source_issue": {}, "audit_issue": {},
        }), encoding="utf-8")
        script = root / "fake_gh.py"
        script.write_text(textwrap.dedent("""\
            #!/usr/bin/env python3
            import json
            import os
            from pathlib import Path
            import sys

            state_path = Path(os.environ["REST_MUTATION_STATE"])
            state = json.loads(state_path.read_text(encoding="utf-8"))
            arguments = sys.argv[1:]
            stdin = sys.stdin.read()
            state["invocations"].append(arguments)

            def save():
                state_path.write_text(json.dumps(state), encoding="utf-8")

            def emit(value):
                save()
                print(json.dumps(value))

            if arguments[:2] == ["pr", "edit"]:
                save()
                sys.stderr.write("GraphQL: Projects (classic) is being deprecated (repository.pullRequest.projectCards)\\n")
                raise SystemExit(78)

            if arguments and arguments[0] == "api":
                endpoint = arguments[1] if len(arguments) > 1 else ""
                if "/requested_reviewers" in endpoint:
                    state["reviewer_gets"] = state.get("reviewer_gets", 0) + (0 if "--method" in arguments else 1)
                    if "--method" in arguments:
                        if (arguments[arguments.index("--method") + 1] != "POST" or
                                "--input" not in arguments or arguments[arguments.index("--input") + 1] != "-"):
                            save(); raise SystemExit(79)
                        try:
                            payload = json.loads(stdin)
                        except json.JSONDecodeError:
                            save(); raise SystemExit(80)
                        state["payloads"].append({"endpoint": endpoint, "payload": payload})
                        reviewers = payload.get("reviewers") if isinstance(payload, dict) else None
                        if not isinstance(reviewers, list) or not all(isinstance(login, str) for login in reviewers):
                            save(); raise SystemExit(81)
                        state["reviewers"] = sorted(set(state["reviewers"]) | set(reviewers))
                        if state["mode"] == "malformed_reviewer_response":
                            emit([])
                        else:
                            emit({"requested_reviewers": [{"login": login} for login in state["reviewers"]]})
                    elif state["mode"] == "malformed_reviewer_readback" and state["reviewer_gets"] >= 2:
                        emit({"users": "not-an-array"})
                    elif state["mode"] == "wrong_reviewer_readback" and state["reviewer_gets"] >= 2:
                        emit({"users": [{"login": "different-reviewer"}]})
                    else:
                        emit({"users": [{"login": login} for login in state["reviewers"]]})
                elif "/issues/" in endpoint and "/labels" in endpoint:
                    if "--method" in arguments:
                        if (arguments[arguments.index("--method") + 1] != "POST" or
                                "--input" not in arguments or arguments[arguments.index("--input") + 1] != "-"):
                            save(); raise SystemExit(82)
                        try:
                            payload = json.loads(stdin)
                        except json.JSONDecodeError:
                            save(); raise SystemExit(83)
                        state["payloads"].append({"endpoint": endpoint, "payload": payload})
                        labels = payload.get("labels") if isinstance(payload, dict) else None
                        if not isinstance(labels, list) or not all(isinstance(label, str) for label in labels):
                            save(); raise SystemExit(84)
                        if state["mode"] == "malformed_label_response":
                            emit({"labels": []})
                        elif state["mode"] == "incomplete_label_response":
                            emit([{"name": label} for label in state["labels"]])
                        else:
                            # GitHub's POST /issues/{number}/labels endpoint is
                            # additive.  It must never model a full-set replace.
                            state["labels"] = sorted(set(state["labels"]) | set(labels))
                            emit([{"name": label} for label in state["labels"]])
                    elif state["mode"] == "malformed_label_readback":
                        emit({"labels": []})
                    else:
                        emit([{"name": label} for label in state["labels"]])
                elif "/check-runs" in endpoint:
                    emit({"check_runs": [
                        {"name": "Validate research PR policy", "status": "completed", "conclusion": "success", "head_sha": state["pr"]["headRefOid"]},
                        {"name": "test", "status": "completed", "conclusion": "success", "head_sha": state["pr"]["headRefOid"]},
                    ]})
                elif "/pulls/" in endpoint and "/reviews" in endpoint:
                    if "--method" not in arguments:
                        emit(state["reviews"])
                        raise SystemExit(0)
                    if (arguments[arguments.index("--method") + 1] != "POST" or
                            "--input" not in arguments or arguments[arguments.index("--input") + 1] != "-"):
                        save(); raise SystemExit(87)
                    try:
                        payload = json.loads(stdin)
                    except json.JSONDecodeError:
                        save(); raise SystemExit(88)
                    state["payloads"].append({"endpoint": endpoint, "payload": payload})
                    states = {"APPROVE": "APPROVED", "REQUEST_CHANGES": "CHANGES_REQUESTED", "COMMENT": "COMMENTED"}
                    if (not isinstance(payload, dict) or payload.get("event") not in states or
                            not isinstance(payload.get("commit_id"), str) or
                            not isinstance(payload.get("body"), str)):
                        save(); raise SystemExit(89)
                    review = {
                        "id": len(state["reviews"]) + 1,
                        "submitted_at": "2026-09-02T00:00:00Z",
                        "user": {"login": "ddd99-debug"},
                        "body": payload["body"], "commit_id": payload["commit_id"],
                        "state": states[payload["event"]],
                    }
                    state["reviews"].append(review)
                    emit({"commit_id": payload["commit_id"], "state": states[payload["event"]]})
                elif "/comments" in endpoint:
                    emit(state["comments"])
                else:
                    save(); sys.stderr.write("unexpected api endpoint\\n"); raise SystemExit(85)
            elif arguments[:2] == ["pr", "view"]:
                if "--json" in arguments and arguments[arguments.index("--json") + 1] == "reviews":
                    emit({"reviews": state["reviews"]})
                else:
                    state["pr_read_heads"].append(state["pr"]["headRefOid"])
                    emit(state["pr"])
            elif arguments[:2] == ["pr", "review"]:
                state["reviews"].append({"body": arguments[arguments.index("--body") + 1]})
                save()
            elif arguments[:2] == ["issue", "view"]:
                number = int(arguments[2])
                audit_issue = state.get("audit_issue", {})
                emit(audit_issue if audit_issue.get("number") == number else state["source_issue"])
            elif arguments[:2] == ["issue", "edit"]:
                state["issue_edits"].append(arguments)
                save()
            elif arguments[:2] == ["issue", "comment"]:
                state["comments"].append({
                    "body": arguments[arguments.index("--body") + 1],
                    "user": {"login": "ddd99-debug"},
                })
                save()
            else:
                save(); sys.stderr.write("unexpected fake gh invocation: " + " ".join(arguments) + "\\n"); raise SystemExit(86)
        """), encoding="utf-8")
        if os.name == "nt":
            self.binary = root / "fake-gh.cmd"
            self.binary.write_text('@"{}" "%~dp0fake_gh.py" %*\r\n'.format(sys.executable), encoding="utf-8")
        else:
            self.binary = root / "fake-gh"
            self.binary.write_text(script.read_text(encoding="utf-8"), encoding="utf-8")
            self.binary.chmod(self.binary.stat().st_mode | stat.S_IXUSR)

    def state(self) -> dict[str, object]:
        return json.loads(self.state_path.read_text(encoding="utf-8"))

    def update(self, **values: object) -> None:
        state = self.state()
        state.update(values)
        self.state_path.write_text(json.dumps(state), encoding="utf-8")


class RestMutationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.fake = FakeRestGh(self.root)
        self.environment = mock.patch.dict(os.environ, {"REST_MUTATION_STATE": str(self.fake.state_path)})
        self.environment.start()
        self.github = GitHubCLI(str(self.fake.binary), REPOSITORY)

    def tearDown(self) -> None:
        self.environment.stop()
        self.temporary.cleanup()

    def test_reviewer_rest_readback_and_idempotent_retry(self):
        self.github.request_review(57, "ddd99-debug")
        self.github.request_review(57, "ddd99-debug")

        state = self.fake.state()
        self.assertEqual(state["reviewers"], ["ddd99-debug"])
        reviewer_calls = [
            call for call in state["invocations"]
            if call[:2] == ["api", "repos/ddd99-debug/single-far-field-root/pulls/57/requested_reviewers"]
        ]
        posts = [call for call in reviewer_calls if "--method" in call]
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0][posts[0].index("--method") + 1], "POST")
        self.assertEqual(posts[0][posts[0].index("--input") + 1], "-")
        self.assertTrue(any("--method" not in call for call in reviewer_calls[reviewer_calls.index(posts[0]) + 1:]))
        self.assertEqual(state["payloads"][0]["payload"], {"reviewers": ["ddd99-debug"]})
        self.assertFalse(any(call[:2] == ["pr", "edit"] for call in state["invocations"]))

    def test_reviewer_malformed_or_wrong_response_fails_closed(self):
        for mode, error in (
            ("malformed_reviewer_response", "response was malformed"),
            ("malformed_reviewer_readback", "REST readback failed after mutation"),
            ("wrong_reviewer_readback", "absent from REST readback"),
        ):
            with self.subTest(mode=mode):
                self.fake.update(mode=mode, reviewers=[], reviewer_gets=0)
                with self.assertRaisesRegex(GitHubError, error):
                    self.github.request_review(58, "ddd99-debug")

    def test_pr_label_rest_readback_preservation_and_idempotent_retry(self):
        self.github.label_pull(57, ("autopilot:merge-ready", "human:merge-required"))
        self.github.label_pull(57, ("autopilot:merge-ready", "human:merge-required"))

        state = self.fake.state()
        self.assertEqual(set(state["labels"]), {
            "existing-label", "autopilot:merge-ready", "human:merge-required",
        })
        label_endpoint = "repos/ddd99-debug/single-far-field-root/issues/57/labels"
        posts = [call for call in state["invocations"] if call[:2] == ["api", label_endpoint] and "--method" in call]
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0][posts[0].index("--input") + 1], "-")
        payload = next(item["payload"] for item in state["payloads"] if item["endpoint"] == label_endpoint)
        self.assertEqual(set(payload["labels"]), {
            "autopilot:merge-ready", "human:merge-required",
        })
        self.assertNotIn("existing-label", payload["labels"])
        self.assertFalse(any(call[:2] == ["pr", "edit"] for call in state["invocations"]))

    def test_pr_label_malformed_or_incomplete_response_fails_closed(self):
        for mode, error in (
            ("malformed_label_readback", "paginated API page was not an array"),
            ("malformed_label_response", "mutation response was malformed"),
            ("incomplete_label_response", "absent from mutation response"),
        ):
            with self.subTest(mode=mode):
                self.fake.update(mode=mode, labels=["existing-label"])
                with self.assertRaisesRegex(GitHubError, error):
                    self.github.label_pull(59, ("autopilot:merge-ready",))

    def test_mutation_arguments_and_repository_are_validated(self):
        with self.assertRaisesRegex(GitHubError, "positive integer"):
            self.github.request_review(0, "ddd99-debug")
        with self.assertRaisesRegex(GitHubError, "unsafe reviewer"):
            self.github.request_review(60, "ddd99-debug/other")
        with self.assertRaisesRegex(GitHubError, "unique sequence"):
            self.github.label_pull(60, ("x", "x"))
        with self.assertRaisesRegex(GitHubError, "unsafe label"):
            self.github.label_pull(60, (" trailing ",))
        with self.assertRaisesRegex(GitHubError, "owner/name"):
            GitHubCLI("unused", "ddd99-debug/single-far-field-root/extra")

    def test_static_regression_has_no_runtime_pr_edit_invocation(self):
        runtime_sources = (Path(__file__).resolve().parents[1] / "automation").rglob("*.py")
        invocation = re.compile(r"\.run\(\s*[\"']pr[\"']\s*,\s*[\"']edit[\"']")
        for source in runtime_sources:
            with self.subTest(source=source.name):
                self.assertIsNone(invocation.search(source.read_text(encoding="utf-8")))


class DeviceAApprovalTailTests(unittest.TestCase):
    def test_approve_tail_reviews_exact_head_labels_by_rest_and_never_merges(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            fake = FakeRestGh(root)
            base, head = "b" * 40, "a" * 40
            source_body = """TASK_ID = INFRA-570
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = infra/rest-mutations
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
TASK_KIND = INFRASTRUCTURE
EXPECTED_PR_AUTHOR = yuezidd-eng
""".format(base=base)
            root_task = parse_task(source_body)
            audit_body_template = """<!-- sff-autopilot:audit-task:57:INFRA-570:{head} -->
TASK_ID = INFRA-570
DEVICE = A
ACCOUNT = ddd99-debug
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = audit/infra-570
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = audit/**
PR_NUMBER = 570
PR_HEAD = {head}
ROOT_AUTHOR_TASK_ID = INFRA-570
ROOT_AUTHOR_ISSUE = 57
ROOT_AUTHOR_CONTRACT_B64 = {encoded}
ROOT_AUTHOR_CONTRACT_SHA256 = {digest}
CHAIN_ID = ddd99-debug/single-far-field-root|570|INFRA-570
REPAIR_CYCLE = 0
EXPECTED_PR_AUTHOR = yuezidd-eng
"""
            fake.update(
                source_issue={"number": 57, "body": source_body, "author": {"login": "ddd99-debug"}},
                pr={
                    "number": 570, "url": "https://example.invalid/pull/570", "isDraft": False,
                    "headRefOid": head, "headRefName": "infra/rest-mutations", "baseRefName": "main",
                    "author": {"login": "yuezidd-eng"},
                    "headRepository": {"nameWithOwner": REPOSITORY}, "state": "OPEN",
                },
            )
            profiles = {
                name: Profile(name, name, ("exec", name), ("exec", name), "read-only", False, False)
                for name in ("math_author", "math_planner", "math_audit", "infra", "mechanical")
            }
            config = Config(
                "A", REPOSITORY, root / "clone", "ddd99-debug", str(fake.binary), "codex",
                root / "worktrees", root / "state", root / "events", 1, 2, 3,
                False, False, ["disabled"], profiles, {},
                {"MATHEMATICAL": ("Validate research PR policy",),
                 "INFRASTRUCTURE": ("Validate research PR policy", "test")},
            )
            audit_issue = {
                "number": 571, "title": "owner audit", "body": "",
                "author": {"login": "ddd99-debug"},
                "labels": [
                    {"name": "agent:A-audit"}, {"name": "autopilot:queued"},
                    {"name": "canonical:forbidden"},
                ],
                "assignees": [{"login": "ddd99-debug"}],
                "state": "OPEN",
            }
            environment = mock.patch.dict(os.environ, {"REST_MUTATION_STATE": str(fake.state_path)})
            environment.start()
            try:
                dispatcher = Dispatcher(config)
                encoded, digest = dispatcher._canonical_contract({"number": 57, "body": source_body, "author": {"login": "ddd99-debug"}}, root_task)
                audit_body = audit_body_template.format(base=base, head=head, encoded=encoded, digest=digest)
                audit_task = parse_task(audit_body)
                audit_issue["body"] = audit_body
                fake.update(audit_issue=audit_issue)
                with \
                     mock.patch("automation.dispatcher.fetch_and_verify"), \
                     mock.patch("automation.dispatcher.verify_base"), \
                     mock.patch("automation.dispatcher.audit_worktree", return_value=root), \
                     mock.patch("automation.dispatcher.current_head", return_value=head), \
                     mock.patch("automation.dispatcher.ensure_safe_delta"), \
                     mock.patch("automation.dispatcher.changed_paths", return_value=[]), \
                     mock.patch.object(dispatcher.codex, "run", return_value={
                         "rethlas_required": False, "verdict": "APPROVE", "findings": [], "summary": "approved fixture",
                     }):
                    dispatcher._audit(audit_issue, audit_task)
            finally:
                environment.stop()

            state = fake.state()
            self.assertEqual(set(state["labels"]), {
                "existing-label", "autopilot:merge-ready", "human:merge-required",
            })
            self.assertGreaterEqual(len(state["pr_read_heads"]), 2)
            self.assertTrue(all(value == head for value in state["pr_read_heads"]))
            review_endpoint = "repos/ddd99-debug/single-far-field-root/pulls/570/reviews"
            review = next(call for call in state["invocations"] if call[:2] == ["api", review_endpoint] and "--method" in call)
            self.assertEqual(review[review.index("--input") + 1], "-")
            review_payload = next(item["payload"] for item in state["payloads"] if item["endpoint"] == review_endpoint)
            self.assertEqual(review_payload["event"], "APPROVE")
            self.assertEqual(review_payload["commit_id"], head)
            self.assertIn(head, review_payload["body"])
            self.assertTrue(any(
                call[:2] == ["api", "repos/ddd99-debug/single-far-field-root/issues/570/labels"] and "--method" in call
                for call in state["invocations"]
            ))
            self.assertTrue(any(
                "autopilot:merge-ready" in call and "human:merge-required" in call
                for call in state["issue_edits"]
            ))
            self.assertFalse(any(call[:2] in (["pr", "edit"], ["pr", "merge"]) for call in state["invocations"]))


if __name__ == "__main__":
    unittest.main()
