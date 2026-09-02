"""Exact v3 smoke source-authority regressions for Issue #65."""
from __future__ import annotations

import base64
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from automation.codex_runner import Profile
from automation.dispatcher import (
    CONTRACT_SOURCE_EXACT_SMOKE_V3,
    CONTRACT_SOURCE_OWNER,
    Config,
    DispatchError,
    Dispatcher,
    OWNER_A,
)
from automation.smoke_contract import SMOKE_EXPECTED_AUTHOR, issue_body
from automation.task_parser import parse_task


REPOSITORY = "ddd99-debug/single-far-field-root"
BASE = "a" * 40
ADVANCED_MAIN = "b" * 40
HEAD = "c" * 40


def profiles() -> dict[str, Profile]:
    return {
        name: Profile(name, name, ("exec", name), ("probe", name), mode, False, False)
        for name, mode in {
            "math_author": "workspace-write",
            "math_planner": "read-only",
            "math_audit": "read-only",
            "infra": "workspace-write",
            "mechanical": "workspace-write",
        }.items()
    }


def config(root: Path, role: str, planner: bool = False) -> Config:
    login = OWNER_A if role == "A" else SMOKE_EXPECTED_AUTHOR
    return Config(
        role, REPOSITORY, root / ("clone-" + role), login, "gh", "codex",
        root / ("worktrees-" + role), root / ("state-" + role), root / ("events-" + role),
        1, 2, 3, planner, False, ["disabled"], profiles(), {},
        {
            "MATHEMATICAL": ("Validate research PR policy",),
            "INFRASTRUCTURE": ("Validate research PR policy", "test"),
        },
    )


def source_issue(number: int = 650, body: str | None = None, author: str = SMOKE_EXPECTED_AUTHOR) -> dict[str, object]:
    return {
        "number": number,
        "title": "v3 smoke source",
        "body": body if body is not None else issue_body(BASE),
        "author": {"login": author},
        "labels": [
            {"name": "agent:B-author"}, {"name": "autopilot:queued"},
            {"name": "canonical:forbidden"},
        ],
        "assignees": [{"login": SMOKE_EXPECTED_AUTHOR}],
        "state": "OPEN",
    }


def ordinary_body(task_id: str = "INFRA-650") -> str:
    return """TASK_ID = {task_id}
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = infra/ordinary-650
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
VALIDATIONS = autopilot_tests
TASK_KIND = INFRASTRUCTURE
EXPECTED_PR_AUTHOR = yuezidd-eng
""".format(task_id=task_id, base=BASE)


def planner_body(task_id: str = "PLAN-650") -> str:
    return """TASK_ID = {task_id}
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = infra/{task_lower}
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
TASK_KIND = INFRASTRUCTURE
""".format(task_id=task_id, task_lower=task_id.lower(), base=BASE)


def mathematical_body() -> str:
    return """TASK_ID = MATH-650
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = author/math-650
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = research/MATH-650/**
VALIDATIONS = autopilot_tests
TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-650
ROOT_GATE_ISSUE = 61
ROOT_GATE_MARKER = <!-- sff-autopilot:root-authorize:61:MATH-650:{base} -->
EXPECTED_PR_AUTHOR = yuezidd-eng
""".format(base=BASE)


class SourceGitHub:
    def __init__(self, records: dict[int, dict[str, object]]):
        self.records = records

    def issue(self, number: int) -> dict[str, object]:
        return self.records[number]


