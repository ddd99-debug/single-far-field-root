"""Independent real-actor and authority-transition tests.

The oracle in this module does not let a caller choose an Issue or PR author.
Every immutable creator is derived by the shared fake GitHub service from the
separate authenticated Device-A or Device-B client that performs the create.
"""
from __future__ import annotations

import ast
from collections import Counter
import copy
from contextlib import ExitStack
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from automation import smoke_test
from automation.codex_runner import Profile
from automation.dispatcher import Config, DispatchError, Dispatcher, _completion_marker
from automation.github_cli import GitHubError
from automation.labels import ALL_LABELS, LABELS
from automation.smoke_contract import issue_body
from automation.task_parser import parse_task


REPOSITORY = "ddd99-debug/single-far-field-root"
OWNER = "ddd99-debug"
DEVICE_B = "yuezidd-eng"
BASE = "1" * 40
HEAD = "2" * 40
REPAIR_HEAD = "3" * 40
MERGE = "4" * 40


def _profiles() -> dict[str, Profile]:
    modes = {
        "math_author": "workspace-write",
        "math_planner": "read-only",
        "math_audit": "read-only",
        "infra": "workspace-write",
        "mechanical": "workspace-write",
    }
    return {
        name: Profile(name, name, ("exec", name), ("probe", name), mode, False, False)
        for name, mode in modes.items()
    }


def _config(root: Path, role: str, planner: bool = False) -> Config:
    clone = root / ("clone-" + role)
    (clone / ".git").mkdir(parents=True)
    return Config(
        role, REPOSITORY, clone, OWNER if role == "A" else DEVICE_B, "gh", "codex",
        root / ("worktrees-" + role), root / ("state-" + role),
        root / ("events-" + role), 1, 2, 3, planner, False, ["disabled"],
        _profiles(), {}, {
            "MATHEMATICAL": ("Validate research PR policy",),
            "INFRASTRUCTURE": ("Validate research PR policy", "test"),
        },
    )


def _labels(*names: str) -> list[dict[str, str]]:
    return [{"name": name} for name in names]


def _label_names(item: dict[str, object]) -> set[str]:
    return {
        str(label["name"]) for label in item.get("labels", [])
        if isinstance(label, dict) and "name" in label
    }


def _math_proposal(task_id: str = "MATH-NEXT") -> str:
    return """TASK_ID = {task_id}
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {merge}
TARGET_BRANCH = author/{lower}
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = research/{task_id}/**
VALIDATIONS = autopilot_tests
TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/{task_id}
EXPECTED_PR_AUTHOR = yuezidd-eng
NEW_MATHEMATICS = CANDIDATE_ONLY
PROPOSAL = TRUE
""".format(task_id=task_id, lower=task_id.lower(), merge=MERGE)


class ActorGitHubClient:
    """One authenticated client; create authors are never caller arguments."""

    def __init__(self, backend: "ActorGitHub", authenticated_login: str):
        self.backend = backend
        self.authenticated_login = authenticated_login

    def verify_identity(self, expected_login: str) -> None:
        if expected_login != self.authenticated_login:
            raise AssertionError("dispatcher expected a different authenticated GitHub actor")

    def ensure_labels(self, names) -> None:
        self.backend.labels.update(names)

    def label_names(self) -> set[str]:
        return set(self.backend.labels)

    def label_names(self) -> set[str]:
        return set(self.backend.labels)

    def create_issue(self, title: str, body: str, assignee: str, labels) -> dict[str, object]:
        return self.backend.create_issue(
            self.authenticated_login, title, body, assignee, tuple(labels),
        )

    def issue(self, number: int) -> dict[str, object]:
        return self.backend.issue(number)

    def list_issues(self, assignee: str, labels) -> list[dict[str, object]]:
        return self.backend.list_issues(assignee, tuple(labels))

    def issue_with_marker(self, marker: str) -> bool:
        return self.backend.issue_with_marker(marker)

    def issues_with_marker(self, marker: str) -> list[dict[str, object]]:
        return self.backend.issues_with_marker(marker)

    def edit_issue_labels(self, number: int, add=(), remove=()) -> None:
        self.backend.edit_issue_labels(self.authenticated_login, number, tuple(add), tuple(remove))

    def comment_issue(self, number: int, body: str) -> None:
        self.backend.comment_issue(self.authenticated_login, number, body)

    def issue_comment_with_marker(self, number: int, marker: str) -> bool:
        return any(marker in str(comment.get("body", "")) for comment in self.backend.issue_comments(number))

    def issue_comments(self, number: int) -> list[dict[str, object]]:
        return self.backend.issue_comments(number)

    def create_pull(self, title: str, body: str, branch: str,
                    draft: bool = True) -> dict[str, object]:
        return self.backend.create_pull(
            self.authenticated_login, title, body, branch, draft,
        )

    def pull_by_branch(self, branch: str) -> dict[str, object] | None:
        return self.backend.pull_by_branch(branch)

    def pull(self, number: int) -> dict[str, object]:
        return self.backend.pull(number)

    def ready_pull(self, number: int) -> None:
        self.backend.ready_pull(self.authenticated_login, number)

    def request_review(self, number: int, reviewer: str) -> None:
        self.backend.request_review(self.authenticated_login, number, reviewer)

    def require_named_checks(self, head: str, required) -> None:
        self.backend.require_named_checks(head, tuple(required))

    def named_checks(self, head: str) -> dict[str, dict[str, str]]:
        return self.backend.named_checks(head)

    def review_pull(self, number: int, event: str, body: str, commit_id: str) -> None:
        self.backend.review_pull(
            self.authenticated_login, number, event, body, commit_id,
        )

    def pull_review_with_marker(self, number: int, marker: str) -> bool:
        return any(marker in str(review.get("body", "")) for review in self.backend.pull_reviews(number))

    def pull_reviews(self, number: int) -> list[dict[str, object]]:
        return self.backend.pull_reviews(number)

    def label_pull(self, number: int, labels) -> None:
        self.backend.label_pull(self.authenticated_login, number, tuple(labels))

    def pull_labels(self, number: int) -> set[str]:
        return self.backend.pull_labels(number)

    def remove_pull_label(self, number: int, label: str) -> None:
        self.backend.remove_pull_label(self.authenticated_login, number, label)

    def merged_pull_requests(self) -> list[dict[str, object]]:
        return self.backend.merged_pull_requests()