class ExactSmokeAuthorityTests(unittest.TestCase):
    def _dispatcher(self) -> tuple[tempfile.TemporaryDirectory[str], Dispatcher]:
        temporary = tempfile.TemporaryDirectory()
        return temporary, Dispatcher(config(Path(temporary.name), "B"))

    def _assert_nonowner_rejected(self, issue: dict[str, object], current: str = BASE) -> None:
        temporary, dispatcher = self._dispatcher()
        with temporary, \
             mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.current_head", return_value=current):
            with self.assertRaises(DispatchError):
                dispatcher._verify_contract_source_authority(issue, parse_task(str(issue["body"])))

    def test_b_authored_exact_v3_smoke_contract_is_the_only_nonowner_source(self):
        issue = source_issue()
        temporary, dispatcher = self._dispatcher()
        with temporary, \
             mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.current_head", return_value=BASE):
            task = parse_task(str(issue["body"]))
            self.assertEqual(
                dispatcher._verify_contract_source_authority(issue, task),
                CONTRACT_SOURCE_EXACT_SMOKE_V3,
            )
            encoded, digest = dispatcher._canonical_contract(issue, task)
            dispatcher.github = SourceGitHub({int(issue["number"]): issue})
            audit = parse_task(self._audit_body(task, int(issue["number"]), encoded, digest))
            restored, payload = dispatcher._read_root_contract(audit)
        self.assertEqual(restored.raw, task.raw)
        self.assertEqual(payload["source_author"], SMOKE_EXPECTED_AUTHOR)
        self.assertEqual(payload["source_issue"], issue["number"])

    def test_OWNER_AUTHORED_EXISTING_CHAINS_CONTRACT_ENCODING_UNCHANGED(self):
        body = ordinary_body()
        owner = source_issue(651, body, OWNER_A)
        temporary, dispatcher = self._dispatcher()
        with temporary:
            task = parse_task(body)
            encoded, digest = dispatcher._canonical_contract(owner, task)
        payload = {
            "source_issue": 651, "source_author": OWNER_A,
            "task_body": body, "metadata": dict(task.raw),
        }
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        self.assertEqual(encoded, base64.urlsafe_b64encode(raw).decode("ascii"))
        self.assertEqual(digest, hashlib.sha256(raw).hexdigest())

    def test_NONOWNER_ORDINARY_TASKS_REJECTED(self):
        self._assert_nonowner_rejected(source_issue(652, ordinary_body()))
        self._assert_nonowner_rejected(source_issue(653, mathematical_body()))

    def test_tampered_smoke_marker_digest_author_or_issue_number_is_rejected(self):
        valid = source_issue()
        cases = (
            source_issue(654, str(valid["body"]).replace("smoke-test-v3", "smoke-test-v2")),
            source_issue(655, str(valid["body"]).replace("SMOKE_CONTRACT_SHA256 = ", "SMOKE_CONTRACT_SHA256 = 0")),
            source_issue(656, str(valid["body"]), "other-user"),
            source_issue(0, str(valid["body"])),
        )
        for candidate in cases:
            with self.subTest(number=candidate["number"], author=candidate["author"]):
                self._assert_nonowner_rejected(candidate)

    def test_wrong_smoke_base_branch_allowlist_validation_or_pr_author_is_rejected(self):
        valid = str(source_issue()["body"])
        changes = (
            ("BASE_COMMIT = " + BASE, "BASE_COMMIT = " + ADVANCED_MAIN),
            ("TARGET_BRANCH = infra/autopilot-smoke-output-" + BASE[:12], "TARGET_BRANCH = infra/ordinary-branch"),
            ("ALLOWED_PATHS = automation/smoke-output/**", "ALLOWED_PATHS = automation/**"),
            ("VALIDATIONS = autopilot_tests", "VALIDATIONS = python_compile"),
            ("EXPECTED_PR_AUTHOR = yuezidd-eng", "EXPECTED_PR_AUTHOR = other-user"),
        )
        for index, (before, after) in enumerate(changes, start=1):
            with self.subTest(field=before.split(" = ", 1)[0]):
                self._assert_nonowner_rejected(source_issue(660 + index, valid.replace(before, after)))

    def test_stale_main_is_rejected_at_first_handoff_and_device_a_replay(self):
        source = source_issue()
        temporary = tempfile.TemporaryDirectory()
        with temporary:
            root = Path(temporary.name)
            author = Dispatcher(config(root, "B"))
            task = parse_task(str(source["body"]))
            author.github = SourceGitHub({int(source["number"]): source})
            pr = {
                "number": 700, "state": "OPEN", "isDraft": False,
                "headRefOid": HEAD, "headRefName": task.target_branch, "baseRefName": "main",
                "author": {"login": SMOKE_EXPECTED_AUTHOR},
                "headRepository": {"nameWithOwner": REPOSITORY},
            }
            with mock.patch("automation.dispatcher.fetch_and_verify"), \
                 mock.patch("automation.dispatcher.current_head", return_value=ADVANCED_MAIN):
                with self.assertRaisesRegex(DispatchError, "stale"):
                    author._create_audit_issue(task, pr, source)

            with mock.patch("automation.dispatcher.fetch_and_verify"), \
                 mock.patch("automation.dispatcher.current_head", return_value=BASE):
                encoded, digest = author._canonical_contract(source, task)
            audit_body = self._audit_body(task, int(source["number"]), encoded, digest)
            audit = parse_task(audit_body)
            audit_issue = {
                "number": 701, "body": audit_body, "author": {"login": OWNER_A},
                "labels": [
                    {"name": "agent:A-audit"}, {"name": "autopilot:queued"},
                    {"name": "canonical:forbidden"},
                ],
                "assignees": [{"login": OWNER_A}],
                "state": "OPEN",
            }
            device_a = Dispatcher(config(root, "A"))
            device_a.github = SourceGitHub({int(source["number"]): source})
            with mock.patch("automation.dispatcher.fetch_and_verify"), \
                 mock.patch("automation.dispatcher.current_head", return_value=ADVANCED_MAIN), \
                 mock.patch.object(device_a, "_claim", return_value="stale-audit"):
                with self.assertRaisesRegex(DispatchError, "stale"):
                    device_a._audit(audit_issue, audit)

    def test_self_signed_nonowner_root_contract_is_rejected(self):
        forged = source_issue(670, ordinary_body("INFRA-670"))
        task = parse_task(str(forged["body"]))
        payload = Dispatcher._contract_payload(forged, task)
        encoded, digest = Dispatcher._encode_contract_payload(payload)
        temporary, dispatcher = self._dispatcher()
        with temporary, \
             mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.current_head", return_value=BASE):
            dispatcher.github = SourceGitHub({670: forged})
            audit = parse_task(self._audit_body(task, 670, encoded, digest))
            with self.assertRaises(DispatchError):
                dispatcher._read_root_contract(audit)

    def test_live_source_author_or_number_must_match_the_hash_bound_contract(self):
        source = source_issue(672)
        task = parse_task(str(source["body"]))
        temporary, dispatcher = self._dispatcher()
        with temporary, \
             mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.current_head", return_value=BASE):
            encoded, digest = dispatcher._canonical_contract(source, task)
            audit = parse_task(self._audit_body(task, 672, encoded, digest))
            wrong_number = dict(source)
            wrong_number["number"] = 673
            dispatcher.github = SourceGitHub({672: wrong_number})
            with self.assertRaises(DispatchError):
                dispatcher._read_root_contract(audit)
            wrong_author = dict(source)
            wrong_author["author"] = {"login": OWNER_A}
            dispatcher.github = SourceGitHub({672: wrong_author})
            with self.assertRaises(DispatchError):
                dispatcher._read_root_contract(audit)

    def test_nonowner_cannot_authorize_repair_planner_or_rethlas(self):
        issue = source_issue(671, ordinary_body("INFRA-671"), SMOKE_EXPECTED_AUTHOR)
        task = parse_task(str(issue["body"]))
        temporary, dispatcher = self._dispatcher()
        with temporary:
            for action in ("B-repair", "B-planner", "A-rethlas"):
                with self.subTest(action=action), self.assertRaises(DispatchError):
                    dispatcher._verify_author_provenance(issue, task, action)

    def test_TIMERS_REMAIN_DISABLED(self):
        root = Path(__file__).resolve().parents[1]
        for name in ("install_device_a.sh", "install_device_b.sh"):
            text = (root / "automation" / name).read_text(encoding="utf-8")
            self.assertIn("enable=0", text)
            self.assertIn('if [ "$enable" -eq 1 ]; then\n        systemctl --user enable --now sff-autopilot@', text)

    @staticmethod
    def _audit_body(root, source_number: int, encoded: str, digest: str) -> str:
        return """<!-- sff-autopilot:audit-task:{source_number}:{task_id}:{head} -->
TASK_ID = {task_id}
DEVICE = A
ACCOUNT = ddd99-debug
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = audit/{task_lower}
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = audit/**
PR_NUMBER = 700
PR_HEAD = {head}
ROOT_AUTHOR_TASK_ID = {task_id}
ROOT_AUTHOR_ISSUE = {source_number}
ROOT_AUTHOR_CONTRACT_B64 = {encoded}
ROOT_AUTHOR_CONTRACT_SHA256 = {digest}
CHAIN_ID = {repository}|700|{task_id}
REPAIR_CYCLE = 0
EXPECTED_PR_AUTHOR = yuezidd-eng
""".format(
            source_number=source_number, task_id=root.task_id, task_lower=root.task_id.lower(),
            base=root.base_commit, head=HEAD, encoded=encoded, digest=digest, repository=REPOSITORY,
        )


class SequenceGitHubClient:
    """One authenticated Device-A or Device-B view of the shared fake GitHub."""

    def __init__(self, backend: "SequenceGitHub", authenticated_login: str):
        self.backend = backend
        self.authenticated_login = authenticated_login

    def create_issue(self, title: str, body: str, assignee: str, labels) -> dict[str, object]:
        return self.backend._create_issue(self.authenticated_login, title, body, assignee, labels)

    def create_pull(self, title: str, body: str, branch: str, draft: bool = True) -> dict[str, object]:
        return self.backend._create_pull(self.authenticated_login, title, body, branch, draft)

    def comment_issue(self, number: int, body: str) -> None:
        self.backend._comment_issue(self.authenticated_login, number, body)

    def __getattr__(self, name: str):
        return getattr(self.backend, name)


class SequenceGitHub:
    """Shared fake GitHub with separate immutable Device-A/B authenticated actors.

    An Issue's ``author`` is the client that created it; ``assignees`` are a
    distinct field.  The fixture deliberately rejects a shared implicit
    creator so a future test cannot accidentally model A's assignee as author.
    """

    def __init__(self, source: dict[str, object]):
        self.issues = {int(source["number"]): source}
        self.calls: list[str] = []
        self.created: list[dict[str, object]] = []
        self.comments: list[dict[str, object]] = []
        self.check_heads: list[str] = []
        self.reviewer_requests: list[int] = []
        self.review_calls: list[tuple[int, str, str, str]] = []
        self.labels: set[str] = set()
        self.pr: dict[str, object] | None = None
        self.next_issue = 701

    def client(self, authenticated_login: str) -> SequenceGitHubClient:
        if authenticated_login not in {OWNER_A, SMOKE_EXPECTED_AUTHOR}:
            raise AssertionError("unexpected fixture authenticated actor")
        return SequenceGitHubClient(self, authenticated_login)

    def issue(self, number: int) -> dict[str, object]:
        self.calls.append("source-read:{}".format(number))
        return self.issues[number]

    def issue_with_marker(self, marker: str) -> bool:
        return any(marker in str(item.get("body", "")) for item in self.issues.values())

    def issues_with_marker(self, marker: str) -> list[dict[str, object]]:
        return [item for item in self.issues.values() if marker in str(item.get("body", ""))]

    def issue_comment_with_marker(self, _number: int, marker: str) -> bool:
        return any(marker in str(comment.get("body", "")) for comment in self.comments)

    def _comment_issue(self, creator: str, number: int, body: str) -> None:
        self.comments.append({"number": number, "body": body, "user": {"login": creator}})

    def issue_comments(self, number: int) -> list[dict[str, object]]:
        return [comment for comment in self.comments if comment["number"] == number]

    def edit_issue_labels(self, number: int, add=(), remove=()) -> None:
        self.calls.append("claim-or-label:{}".format(number))
        issue = self.issues[number]
        labels = {str(item["name"]) for item in issue.get("labels", []) if isinstance(item, dict)}
        labels.update(add)
        labels.difference_update(remove)
        issue["labels"] = [{"name": name} for name in sorted(labels)]

    def pull_by_branch(self, branch: str):
        self.calls.append("pr-read-branch")
        return self.pr if self.pr is not None and self.pr["headRefName"] == branch else None

    def _create_pull(self, creator: str, _title: str, _body: str, branch: str,
                     draft: bool = True) -> dict[str, object]:
        self.calls.append("pr-create")
        self.pr = {
            "number": 700, "state": "OPEN", "isDraft": draft,
            "headRefOid": HEAD, "headRefName": branch, "baseRefName": "main",
            "author": {"login": creator},
            "headRepository": {"nameWithOwner": REPOSITORY},
        }
        return self.pr

    def pull(self, number: int) -> dict[str, object]:
        if self.pr is None or number != self.pr["number"]:
            raise AssertionError("unexpected pull request read")
        self.calls.append("pr-read")
        return self.pr

    def request_review(self, number: int, reviewer: str) -> None:
        self.calls.append("reviewer-rest")
        self.reviewer_requests.append(number)
        if reviewer != OWNER_A:
            raise AssertionError("wrong reviewer")

    def require_named_checks(self, head: str, required) -> None:
        self.calls.append("checks")
        self.check_heads.append(head)
        if tuple(required) != ("Validate research PR policy", "test"):
            raise AssertionError("wrong infrastructure checks")

    def named_checks(self, head: str) -> dict[str, dict[str, str]]:
        return {
            name: {
                "name": name, "status": "completed", "conclusion": "success",
                "head_sha": head,
            }
            for name in ("Validate research PR policy", "test")
        }

    def ready_pull(self, number: int) -> None:
        self.calls.append("ready")
        if self.pr is None or number != self.pr["number"]:
            raise AssertionError("unexpected ready")
        self.pr["isDraft"] = False

    def _create_issue(self, creator: str, title: str, body: str, assignee: str,
                      labels) -> dict[str, object]:
        if "agent:A-audit" in labels:
            self.calls.append("audit-create")
        elif "agent:A-root-gate" in labels:
            self.calls.append("root-gate-create")
        elif "agent:B-repair" in labels:
            self.calls.append("repair-create")
        else:
            self.calls.append("issue-create")
        number = self.next_issue
        self.next_issue += 1
        issue = {
            "number": number, "title": title, "body": body, "author": {"login": creator},
            "labels": [{"name": name} for name in labels], "assignees": [{"login": assignee}],
            "state": "OPEN",
        }
        self.issues[number] = issue
        self.created.append(issue)
        return {"url": "https://example.invalid/issues/{}".format(number), "number": number}

    def pull_review_with_marker(self, _number: int, marker: str) -> bool:
        return any(marker in body for _, _, body, _ in self.review_calls)

    def review_pull(self, number: int, event: str, body: str, commit_id: str) -> None:
        self.calls.append("formal-review")
        self.review_calls.append((number, event, body, commit_id))

    def pull_reviews(self, number: int) -> list[dict[str, object]]:
        states = {
            "APPROVE": "APPROVED", "REQUEST_CHANGES": "CHANGES_REQUESTED",
            "COMMENT": "COMMENTED",
        }
        return [
            {
                "id": index, "submitted_at": "2026-09-02T00:{:02d}:00Z".format(index),
                "user": {"login": OWNER_A}, "state": states[event],
                "body": body, "commit_id": commit_id,
            }
            for index, (pr_number, event, body, commit_id) in enumerate(self.review_calls, 1)
            if pr_number == number
        ]

    def label_pull(self, number: int, labels) -> None:
        self.calls.append("labels-rest")
        if self.pr is None or number != self.pr["number"]:
            raise AssertionError("unexpected label mutation")
        self.labels.update(labels)

    def pull_labels(self, number: int) -> set[str]:
        if self.pr is None or number != self.pr["number"]:
            raise AssertionError("unexpected label read")
        return set(self.labels)

    def remove_pull_label(self, number: int, label: str) -> None:
        if self.pr is None or number != self.pr["number"]:
            raise AssertionError("unexpected label removal")
        self.calls.append("labels-remove")
        self.labels.discard(label)