class ActorGitHub:
    """Shared GitHub state with immutable actor-derived authors and reviewers."""

    def __init__(self, origin_main: str = BASE):
        self.origin_main = origin_main
        self.labels = set(ALL_LABELS)
        self.issues: dict[int, dict[str, object]] = {}
        self.pulls: dict[int, dict[str, object]] = {}
        self.comments: dict[int, list[dict[str, object]]] = {}
        self.reviews: dict[int, list[dict[str, object]]] = {}
        self.branch_heads: dict[str, str] = {}
        self.worktree_heads: dict[str, str] = {}
        self.worktree_branches: dict[str, str] = {}
        self.branch_worktrees: dict[str, Path] = {}
        self.commit_heads: list[str] = []
        self.creations: list[dict[str, object]] = []
        self.mutations: list[tuple[object, ...]] = []
        self.checks: list[tuple[str, tuple[str, ...]]] = []
        self.next_issue = 1000
        self.next_pull = 2000

    def client(self, login: str) -> ActorGitHubClient:
        if login not in {OWNER, DEVICE_B}:
            raise AssertionError("fixture supports only the two authenticated devices")
        return ActorGitHubClient(self, login)

    def create_issue(self, creator: str, title: str, body: str, assignee: str,
                     labels: tuple[str, ...]) -> dict[str, object]:
        number = self.next_issue
        self.next_issue += 1
        issue = {
            "number": number, "title": title, "body": body,
            "author": {"login": creator}, "assignees": [{"login": assignee}],
            "labels": _labels(*labels), "state": "OPEN",
            "url": "https://example.invalid/issues/{}".format(number),
            "_creator": creator,
        }
        self.issues[number] = issue
        self.creations.append({"kind": "issue", "number": number, "creator": creator})
        return {"url": issue["url"], "number": number}

    def issue(self, number: int) -> dict[str, object]:
        try:
            return copy.deepcopy(self.issues[number])
        except KeyError as error:
            raise GitHubError("fixture issue does not exist") from error

    def list_issues(self, assignee: str, labels: tuple[str, ...]) -> list[dict[str, object]]:
        return [
            self.issue(number) for number, issue in sorted(self.issues.items())
            if issue.get("state") == "OPEN"
            and {str(user.get("login")) for user in issue.get("assignees", []) if isinstance(user, dict)} == {assignee}
            and set(labels).issubset(_label_names(issue))
        ]

    def issue_with_marker(self, marker: str) -> bool:
        return any(marker in str(issue.get("body", "")) for issue in self.issues.values())

    def issues_with_marker(self, marker: str) -> list[dict[str, object]]:
        return [
            self.issue(number) for number, issue in sorted(self.issues.items())
            if marker in str(issue.get("body", ""))
        ]

    def edit_issue_labels(self, actor: str, number: int, add: tuple[str, ...],
                          remove: tuple[str, ...]) -> None:
        names = _label_names(self.issues[number])
        names.update(add)
        names.difference_update(remove)
        self.issues[number]["labels"] = _labels(*sorted(names))
        self.mutations.append(("issue-labels", actor, number, add, remove))

    def comment_issue(self, creator: str, number: int, body: str) -> None:
        rows = self.comments.setdefault(number, [])
        rows.append({
            "id": len(rows) + 1, "body": body, "user": {"login": creator},
            "_creator": creator,
        })
        self.creations.append({"kind": "issue-comment", "number": number, "creator": creator})

    def issue_comments(self, number: int) -> list[dict[str, object]]:
        return copy.deepcopy(self.comments.get(number, []))

    def create_pull(self, creator: str, title: str, body: str, branch: str,
                    draft: bool) -> dict[str, object]:
        number = self.next_pull
        self.next_pull += 1
        head = self.branch_heads[branch]
        pr = {
            "number": number, "title": title, "body": body, "state": "OPEN",
            "isDraft": draft, "headRefOid": head, "headRefName": branch,
            "baseRefName": "main", "author": {"login": creator},
            "headRepository": {"nameWithOwner": REPOSITORY},
            "headRepositoryOwner": {"login": OWNER}, "labels": [],
            "mergeStateStatus": "CLEAN", "mergedAt": None, "mergeCommit": None,
            "url": "https://example.invalid/pulls/{}".format(number),
            "_creator": creator,
        }
        self.pulls[number] = pr
        self.reviews[number] = []
        self.creations.append({"kind": "pull", "number": number, "creator": creator})
        return self.pull(number)

    def pull_by_branch(self, branch: str) -> dict[str, object] | None:
        matches = [pr for pr in self.pulls.values() if pr["headRefName"] == branch and pr["state"] == "OPEN"]
        if len(matches) > 1:
            raise AssertionError("fixture has duplicate open branch PRs")
        return copy.deepcopy(matches[0]) if matches else None

    def pull(self, number: int) -> dict[str, object]:
        try:
            return copy.deepcopy(self.pulls[number])
        except KeyError as error:
            raise GitHubError("fixture pull does not exist") from error

    def ready_pull(self, actor: str, number: int) -> None:
        self.pulls[number]["isDraft"] = False
        self.mutations.append(("ready", actor, number))

    def request_review(self, actor: str, number: int, reviewer: str) -> None:
        self.mutations.append(("review-request", actor, number, reviewer))

    def require_named_checks(self, head: str, required: tuple[str, ...]) -> None:
        self.checks.append((head, required))

    def named_checks(self, head: str) -> dict[str, dict[str, str]]:
        names = {
            name for checked_head, required in self.checks
            if checked_head == head for name in required
        }
        return {
            name: {
                "name": name, "status": "completed", "conclusion": "success",
                "head_sha": head,
            }
            for name in names
        }

    def review_pull(self, creator: str, number: int, event: str, body: str,
                    commit_id: str) -> None:
        state = {
            "APPROVE": "APPROVED", "REQUEST_CHANGES": "CHANGES_REQUESTED",
            "COMMENT": "COMMENTED",
        }[event]
        rows = self.reviews[number]
        rows.append({
            "id": len(rows) + 1, "submitted_at": "2026-09-02T00:{:02d}:00Z".format(len(rows)),
            "user": {"login": creator}, "state": state, "body": body,
            "commit_id": commit_id, "_creator": creator,
        })
        self.creations.append({"kind": "review", "number": number, "creator": creator})

    def pull_reviews(self, number: int) -> list[dict[str, object]]:
        return copy.deepcopy(self.reviews.get(number, []))

    def label_pull(self, actor: str, number: int, labels: tuple[str, ...]) -> None:
        names = _label_names(self.pulls[number])
        names.update(labels)
        self.pulls[number]["labels"] = _labels(*sorted(names))
        self.mutations.append(("pull-labels", actor, number, labels))

    def pull_labels(self, number: int) -> set[str]:
        return _label_names(self.pulls[number])

    def remove_pull_label(self, actor: str, number: int, label: str) -> None:
        names = _label_names(self.pulls[number])
        names.discard(label)
        self.pulls[number]["labels"] = _labels(*sorted(names))
        self.mutations.append(("pull-unlabel", actor, number, label))

    def merged_pull_requests(self) -> list[dict[str, object]]:
        rows = [copy.deepcopy(pr) for pr in self.pulls.values() if pr["state"] == "MERGED"]
        return rows

    def merge_for_fixture(self, number: int, merge_sha: str) -> None:
        self.pulls[number]["state"] = "MERGED"
        self.pulls[number]["mergedAt"] = "2026-09-02T01:00:00Z"
        self.pulls[number]["mergeCommit"] = {"oid": merge_sha}
        self.origin_main = merge_sha

    def assert_immutable_creators_came_from_clients(self, testcase: unittest.TestCase) -> None:
        for issue in self.issues.values():
            testcase.assertEqual(issue["author"]["login"], issue["_creator"])
        for pr in self.pulls.values():
            testcase.assertEqual(pr["author"]["login"], pr["_creator"])
        for rows in self.comments.values():
            for comment in rows:
                testcase.assertEqual(comment["user"]["login"], comment["_creator"])
        for rows in self.reviews.values():
            for review in rows:
                testcase.assertEqual(review["user"]["login"], review["_creator"])


class RuntimeHarness:
    def __init__(self, root: Path, origin_main: str = BASE):
        self.root = root
        self.github = ActorGitHub(origin_main)
        self.a = Dispatcher(_config(root, "A"))
        self.b = Dispatcher(_config(root, "B", planner=True))
        self.a.github = self.github.client(OWNER)
        self.b.github = self.github.client(DEVICE_B)
        self.stack = ExitStack()

    def __enter__(self) -> "RuntimeHarness":
        self.stack.enter_context(mock.patch("automation.dispatcher.fetch_and_verify"))
        self.stack.enter_context(mock.patch("automation.dispatcher.verify_base"))
        self.stack.enter_context(mock.patch("automation.dispatcher.verify_remote_branch"))
        self.stack.enter_context(mock.patch("automation.dispatcher.ensure_safe_delta"))
        self.stack.enter_context(mock.patch("automation.dispatcher.stage_and_validate"))
        self.stack.enter_context(mock.patch("automation.dispatcher.changed_paths", return_value=[]))
        self.stack.enter_context(mock.patch("automation.dispatcher.current_head", side_effect=self._current_head))
        self.stack.enter_context(mock.patch("automation.dispatcher.author_worktree", side_effect=self._author_worktree))
        self.stack.enter_context(mock.patch("automation.dispatcher.audit_worktree", side_effect=self._audit_worktree))
        self.stack.enter_context(mock.patch("automation.dispatcher.commit_all", side_effect=self._commit))
        self.stack.enter_context(mock.patch("automation.dispatcher.push", side_effect=self._push))
        return self

    def __exit__(self, exception_type, exception, traceback) -> None:
        self.stack.close()

    def _current_head(self, repository: Path, ref: str = "HEAD") -> str:
        if ref == "origin/main":
            return self.github.origin_main
        return self.github.worktree_heads.get(str(repository), self.github.origin_main)

    def _author_worktree(self, _repository: Path, root: Path, _key: str,
                         branch: str, base: str) -> Path:
        if branch in self.github.branch_worktrees:
            return self.github.branch_worktrees[branch]
        path = root / ("fixture-" + str(len(self.github.branch_worktrees)))
        path.mkdir(parents=True, exist_ok=True)
        self.github.branch_worktrees[branch] = path
        self.github.worktree_branches[str(path)] = branch
        self.github.worktree_heads[str(path)] = self.github.branch_heads.get(branch, base)
        return path

    def _audit_worktree(self, _repository: Path, root: Path, key: str,
                        head: str) -> Path:
        path = root / ("audit-" + str(abs(hash(key))))
        path.mkdir(parents=True, exist_ok=True)
        self.github.worktree_heads[str(path)] = head
        return path

    def _commit(self, repository: Path, _message: str) -> str:
        if not self.github.commit_heads:
            raise AssertionError("test did not supply the next exact commit head")
        head = self.github.commit_heads.pop(0)
        self.github.worktree_heads[str(repository)] = head
        branch = self.github.worktree_branches[str(repository)]
        self.github.branch_heads[branch] = head
        return head

    def _push(self, repository: Path, branch: str) -> None:
        head = self.github.worktree_heads[str(repository)]
        self.github.branch_heads[branch] = head
        for pr in self.github.pulls.values():
            if pr["headRefName"] == branch and pr["state"] == "OPEN":
                pr["headRefOid"] = head


def _created_issue(github: ActorGitHub, label: str, newest: bool = True) -> dict[str, object]:
    rows = [issue for issue in github.issues.values() if label in _label_names(issue)]
    if not rows:
        raise AssertionError("expected generated issue with label " + label)
    return copy.deepcopy(rows[-1] if newest else rows[0])


def _replace_field(body: str, name: str, value: str) -> str:
    prefix = name + " = "
    lines = body.splitlines()
    matches = [index for index, line in enumerate(lines) if line.startswith(prefix)]
    if len(matches) != 1:
        raise AssertionError("fixture field was not unique: " + name)
    lines[matches[0]] = prefix + value
    return "\n".join(lines) + ("\n" if body.endswith("\n") else "")