class ExactSmokeProductionSequenceTests(unittest.TestCase):
    def _run_sequence(self, verdict: str) -> tuple[SequenceGitHub, Dispatcher, Dispatcher, dict[str, object]]:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        source = source_issue()
        github = SequenceGitHub(source)
        device_b = Dispatcher(config(root, "B"))
        device_a = Dispatcher(config(root, "A"))
        device_b.github = github.client(SMOKE_EXPECTED_AUTHOR)
        device_a.github = github.client(OWNER_A)
        root_task = parse_task(str(source["body"]))
        author_result = {
            "verdict": "SUCCESS", "summary": "smoke fixture", "commit_message": "fixture smoke",
            "tests": [], "pr_title": "smoke", "pr_body": "fixture",
        }
        audit_result = {
            "rethlas_required": False, "verdict": verdict,
            "findings": [] if verdict == "APPROVE" else [{"path": "automation/smoke-output/proof.txt", "line": 1, "requirement": "fixture repair"}],
            "summary": "audit fixture",
        }

        def current(path, ref=None):
            if ref == "origin/main":
                return BASE
            return HEAD if Path(path) == audit_worktree else BASE

        def author_run(*_args, **_kwargs):
            github.calls.append("B-model")
            return author_result

        def audit_run(*_args, **_kwargs):
            github.calls.append("A-model")
            return audit_result

        author_worktree = root / "author-worktree"
        audit_worktree = root / "audit-worktree"
        author_worktree.mkdir()
        audit_worktree.mkdir()
        with mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.verify_base"), \
             mock.patch("automation.dispatcher.current_head", side_effect=current), \
             mock.patch("automation.dispatcher.author_worktree", return_value=author_worktree), \
             mock.patch("automation.dispatcher.audit_worktree", return_value=audit_worktree), \
             mock.patch("automation.dispatcher.ensure_safe_delta"), \
             mock.patch("automation.dispatcher.stage_and_validate"), \
             mock.patch("automation.dispatcher.commit_all", side_effect=lambda *_args: github.calls.append("commit") or HEAD), \
             mock.patch("automation.dispatcher.push", side_effect=lambda *_args: github.calls.append("push")), \
             mock.patch("automation.dispatcher.verify_remote_branch"), \
             mock.patch("automation.dispatcher.changed_paths", return_value=[]), \
             mock.patch.object(device_b, "_ensure_clean_allowed", return_value=["automation/smoke-output/proof.txt"]), \
             mock.patch.object(device_b, "_run_validations", side_effect=lambda *_args: github.calls.append("validation")), \
             mock.patch.object(device_b.codex, "run", side_effect=author_run), \
             mock.patch.object(device_a.codex, "run", side_effect=audit_run):
            # The production source is genuinely B-authored; no owner-authored
            # substitute is used anywhere in this sequence.
            device_b._validate_task_identity(source, root_task, "B-author")
            device_b._author(source, root_task, "B-author")
            audits = [item for item in github.created if "agent:A-audit" in {label["name"] for label in item["labels"]}]
            self.assertEqual(len(audits), 1)
            audit_issue = audits[0]
            audit_task = parse_task(str(audit_issue["body"]))
            device_a._validate_task_identity(audit_issue, audit_task, "A-audit")
            device_a._audit(audit_issue, audit_task)
        return github, device_b, device_a, source

    def test_REAL_B_CREATED_A_AUDIT_AUTHOR__A_AUDIT_ASSIGNEE__EXACT_GENERATED_A_AUDIT_ACCEPTED__EXACT_B_SMOKE_TWO_DEVICE_SEQUENCE__FORMAL_REVIEW_BOUND_TO_EXACT_HEAD__NO_AUTO_MERGE(self):
        github, _device_b, _device_a, source = self._run_sequence("APPROVE")
        self.assertEqual(source["author"], {"login": SMOKE_EXPECTED_AUTHOR})
        audits = [item for item in github.created if "agent:A-audit" in {label["name"] for label in item["labels"]}]
        self.assertEqual(len(audits), 1)
        self.assertEqual(audits[0]["author"], {"login": SMOKE_EXPECTED_AUTHOR})
        self.assertEqual(audits[0]["assignees"], [{"login": OWNER_A}])
        self.assertEqual(github.reviewer_requests, [700])
        self.assertTrue(all(head == HEAD for head in github.check_heads))
        self.assertEqual(len(github.review_calls), 2)
        number, event, body, commit_id = github.review_calls[0]
        self.assertEqual((number, event, commit_id), (700, "APPROVE", HEAD))
        self.assertIn(HEAD, body)
        gate_number, gate_event, gate_body, gate_commit = github.review_calls[1]
        self.assertEqual((gate_number, gate_event, gate_commit), (700, "COMMENT", HEAD))
        self.assertIn("sff-autopilot:merge-gate:v1", gate_body)
        self.assertEqual(github.labels, {"autopilot:merge-ready", "human:merge-required"})
        self.assertEqual(sum(call == "audit-create" for call in github.calls), 1)
        self.assertLess(github.calls.index("B-model"), github.calls.index("commit"))
        self.assertLess(github.calls.index("commit"), github.calls.index("push"))
        self.assertLess(github.calls.index("push"), github.calls.index("pr-create"))
        self.assertLess(github.calls.index("pr-create"), github.calls.index("reviewer-rest"))
        self.assertLess(github.calls.index("reviewer-rest"), github.calls.index("ready"))
        self.assertLess(github.calls.index("ready"), github.calls.index("audit-create"))
        self.assertLess(github.calls.index("audit-create"), github.calls.index("A-model"))
        self.assertLess(github.calls.index("A-model"), github.calls.index("formal-review"))
        self.assertLess(github.calls.index("formal-review"), github.calls.index("labels-rest"))
        self.assertFalse(any("merge" in call for call in github.calls))

    def test_smoke_request_changes_carries_exact_b_contract_through_one_bounded_repair_replay(self):
        github, device_b, device_a, source = self._run_sequence("REQUEST_CHANGES")
        repairs = [item for item in github.created if "agent:B-repair" in {label["name"] for label in item["labels"]}]
        self.assertEqual(len(repairs), 1)
        repair_issue = repairs[0]
        repair = parse_task(str(repair_issue["body"]))
        self.assertEqual(repair.raw["REPAIR_CYCLE"], "1")
        self.assertEqual(repair.base_commit, BASE)
        self.assertEqual(repair.target_branch, "infra/autopilot-smoke-output-" + BASE[:12])
        self.assertEqual(repair.allowed_paths, ("automation/smoke-output/**",))
        self.assertEqual(repair.validation_names, ("autopilot_tests",))
        self.assertEqual(repair.expected_pr_author, SMOKE_EXPECTED_AUTHOR)
        self.assertEqual(repair_issue["author"], {"login": OWNER_A})
        github.pr["headRefOid"] = "d" * 40
        with mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.current_head", return_value=BASE):
            device_b._validate_task_identity(repair_issue, repair, "B-repair")
            device_b._create_audit_issue(repair, github.pull(700), repair_issue)
        reaudits = [item for item in github.created if "agent:A-audit" in {label["name"] for label in item["labels"]}]
        self.assertEqual(len(reaudits), 2)
        re_audit = parse_task(str(reaudits[-1]["body"]))
        self.assertEqual(re_audit.raw["REPAIR_CYCLE"], "1")
        self.assertIn("ROOT_AUTHOR_CONTRACT_B64", re_audit.raw)
        self.assertEqual(source["author"], {"login": SMOKE_EXPECTED_AUTHOR})
        self.assertEqual(reaudits[-1]["author"], {"login": SMOKE_EXPECTED_AUTHOR})
        self.assertEqual(reaudits[-1]["assignees"], [{"login": OWNER_A}])
        with mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.current_head", return_value=BASE):
            device_a._validate_task_identity(reaudits[-1], re_audit, "A-audit")