def _prepare_verified_merged_math(harness: RuntimeHarness) -> dict[str, object]:
    """Create a valid merged-math root using only actor-bound fake clients."""
    github = harness.github
    device_a, device_b = github.client(OWNER), github.client(DEVICE_B)
    placeholder = device_b.create_issue(
        "completed root gate", "fixture root-gate provenance anchor", OWNER,
        (LABELS["A_ROOT_GATE"], LABELS["COMPLETED"], LABELS["CANONICAL_FORBIDDEN"]),
    )
    gate_number = int(placeholder["number"])
    marker = "<!-- sff-autopilot:root-authorize:v1:{}:MATH-SEED -->".format(gate_number)
    metadata = """TASK_ID = MATH-SEED
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = author/math-seed
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = research/MATH-SEED/**
VALIDATIONS = autopilot_tests
TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-SEED
ROOT_GATE_ISSUE = {gate}
ROOT_GATE_MARKER = {marker}
EXPECTED_PR_AUTHOR = yuezidd-eng
NEW_MATHEMATICS = CANDIDATE_ONLY
""".format(base=BASE, gate=gate_number, marker=marker)
    task_marker = "<!-- sff-autopilot:author-task:{}:MATH-SEED: -->".format(gate_number)
    author_body = task_marker + "\n" + metadata
    author_created = device_a.create_issue(
        "AUTOPILOT author: MATH-SEED", author_body, DEVICE_B,
        (LABELS["B_AUTHOR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
    )
    author_number = int(author_created["number"])
    author_issue = github.issue(author_number)
    root = parse_task(author_body)
    encoded, digest = harness.a._root_authorization_payload(
        gate_number, author_body, root,
    )
    device_a.comment_issue(
        gate_number,
        harness.a._root_authorization_comment(
            marker, gate_number, root, encoded, digest,
        ),
    )

    github.branch_heads[root.target_branch] = HEAD
    pr = device_b.create_pull(
        "verified mathematical fixture",
        "NEW_MATHEMATICS = CANDIDATE_ONLY\n"
        "CANONICAL_CONTROL_WRITE = FORBIDDEN\n"
        "AUTO_MERGE_MATH = FALSE\n",
        root.target_branch, draft=False,
    )
    harness.b._create_audit_issue(root, pr, author_issue)
    audit_issue = _created_issue(github, LABELS["A_AUDIT"])
    audit_task = parse_task(str(audit_issue["body"]))
    review_marker = _completion_marker(
        "audit-review", int(audit_issue["number"]), audit_task, HEAD,
    )
    device_a.review_pull(int(pr["number"]), "APPROVE", review_marker + "\nowner approved", HEAD)
    github.edit_issue_labels(
        OWNER, int(audit_issue["number"]),
        (LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"]),
        (LABELS["QUEUED"],),
    )
    github.edit_issue_labels(
        OWNER, author_number, (LABELS["COMPLETED"],), (LABELS["QUEUED"],),
    )
    github.merge_for_fixture(int(pr["number"]), MERGE)
    return {
        "root_gate_number": gate_number,
        "source_number": author_number,
        "source_issue": author_issue,
        "root": root,
        "pr_number": int(pr["number"]),
        "audit_number": int(audit_issue["number"]),
        "audit_issue": audit_issue,
        "audit_task": audit_task,
    }


def _prepare_smoke_audit(harness: RuntimeHarness) -> dict[str, object]:
    device_b = harness.github.client(DEVICE_B)
    source_created = device_b.create_issue(
        "AUTOPILOT smoke test: protected-path handoff", issue_body(BASE), DEVICE_B,
        (LABELS["B_AUTHOR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
    )
    source = harness.github.issue(int(source_created["number"]))
    task = parse_task(str(source["body"]))
    harness.github.branch_heads[task.target_branch] = HEAD
    pr = device_b.create_pull("smoke fixture", "fixture", task.target_branch, draft=False)
    harness.b._create_audit_issue(task, pr, source)
    audit = _created_issue(harness.github, LABELS["A_AUDIT"])
    return {
        "source_number": int(source["number"]), "source": source, "task": task,
        "pr_number": int(pr["number"]), "audit": audit,
    }


class _CallSiteVisitor(ast.NodeVisitor):
    def __init__(self, names: set[str]):
        self.names = names
        self.functions: list[str] = []
        self.calls: Counter[tuple[str, str]] = Counter()

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self.functions.append(node.name)
        self.generic_visit(node)
        self.functions.pop()

    def visit_Call(self, node: ast.Call) -> None:
        if (self.functions and isinstance(node.func, ast.Attribute) and
                node.func.attr in self.names):
            self.calls[(node.func.attr, self.functions[-1])] += 1
        self.generic_visit(node)


class ProductionCallSiteInventoryTests(unittest.TestCase):
    """Make every authority-bearing production call site an explicit inventory."""

    @staticmethod
    def _calls(path: Path, names: set[str]) -> Counter[tuple[str, str]]:
        visitor = _CallSiteVisitor(names)
        visitor.visit(ast.parse(path.read_text(encoding="utf-8")))
        return visitor.calls

    def test_ALL_CREATE_CALLS_AUDITED(self):
        root = Path(__file__).resolve().parents[1]
        mutation_names = {
            "create_issue", "create_pull", "request_review", "review_pull",
            "label_pull", "edit_issue_labels", "comment_issue", "ready_pull",
        }
        expected = Counter({
            ("create_issue", "_create_audit_issue"): 1,
            ("create_issue", "create_repair"): 1,
            ("create_issue", "_post_merge_planner_trigger"): 1,
            ("create_issue", "create_planner"): 1,
            ("create_issue", "create_root_gate"): 1,
            ("create_issue", "create_author_task"): 1,
            ("create_pull", "_author"): 1,
            ("request_review", "_author"): 1,
            ("ready_pull", "_author"): 1,
            ("review_pull", "_ensure_formal_review"): 1,
            ("review_pull", "_publish_merge_gate_revocation"): 1,
            ("label_pull", "_publish_merge_gate"): 1,
            ("edit_issue_labels", "_claim"): 2,
            ("edit_issue_labels", "_author"): 1,
            ("edit_issue_labels", "_planner"): 1,
            ("edit_issue_labels", "_root_gate"): 1,
            ("edit_issue_labels", "_set_issue_state"): 1,
            ("comment_issue", "_ensure_exact_comment"): 1,
            ("comment_issue", "_comment_once"): 1,
        })
        self.assertEqual(
            self._calls(root / "automation" / "dispatcher.py", mutation_names),
            expected,
        )
        self.assertEqual(
            self._calls(root / "automation" / "smoke_test.py", mutation_names),
            Counter({("create_issue", "main"): 1}),
        )

    def test_authority_helper_callsite_inventory(self):
        root = Path(__file__).resolve().parents[1]
        names = {
            "_canonical_contract", "_decode_contract", "_verify_author_provenance",
            "_create_audit_issue", "_create_repair_issue", "_post_merge_planner_trigger",
            "_planner", "_root_gate", "_audit",
        }
        expected = Counter({
            ("_canonical_contract", "_root_handoff"): 1,
            ("_canonical_contract", "_verify_generated_audit_handoff"): 1,
            ("_canonical_contract", "_verify_repair_source_audit"): 1,
            ("_canonical_contract", "_approved_root_for_merged_pr"): 1,
            ("_decode_contract", "_read_root_contract"): 1,
            ("_decode_contract", "_root_handoff"): 1,
            ("_verify_author_provenance", "_validate_task_identity"): 1,
            ("_create_audit_issue", "_author"): 1,
            ("_create_repair_issue", "_audit"): 1,
            ("_post_merge_planner_trigger", "_run_once_locked"): 1,
            ("_planner", "_dispatch_one"): 1,
            ("_root_gate", "_dispatch_one"): 1,
            ("_audit", "_dispatch_one"): 1,
        })
        self.assertEqual(
            self._calls(root / "automation" / "dispatcher.py", names), expected,
        )


class ProductionEntryTransitionTests(unittest.TestCase):
    def test_authenticated_device_identities_are_fixed(self):
        for role, wrong_login in (("A", DEVICE_B), ("B", OWNER)):
            with self.subTest(role=role), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                configuration = _config(root, role, planner=(role == "B"))
                object.__setattr__(configuration, "github_login", wrong_login)
                dispatcher = Dispatcher(configuration)
                dispatcher.github = ActorGitHub().client(wrong_login)
                with mock.patch("automation.dispatcher.fetch_and_verify"):
                    with self.assertRaisesRegex(DispatchError, "fixed authenticated"):
                        dispatcher.verify_environment()

    def test_SMOKE_FULL_ENTRY_TEST_and_REAL_ACTOR_MATRIX_TEST(self):
        with tempfile.TemporaryDirectory() as temporary, RuntimeHarness(Path(temporary)) as harness:
            github = harness.github
            with mock.patch.object(smoke_test.Config, "from_toml", return_value=harness.b.config), \
                 mock.patch.object(smoke_test, "GitHubCLI", return_value=github.client(DEVICE_B)), \
                 mock.patch.object(smoke_test, "fetch_and_verify"), \
                 mock.patch.object(smoke_test, "current_head", return_value=BASE):
                self.assertEqual(smoke_test.main(["--config", "fixture.toml"]), 0)
            source_created = _created_issue(github, LABELS["B_AUTHOR"], newest=False)
            github.commit_heads = [HEAD]
            author_result = {
                "verdict": "SUCCESS", "summary": "smoke", "commit_message": "smoke fixture",
                "tests": [], "pr_title": "smoke fixture", "pr_body": "fixture",
            }
            audit_result = {
                "verdict": "APPROVE", "summary": "approved", "findings": [],
                "rethlas_required": False,
            }
            with mock.patch.object(harness.b, "_ensure_clean_allowed", return_value=["automation/smoke-output/proof.txt"]), \
                 mock.patch.object(harness.b, "_run_validations"), \
                 mock.patch.object(harness.b.codex, "run", return_value=author_result), \
                 mock.patch.object(harness.a.codex, "run", return_value=audit_result):
                self.assertEqual(harness.b.run_once(), 0)
                self.assertEqual(harness.a.run_once(), 0)

            source = github.issue(int(source_created["number"]))
            audit = _created_issue(github, LABELS["A_AUDIT"])
            pr = next(iter(github.pulls.values()))
            self.assertEqual(source["author"]["login"], DEVICE_B)
            self.assertEqual(audit["author"]["login"], DEVICE_B)
            self.assertEqual(audit["assignees"], [{"login": OWNER}])
            self.assertEqual(pr["author"]["login"], DEVICE_B)
            self.assertEqual(pr["state"], "OPEN")
            self.assertIsNone(pr["mergedAt"])
            reviews = github.pull_reviews(int(pr["number"]))
            self.assertEqual(len(reviews), 2)
            self.assertEqual(reviews[0]["user"]["login"], OWNER)
            self.assertEqual(reviews[0]["commit_id"], HEAD)
            self.assertEqual(reviews[0]["state"], "APPROVED")
            self.assertEqual(reviews[1]["state"], "COMMENTED")
            self.assertIn("sff-autopilot:merge-gate:v1", str(reviews[1]["body"]))
            self.assertEqual(_label_names(pr), {LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"]})
            self.assertEqual(_label_names(audit), {
                LABELS["A_AUDIT"], LABELS["CANONICAL_FORBIDDEN"],
                LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"],
            })
            self.assertTrue(all(head == HEAD for head, _checks in github.checks))
            self.assertIn(("review-request", DEVICE_B, int(pr["number"]), OWNER), github.mutations)
            self.assertFalse(any(mutation[0] == "merge" for mutation in github.mutations))
            github.assert_immutable_creators_came_from_clients(self)

    def test_authority_mutation_during_author_run_fails_before_publication(self):
        cases = (
            "creator", "assignee", "labels", "marker", "source_issue",
            "contract_digest", "base_sha", "branch",
        )
        for case in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary, \
                 RuntimeHarness(Path(temporary)) as harness:
                created = harness.github.client(DEVICE_B).create_issue(
                    "AUTOPILOT smoke test: protected-path handoff", issue_body(BASE), DEVICE_B,
                    (LABELS["B_AUTHOR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
                )
                number = int(created["number"])
                harness.github.commit_heads = [HEAD]

                def mutate_live_source(*_arguments, **_keywords):
                    live = harness.github.issues[number]
                    if case == "creator":
                        live["author"] = {"login": "intruder"}
                    elif case == "assignee":
                        live["assignees"] = [{"login": OWNER}]
                    elif case == "labels":
                        live["labels"] = list(live["labels"]) + [{"name": LABELS["BLOCKED"]}]
                    elif case == "marker":
                        live["body"] = str(live["body"]).replace(
                            "sff-autopilot:smoke-test-v3:", "sff-autopilot:smoke-copy-v3:", 1,
                        )
                    elif case == "source_issue":
                        live["number"] = number + 100
                    elif case == "contract_digest":
                        live["body"] = _replace_field(
                            str(live["body"]), "SMOKE_CONTRACT_SHA256", "0" * 64,
                        )
                    elif case == "base_sha":
                        live["body"] = _replace_field(str(live["body"]), "BASE_COMMIT", "5" * 40)
                    elif case == "branch":
                        live["body"] = _replace_field(
                            str(live["body"]), "TARGET_BRANCH", "infra/forged-during-run",
                        )
                    return {
                        "verdict": "SUCCESS", "summary": "stale", "commit_message": "local only",
                        "tests": [], "pr_title": "must not publish", "pr_body": "must not publish",
                    }

                with mock.patch.object(
                         harness.b, "_ensure_clean_allowed",
                         return_value=["automation/smoke-output/proof.txt"],
                     ), mock.patch.object(harness.b, "_run_validations"), \
                     mock.patch.object(harness.b.codex, "run", side_effect=mutate_live_source), \
                     mock.patch("automation.dispatcher.push") as publish:
                    self.assertEqual(harness.b.run_once(), 1)
                publish.assert_not_called()
                self.assertFalse(harness.github.pulls)
                self.assertFalse(any(
                    LABELS["A_AUDIT"] in _label_names(issue)
                    for issue in harness.github.issues.values()
                ))

    def test_PLANNER_ROOT_GATE_FULL_ENTRY_TEST(self):
        with tempfile.TemporaryDirectory() as temporary, RuntimeHarness(Path(temporary), MERGE) as harness:
            context = _prepare_verified_merged_math(harness)
            proposals = [_math_proposal("MATH-NEXT-{}".format(index)) for index in range(1, 4)]
            with mock.patch.object(harness.b.codex, "run", return_value={
                     "verdict": "PROPOSE", "summary": "bounded", "proposals": proposals,
                 }):
                self.assertEqual(harness.b.run_once(), 0)
                planner = _created_issue(harness.github, LABELS["B_PLANNER"])
                self.assertEqual(planner["author"]["login"], DEVICE_B)
                self.assertEqual(planner["assignees"], [{"login": DEVICE_B}])
            planner_task = parse_task(str(planner["body"]))
            bound = harness.b._bind_auto_chain_proposals(proposals, planner_task)
            with mock.patch.object(harness.a.codex, "run", return_value={
                     "verdict": "AUTHORIZE", "summary": "owner authorized",
                     "proposals": [bound[0]],
                }):
                self.assertEqual(harness.a.run_once(), 0)
                # The historical merged fixture carries pre-gate advisory
                # labels.  Device A first revokes that stale pair, then handles
                # the queued root gate on the next bounded cycle.
                self.assertEqual(harness.a.run_once(), 0)

            root_gate = _created_issue(harness.github, LABELS["A_ROOT_GATE"])
            author_tasks = [
                issue for issue in harness.github.issues.values()
                if LABELS["B_AUTHOR"] in _label_names(issue)
                and int(issue["number"]) != context["source_number"]
            ]
            self.assertEqual(len(author_tasks), 1)
            authorized = author_tasks[0]
            self.assertEqual(root_gate["author"]["login"], DEVICE_B)
            self.assertEqual(root_gate["assignees"], [{"login": OWNER}])
            self.assertEqual(authorized["author"]["login"], OWNER)
            self.assertEqual(authorized["assignees"], [{"login": DEVICE_B}])
            authorization_comments = [
                comment for comment in harness.github.issue_comments(int(root_gate["number"]))
                if "sff-autopilot:root-authorize:" in str(comment.get("body", ""))
            ]
            self.assertEqual(len(authorization_comments), 1)
            self.assertEqual(authorization_comments[0]["user"]["login"], OWNER)
            self.assertIn("MERGED_PR = {}".format(context["pr_number"]), str(planner["body"]))
            self.assertIn("MERGED_PR_HEAD = " + HEAD, str(planner["body"]))
            self.assertIn("MERGE_SHA = " + MERGE, str(planner["body"]))
            self.assertEqual(_label_names(planner), {
                LABELS["B_PLANNER"], LABELS["COMPLETED"], LABELS["CANONICAL_FORBIDDEN"],
            })
            self.assertEqual(_label_names(root_gate), {
                LABELS["A_ROOT_GATE"], LABELS["COMPLETED"], LABELS["CANONICAL_FORBIDDEN"],
            })
            harness.github.assert_immutable_creators_came_from_clients(self)

    def test_REPAIR_REAUDIT_FULL_ENTRY_TEST(self):
        with tempfile.TemporaryDirectory() as temporary, RuntimeHarness(Path(temporary)) as harness:
            github = harness.github
            source_created = github.client(DEVICE_B).create_issue(
                "AUTOPILOT smoke test: protected-path handoff", issue_body(BASE), DEVICE_B,
                (LABELS["B_AUTHOR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
            )
            github.commit_heads = [HEAD, REPAIR_HEAD]
            author_results = [
                {
                    "verdict": "SUCCESS", "summary": "smoke", "commit_message": "smoke fixture",
                    "tests": [], "pr_title": "smoke fixture", "pr_body": "fixture",
                },
                {
                    "verdict": "SUCCESS", "summary": "repair", "commit_message": "repair fixture",
                    "tests": [], "pr_title": "repair fixture", "pr_body": "fixture",
                },
            ]
            audit_result = {
                "verdict": "REQUEST_CHANGES", "summary": "repair required",
                "findings": [{
                    "path": "automation/smoke-output/proof.txt", "line": 1,
                    "requirement": "bounded fixture repair",
                }], "rethlas_required": False,
            }
            with mock.patch.object(harness.b, "_ensure_clean_allowed", return_value=["automation/smoke-output/proof.txt"]), \
                 mock.patch.object(harness.b, "_run_validations"), \
                 mock.patch.object(harness.b.codex, "run", side_effect=author_results), \
                 mock.patch.object(harness.a.codex, "run", return_value=audit_result):
                self.assertEqual(harness.b.run_once(), 0)
                self.assertEqual(harness.a.run_once(), 0)
                repair = _created_issue(github, LABELS["B_REPAIR"])
                self.assertEqual(repair["author"]["login"], OWNER)
                self.assertEqual(repair["assignees"], [{"login": DEVICE_B}])
                self.assertEqual(harness.b.run_once(), 0)

            audits = [issue for issue in github.issues.values() if LABELS["A_AUDIT"] in _label_names(issue)]
            self.assertEqual(len(audits), 2)
            re_audit = audits[-1]
            self.assertEqual(re_audit["author"]["login"], DEVICE_B)
            self.assertEqual(re_audit["assignees"], [{"login": OWNER}])
            self.assertIn("PR_HEAD = " + REPAIR_HEAD, str(re_audit["body"]))
            self.assertIn("REPAIR_CYCLE = 1", str(re_audit["body"]))
            self.assertEqual(github.pulls[next(iter(github.pulls))]["headRefOid"], REPAIR_HEAD)
            self.assertEqual(github.issue(int(source_created["number"]))["author"]["login"], DEVICE_B)
            github.assert_immutable_creators_came_from_clients(self)


class AuthorityMutationMatrixTests(unittest.TestCase):
    """Every mutable authority dimension is changed independently and rejected."""

    def test_audit_transition_authority_mutation_matrix(self):
        cases = (
            "creator", "assignee", "labels", "title", "marker", "source_issue",
            "source_author", "contract_digest", "base_sha", "pr_number", "pr_head",
            "task_branch", "pr_branch", "pr_author",
        )
        for case in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary, \
                 RuntimeHarness(Path(temporary)) as harness:
                context = _prepare_smoke_audit(harness)
                candidate = copy.deepcopy(context["audit"])
                if case == "creator":
                    candidate["author"] = {"login": "intruder"}
                elif case == "assignee":
                    candidate["assignees"] = [{"login": DEVICE_B}]
                elif case == "labels":
                    candidate["labels"] = list(candidate["labels"]) + [{"name": "forged:authority"}]
                elif case == "title":
                    candidate["title"] = "copied audit"
                elif case == "marker":
                    candidate["body"] = str(candidate["body"]).replace(
                        "sff-autopilot:audit-task:", "sff-autopilot:audit-copy:", 1,
                    )
                elif case == "source_issue":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "ROOT_AUTHOR_ISSUE",
                        str(int(context["source_number"]) + 100),
                    )
                elif case == "source_author":
                    harness.github.issues[int(context["source_number"])]["author"] = {"login": "intruder"}
                elif case == "contract_digest":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "ROOT_AUTHOR_CONTRACT_SHA256", "0" * 64,
                    )
                elif case == "base_sha":
                    candidate["body"] = _replace_field(str(candidate["body"]), "BASE_COMMIT", "5" * 40)
                elif case == "pr_number":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "PR_NUMBER", str(int(context["pr_number"]) + 1),
                    )
                elif case == "pr_head":
                    candidate["body"] = _replace_field(str(candidate["body"]), "PR_HEAD", "5" * 40)
                elif case == "task_branch":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "TARGET_BRANCH", "audit/forged-branch",
                    )
                elif case == "pr_branch":
                    harness.github.pulls[int(context["pr_number"])]["headRefName"] = "infra/forged-branch"
                elif case == "pr_author":
                    harness.github.pulls[int(context["pr_number"])]["author"] = {"login": "intruder"}
                task = parse_task(str(candidate["body"]))
                with self.assertRaises((DispatchError, GitHubError)):
                    harness.a._validate_task_identity(candidate, task, "A-audit")

    def test_planner_transition_authority_mutation_matrix(self):
        cases = (
            "creator", "assignee", "labels", "title", "marker", "source_issue",
            "source_author", "contract_digest", "base_sha", "pr_number", "pr_head_field",
            "task_branch", "root_task", "live_pr_head", "live_pr_branch",
            "pr_author", "review_commit_id", "review_state",
        )
        for case in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary, \
                 RuntimeHarness(Path(temporary), MERGE) as harness:
                context = _prepare_verified_merged_math(harness)
                harness.b._post_merge_planner_trigger()
                candidate = _created_issue(harness.github, LABELS["B_PLANNER"])
                if case == "creator":
                    candidate["author"] = {"login": "intruder"}
                elif case == "assignee":
                    candidate["assignees"] = [{"login": OWNER}]
                elif case == "labels":
                    candidate["labels"] = list(candidate["labels"]) + [{"name": LABELS["BLOCKED"]}]
                elif case == "title":
                    candidate["title"] = "copied planner"
                elif case == "marker":
                    candidate["body"] = str(candidate["body"]).replace(
                        "post-merge-planner:v2:", "post-merge-planner:v3:", 1,
                    )
                elif case == "source_issue":
                    source = harness.github.issues[int(context["source_number"])]
                    source["body"] = str(source["body"]) + "\nchanged after approval\n"
                elif case == "source_author":
                    harness.github.issues[int(context["source_number"])]["author"] = {"login": DEVICE_B}
                elif case == "contract_digest":
                    audit = harness.github.issues[int(context["audit_number"])]
                    audit["body"] = _replace_field(
                        str(audit["body"]), "ROOT_AUTHOR_CONTRACT_SHA256", "0" * 64,
                    )
                elif case == "base_sha":
                    candidate["body"] = _replace_field(str(candidate["body"]), "BASE_COMMIT", "5" * 40)
                elif case == "pr_number":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "MERGED_PR", str(int(context["pr_number"]) + 1),
                    )
                elif case == "pr_head_field":
                    candidate["body"] = _replace_field(str(candidate["body"]), "MERGED_PR_HEAD", "5" * 40)
                elif case == "task_branch":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "TARGET_BRANCH", "infra/copied-planner",
                    )
                elif case == "root_task":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "ROOT_AUTHOR_TASK_ID", "MATH-FORGED",
                    )
                elif case == "live_pr_head":
                    harness.github.pulls[int(context["pr_number"])]["headRefOid"] = "5" * 40
                elif case == "live_pr_branch":
                    harness.github.pulls[int(context["pr_number"])]["headRefName"] = "author/forged"
                elif case == "pr_author":
                    harness.github.pulls[int(context["pr_number"])]["author"] = {"login": "intruder"}
                elif case == "review_commit_id":
                    harness.github.reviews[int(context["pr_number"])][-1]["commit_id"] = "5" * 40
                elif case == "review_state":
                    harness.github.reviews[int(context["pr_number"])][-1]["state"] = "DISMISSED"
                task = parse_task(str(candidate["body"]))
                with self.assertRaises((DispatchError, GitHubError)):
                    harness.b._validate_task_identity(candidate, task, "B-planner")

    def test_repair_transition_authority_mutation_matrix(self):
        cases = (
            "creator", "assignee", "labels", "title", "marker", "review_marker",
            "source_issue", "source_author", "source_audit_issue", "contract_digest",
            "base_sha", "pr_number", "pr_head", "branch", "pr_author",
            "review_commit_id", "review_state",
        )
        for case in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary, \
                 RuntimeHarness(Path(temporary)) as harness:
                context = _prepare_smoke_audit(harness)
                audit = context["audit"]
                audit_task = parse_task(str(audit["body"]))
                owner = harness.github.client(OWNER)
                review_marker = _completion_marker(
                    "audit-review", int(audit["number"]), audit_task, HEAD,
                )
                findings = [{
                    "path": "automation/smoke-output/proof.txt", "line": 1,
                    "requirement": "bounded repair",
                }]
                owner.review_pull(
                    int(context["pr_number"]), "REQUEST_CHANGES",
                    harness.a._audit_review_body(review_marker, {
                        "summary": "repair required", "findings": findings,
                    }), HEAD,
                )
                harness.a._create_repair_issue(
                    audit, audit_task, harness.github.pull(int(context["pr_number"])),
                    {"findings": findings},
                )
                candidate = _created_issue(harness.github, LABELS["B_REPAIR"])
                if case == "creator":
                    candidate["author"] = {"login": "intruder"}
                elif case == "assignee":
                    candidate["assignees"] = [{"login": OWNER}]
                elif case == "labels":
                    candidate["labels"] = list(candidate["labels"]) + [{"name": LABELS["MERGE_READY"]}]
                elif case == "title":
                    candidate["title"] = "copied repair"
                elif case == "marker":
                    candidate["body"] = str(candidate["body"]).replace(
                        "sff-autopilot:repair-task:", "sff-autopilot:repair-copy:", 1,
                    )
                elif case == "review_marker":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "SOURCE_AUDIT_REVIEW_MARKER",
                        "<!-- sff-autopilot:audit-review:1:FORGED:" + HEAD + " -->",
                    )
                elif case == "source_issue":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "ROOT_AUTHOR_ISSUE",
                        str(int(context["source_number"]) + 100),
                    )
                elif case == "source_author":
                    harness.github.issues[int(context["source_number"])]["author"] = {"login": "intruder"}
                elif case == "source_audit_issue":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "SOURCE_AUDIT_ISSUE",
                        str(int(audit["number"]) + 100),
                    )
                elif case == "contract_digest":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "ROOT_AUTHOR_CONTRACT_SHA256", "0" * 64,
                    )
                elif case == "base_sha":
                    candidate["body"] = _replace_field(str(candidate["body"]), "BASE_COMMIT", "5" * 40)
                elif case == "pr_number":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "PR_NUMBER", str(int(context["pr_number"]) + 1),
                    )
                elif case == "pr_head":
                    candidate["body"] = _replace_field(str(candidate["body"]), "PR_HEAD", "5" * 40)
                elif case == "branch":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "TARGET_BRANCH", "infra/forged-repair",
                    )
                elif case == "pr_author":
                    harness.github.pulls[int(context["pr_number"])]["author"] = {"login": "intruder"}
                elif case == "review_commit_id":
                    harness.github.reviews[int(context["pr_number"])][-1]["commit_id"] = "5" * 40
                elif case == "review_state":
                    harness.github.reviews[int(context["pr_number"])][-1]["state"] = "DISMISSED"
                task = parse_task(str(candidate["body"]))
                with self.assertRaises((DispatchError, GitHubError)):
                    harness.b._validate_task_identity(candidate, task, "B-repair")

    def test_root_gate_transition_authority_mutation_matrix(self):
        cases = (
            "creator", "assignee", "labels", "title", "marker", "source_issue",
            "source_author", "base_sha", "branch", "pr_author",
            "review_commit_id", "review_state",
        )
        for case in cases:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temporary, \
                 RuntimeHarness(Path(temporary), MERGE) as harness:
                context = _prepare_verified_merged_math(harness)
                proposals = [_math_proposal("MATH-MATRIX-{}".format(index)) for index in range(1, 4)]
                with mock.patch.object(harness.b.codex, "run", return_value={
                    "verdict": "PROPOSE", "summary": "bounded", "proposals": proposals,
                }):
                    self.assertEqual(harness.b.run_once(), 0)
                planner = _created_issue(harness.github, LABELS["B_PLANNER"])
                candidate = _created_issue(harness.github, LABELS["A_ROOT_GATE"])
                if case == "creator":
                    candidate["author"] = {"login": "intruder"}
                elif case == "assignee":
                    candidate["assignees"] = [{"login": DEVICE_B}]
                elif case == "labels":
                    candidate["labels"] = list(candidate["labels"]) + [{"name": LABELS["BLOCKED"]}]
                elif case == "title":
                    candidate["title"] = "copied root gate"
                elif case == "marker":
                    candidate["body"] = str(candidate["body"]).replace(
                        "sff-autopilot:root-gate-task:", "sff-autopilot:root-gate-copy:", 1,
                    )
                elif case == "source_issue":
                    candidate["body"] = str(candidate["body"]).replace(
                        "root-gate-task:{}:".format(planner["number"]),
                        "root-gate-task:{}:".format(int(planner["number"]) + 100), 1,
                    )
                elif case == "source_author":
                    harness.github.issues[int(context["source_number"])]["author"] = {"login": DEVICE_B}
                elif case == "base_sha":
                    candidate["body"] = _replace_field(str(candidate["body"]), "BASE_COMMIT", "5" * 40)
                elif case == "branch":
                    candidate["body"] = _replace_field(
                        str(candidate["body"]), "TARGET_BRANCH", "root/forged-gate",
                    )
                elif case == "pr_author":
                    harness.github.pulls[int(context["pr_number"])]["author"] = {"login": "intruder"}
                elif case == "review_commit_id":
                    harness.github.reviews[int(context["pr_number"])][-1]["commit_id"] = "5" * 40
                elif case == "review_state":
                    harness.github.reviews[int(context["pr_number"])][-1]["state"] = "DISMISSED"
                task = parse_task(str(candidate["body"]))
                with self.assertRaises((DispatchError, GitHubError)):
                    harness.a._validate_task_identity(candidate, task, "A-root-gate")


if __name__ == "__main__":
    unittest.main()