class GeneratedBToAHandoffTests(unittest.TestCase):
    """Adversarial provenance tests for the two narrow B-created A handoffs."""

    def _new_audit_handoff(self, source: dict[str, object] | None = None):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        source = source or source_issue()
        github = SequenceGitHub(source)
        device_b = Dispatcher(config(root, "B"))
        device_a = Dispatcher(config(root, "A"))
        device_b.github = github.client(SMOKE_EXPECTED_AUTHOR)
        device_a.github = github.client(OWNER_A)
        source_task = parse_task(str(source["body"]))
        github.pr = {
            "number": 700, "state": "OPEN", "isDraft": False,
            "headRefOid": HEAD, "headRefName": source_task.target_branch,
            "baseRefName": "main", "author": {"login": SMOKE_EXPECTED_AUTHOR},
            "headRepository": {"nameWithOwner": REPOSITORY},
        }
        with mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.current_head", return_value=BASE):
            device_b._create_audit_issue(source_task, github.pr, source)
        audit_issue = next(
            item for item in github.created
            if "agent:A-audit" in {label["name"] for label in item["labels"]}
        )
        return github, device_b, device_a, source, audit_issue

    @staticmethod
    def _accept_audit(device_a: Dispatcher, audit_issue: dict[str, object]) -> None:
        with mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.current_head", return_value=BASE):
            device_a._validate_task_identity(
                audit_issue, parse_task(str(audit_issue["body"])), "A-audit",
            )

    def _new_root_gate_handoff(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        planner_issue = {
            "number": 720, "title": "owner planner source", "body": planner_body(),
            "author": {"login": OWNER_A},
            "labels": [
                {"name": "agent:B-planner"}, {"name": "autopilot:queued"},
                {"name": "canonical:forbidden"},
            ],
            "assignees": [{"login": SMOKE_EXPECTED_AUTHOR}], "state": "OPEN",
        }
        github = SequenceGitHub(planner_issue)
        device_b = Dispatcher(config(root, "B", planner=True))
        device_a = Dispatcher(config(root, "A"))
        device_b.github = github.client(SMOKE_EXPECTED_AUTHOR)
        device_a.github = github.client(OWNER_A)
        planner_task = parse_task(str(planner_issue["body"]))
        proposals = [ordinary_body("INFRA-{}".format(number)) for number in (654, 655, 656)]
        planner_worktree = root / "planner-worktree"
        planner_worktree.mkdir()
        result = {"verdict": "PROPOSE", "summary": "bounded fixture", "proposals": proposals}
        with mock.patch("automation.dispatcher.fetch_and_verify"), \
             mock.patch("automation.dispatcher.verify_base"), \
             mock.patch("automation.dispatcher.audit_worktree", return_value=planner_worktree), \
             mock.patch("automation.dispatcher.current_head", return_value=planner_task.base_commit), \
             mock.patch("automation.dispatcher.changed_paths", return_value=[]), \
             mock.patch.object(device_b.codex, "run", return_value=result):
            device_b._validate_task_identity(planner_issue, planner_task, "B-planner")
            device_b._planner(planner_issue, planner_task)
        root_gate_issue = next(
            item for item in github.created
            if "agent:A-root-gate" in {label["name"] for label in item["labels"]}
        )
        return github, device_b, device_a, planner_issue, root_gate_issue

    @staticmethod
    def _accept_root_gate(device_a: Dispatcher, root_gate_issue: dict[str, object]) -> None:
        device_a._validate_task_identity(
            root_gate_issue, parse_task(str(root_gate_issue["body"])), "A-root-gate",
        )

    def test_REAL_B_CREATED_A_AUDIT_AUTHOR__A_AUDIT_ASSIGNEE__EXACT_GENERATED_A_AUDIT_ACCEPTED(self):
        _github, _device_b, device_a, _source, audit_issue = self._new_audit_handoff()
        self.assertEqual(audit_issue["author"], {"login": SMOKE_EXPECTED_AUTHOR})
        self.assertEqual(audit_issue["assignees"], [{"login": OWNER_A}])
        self._accept_audit(device_a, audit_issue)

    def test_ARBITRARY_B_AUTHORED_A_AUDIT_REJECTED(self):
        github, _device_b, device_a, _source, audit_issue = self._new_audit_handoff()
        rejected = dict(audit_issue)
        rejected["number"] = 702
        rejected["body"] = str(audit_issue["body"]).replace(
            "ALLOWED_PATHS = audit/**", "ALLOWED_PATHS = automation/**", 1,
        )
        github.issues[702] = rejected
        with self.assertRaisesRegex(DispatchError, "canonical"):
            self._accept_audit(device_a, rejected)

    def test_REAL_B_CREATED_A_ROOT_GATE_AUTHOR__EXACT_GENERATED_A_ROOT_GATE_ACCEPTED(self):
        _github, _device_b, device_a, _planner, root_gate_issue = self._new_root_gate_handoff()
        self.assertEqual(root_gate_issue["author"], {"login": SMOKE_EXPECTED_AUTHOR})
        self.assertEqual(root_gate_issue["assignees"], [{"login": OWNER_A}])
        self._accept_root_gate(device_a, root_gate_issue)

    def test_ARBITRARY_B_AUTHORED_A_ROOT_GATE_REJECTED(self):
        github, _device_b, device_a, _planner, root_gate_issue = self._new_root_gate_handoff()
        rejected = dict(root_gate_issue)
        rejected["number"] = 722
        rejected["body"] = str(root_gate_issue["body"]).replace(
            "ALLOWED_PATHS = automation/**", "ALLOWED_PATHS = audit/**", 1,
        )
        github.issues[722] = rejected
        with self.assertRaises(DispatchError):
            self._accept_root_gate(device_a, rejected)

    def test_OWNER_AUTHORED_EXISTING_CHAINS_UNCHANGED(self):
        owner_source = source_issue(651, ordinary_body("INFRA-651"), OWNER_A)
        _github, device_b, device_a, source, audit_issue = self._new_audit_handoff(owner_source)
        device_b._validate_task_identity(source, parse_task(str(source["body"])), "B-author")
        self._accept_audit(device_a, audit_issue)


if __name__ == "__main__":
    unittest.main()
