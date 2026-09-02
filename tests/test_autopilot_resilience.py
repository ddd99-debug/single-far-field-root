"""Independent cold-restart and authority-closure oracle.

Every injected ``ProcessCrash`` escapes the dispatcher's normal error path.
Recovery always constructs a new Dispatcher against the same durable GitHub
service, ledger files, worktree heads, and branch state; no test resumes the
interrupted Python object.
"""
from __future__ import annotations

from collections import Counter
import copy
from contextlib import ExitStack
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from automation.codex_runner import Profile
from automation.dispatcher import Config, DispatchError, Dispatcher, _completion_marker
from automation.github_cli import GitHubError
from automation.labels import ALL_LABELS, LABELS
from automation.smoke_contract import issue_body as smoke_issue_body
from automation.state_machine import JobLedger, JobRecord, StateError
from automation.task_parser import parse_task


REPOSITORY = "ddd99-debug/single-far-field-root"
OWNER = "ddd99-debug"
DEVICE_B = "yuezidd-eng"
BASE = "1" * 40
HEAD = "2" * 40
REPAIR_HEAD = "3" * 40
MERGE = "4" * 40
OTHER_HEAD = "5" * 40


def _profiles() -> dict[str, Profile]:
    modes = {
        "math_author": "workspace-write", "math_planner": "read-only",
        "math_audit": "read-only", "infra": "workspace-write",
        "mechanical": "workspace-write",
    }
    return {
        name: Profile(name, name, ("exec", name), ("probe", name), mode, False, False)
        for name, mode in modes.items()
    }


def _config(root: Path, role: str, planner: bool = False) -> Config:
    clone = root / ("clone-" + role)
    (clone / ".git").mkdir(parents=True, exist_ok=True)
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
        str(label.get("name")) for label in item.get("labels", [])
        if isinstance(label, dict)
    }


class ProcessCrash(BaseException):
    """Model abrupt process death, not an application exception."""


class CutPoint:
    def __init__(self) -> None:
        self.stage: str | None = None
        self.when = "after"
        self.fired = False

    def arm(self, stage: str, when: str = "after") -> None:
        self.stage, self.when, self.fired = stage, when, False

    def clear(self) -> None:
        self.stage = None

    def around(self, stage: str, operation):
        if self.stage == stage and not self.fired and self.when == "before":
            self.fired = True
            raise ProcessCrash(stage)
        value = operation()
        if self.stage == stage and not self.fired and self.when == "after":
            self.fired = True
            raise ProcessCrash(stage)
        return value


class DurableGitHubClient:
    def __init__(self, backend: "DurableGitHub", login: str):
        self.backend, self.login = backend, login

    def verify_identity(self, expected: str) -> None:
        if expected != self.login:
            raise GitHubError("wrong fixture identity")

    def ensure_labels(self, names) -> None:
        self.backend.labels.update(names)

    def label_names(self) -> set[str]:
        return set(self.backend.labels)

    def create_issue(self, title: str, body: str, assignee: str, labels):
        return self.backend.create_issue(self.login, title, body, assignee, tuple(labels))

    def issue(self, number: int):
        return self.backend.issue(number)

    def issues_with_marker(self, marker: str):
        return self.backend.issues_with_marker(marker)

    def issue_with_marker(self, marker: str) -> bool:
        return bool(self.issues_with_marker(marker))

    def list_issues(self, assignee: str, labels):
        return self.backend.list_issues(assignee, tuple(labels))

    def edit_issue_labels(self, number: int, add=(), remove=()) -> None:
        self.backend.edit_issue_labels(self.login, number, tuple(add), tuple(remove))

    def comment_issue(self, number: int, body: str) -> None:
        self.backend.comment_issue(self.login, number, body)

    def issue_comments(self, number: int):
        return self.backend.issue_comments(number)

    def issue_comment_with_marker(self, number: int, marker: str) -> bool:
        return any(marker in str(row.get("body", "")) for row in self.issue_comments(number))

    def create_pull(self, title: str, body: str, branch: str, draft: bool = True):
        return self.backend.create_pull(self.login, title, body, branch, draft)

    def pull_by_branch(self, branch: str):
        return self.backend.pull_by_branch(branch)

    def pull(self, number: int):
        return self.backend.pull(number)

    def request_review(self, number: int, reviewer: str) -> None:
        self.backend.request_review(self.login, number, reviewer)

    def require_named_checks(self, head: str, required) -> None:
        self.backend.checks.append((head, tuple(required)))

    def named_checks(self, head: str):
        names = {
            name for recorded_head, required in self.backend.checks
            if recorded_head == head for name in required
        }
        return {
            name: {
                "name": name, "status": "completed", "conclusion": "success",
                "head_sha": head,
            }
            for name in names
        }

    def ready_pull(self, number: int) -> None:
        self.backend.ready_pull(self.login, number)

    def review_pull(self, number: int, event: str, body: str, commit_id: str) -> None:
        self.backend.review_pull(self.login, number, event, body, commit_id)

    def pull_reviews(self, number: int):
        return self.backend.pull_reviews(number)

    def pull_review_with_marker(self, number: int, marker: str) -> bool:
        return any(marker in str(row.get("body", "")) for row in self.pull_reviews(number))

    def label_pull(self, number: int, labels) -> None:
        self.backend.label_pull(self.login, number, tuple(labels))

    def pull_labels(self, number: int) -> set[str]:
        return _label_names(self.backend.pull(number))

    def remove_pull_label(self, number: int, label: str) -> None:
        self.backend.remove_pull_label(self.login, number, label)

    def merged_pull_requests(self, limit: int = 100):
        return self.backend.merged_pull_requests(limit)


class DurableGitHub:
    """Durable shared service; immutable actors come only from clients."""

    def __init__(self, cut: CutPoint):
        self.cut = cut
        self.labels = set(ALL_LABELS)
        self.issues: dict[int, dict[str, object]] = {}
        self.comments: dict[int, list[dict[str, object]]] = {}
        self.pulls: dict[int, dict[str, object]] = {}
        self.reviews: dict[int, list[dict[str, object]]] = {}
        self.branch_heads: dict[str, str] = {}
        self.main = BASE
        self.next_issue, self.next_pull = 100, 200
        self.creations: Counter[str] = Counter()
        self.mutations: Counter[str] = Counter()
        self.checks: list[tuple[str, tuple[str, ...]]] = []
        self.requested_reviewers: set[tuple[int, str]] = set()

    def client(self, login: str) -> DurableGitHubClient:
        if login not in {OWNER, DEVICE_B}:
            raise AssertionError("unexpected fixture actor")
        return DurableGitHubClient(self, login)

    @staticmethod
    def _creation_stage(labels: tuple[str, ...]) -> str:
        mapping = {
            LABELS["A_AUDIT"]: "audit", LABELS["B_REPAIR"]: "repair",
            LABELS["B_PLANNER"]: "planner", LABELS["A_ROOT_GATE"]: "root-gate",
            LABELS["B_AUTHOR"]: "author",
        }
        return "issue-create:" + next(mapping[label] for label in mapping if label in labels)

    def create_issue(self, creator: str, title: str, body: str, assignee: str,
                     labels: tuple[str, ...]):
        stage = self._creation_stage(labels)

        def effect():
            number = self.next_issue
            self.next_issue += 1
            self.issues[number] = {
                "number": number, "title": title, "body": body,
                "author": {"login": creator}, "assignees": [{"login": assignee}],
                "labels": _labels(*labels), "state": "OPEN",
                "url": "https://example.invalid/issues/{}".format(number),
            }
            self.creations[stage] += 1
            return {"number": number, "url": self.issues[number]["url"]}

        return self.cut.around(stage, effect)

    def add_issue(self, creator: str, title: str, body: str, assignee: str,
                  labels: tuple[str, ...]) -> dict[str, object]:
        saved = self.cut.stage
        self.cut.clear()
        try:
            return self.create_issue(creator, title, body, assignee, labels)
        finally:
            self.cut.stage = saved

    def issue(self, number: int):
        if number not in self.issues:
            raise GitHubError("fixture Issue is absent")
        return copy.deepcopy(self.issues[number])

    def issues_with_marker(self, marker: str):
        return [
            self.issue(number) for number, item in sorted(self.issues.items())
            if marker in str(item.get("body", ""))
        ]

    def list_issues(self, assignee: str, labels: tuple[str, ...]):
        return [
            self.issue(number) for number, item in sorted(self.issues.items())
            if item.get("state") == "OPEN" and set(labels).issubset(_label_names(item))
            and {str(user.get("login")) for user in item.get("assignees", [])
                 if isinstance(user, dict)} == {assignee}
        ]

    def edit_issue_labels(self, actor: str, number: int, add: tuple[str, ...],
                          remove: tuple[str, ...]) -> None:
        state_adds = [name.removeprefix("autopilot:") for name in add if name.startswith("autopilot:")]
        stage = "issue-label:" + (state_adds[0] if state_adds else "other")

        def effect():
            names = _label_names(self.issues[number])
            names.update(add)
            names.difference_update(remove)
            self.issues[number]["labels"] = _labels(*sorted(names))
            self.mutations[stage] += 1

        self.cut.around(stage, effect)

    def comment_issue(self, creator: str, number: int, body: str) -> None:
        marker_kind = body.split("sff-autopilot:", 1)[1].split(":", 1)[0]
        stage = "comment-create:" + marker_kind

        def effect():
            rows = self.comments.setdefault(number, [])
            rows.append({
                "id": len(rows) + 1, "body": body, "user": {"login": creator},
            })
            self.creations[stage] += 1

        self.cut.around(stage, effect)

    def issue_comments(self, number: int):
        return copy.deepcopy(self.comments.get(number, []))

    def create_pull(self, creator: str, title: str, body: str, branch: str, draft: bool):
        def effect():
            number = self.next_pull
            self.next_pull += 1
            self.pulls[number] = {
                "number": number, "title": title, "body": body, "state": "OPEN",
                "isDraft": draft, "headRefOid": self.branch_heads[branch],
                "headRefName": branch, "baseRefName": "main",
                "author": {"login": creator},
                "headRepository": {"nameWithOwner": REPOSITORY},
                "headRepositoryOwner": {"login": OWNER}, "labels": [],
                "mergedAt": None, "mergeCommit": None,
            }
            self.reviews[number] = []
            self.creations["pr-create"] += 1
            return self.pull(number)

        return self.cut.around("pr-create", effect)

    def _fresh_pull(self, number: int) -> dict[str, object]:
        value = copy.deepcopy(self.pulls[number])
        branch = str(value["headRefName"])
        if value["state"] == "OPEN" and branch in self.branch_heads:
            value["headRefOid"] = self.branch_heads[branch]
            self.pulls[number]["headRefOid"] = self.branch_heads[branch]
        return value

    def pull(self, number: int):
        if number not in self.pulls:
            raise GitHubError("fixture PR is absent")
        return self._fresh_pull(number)

    def pull_by_branch(self, branch: str):
        rows = [number for number, pr in self.pulls.items()
                if pr["state"] == "OPEN" and pr["headRefName"] == branch]
        if len(rows) > 1:
            raise GitHubError("duplicate branch PR")
        return self.pull(rows[0]) if rows else None

    def request_review(self, _actor: str, number: int, reviewer: str) -> None:
        if reviewer != OWNER or number not in self.pulls:
            raise GitHubError("bad review request")
        identity = (number, reviewer)
        if identity in self.requested_reviewers:
            return
        def effect():
            self.requested_reviewers.add(identity)
            self.mutations["review-request"] += 1
        self.cut.around("review-request", effect)

    def ready_pull(self, _actor: str, number: int) -> None:
        if self.pulls[number]["isDraft"] is False:
            return
        def effect():
            self.pulls[number]["isDraft"] = False
            self.mutations["ready"] += 1
        self.cut.around("ready", effect)

    def review_pull(self, creator: str, number: int, event: str, body: str,
                    commit_id: str) -> None:
        def effect():
            rows = self.reviews.setdefault(number, [])
            rows.append({
                "id": len(rows) + 1,
                "submitted_at": "2026-09-02T00:{:02d}:00Z".format(len(rows) + 1),
                "user": {"login": creator},
                "state": {"APPROVE": "APPROVED", "REQUEST_CHANGES": "CHANGES_REQUESTED", "COMMENT": "COMMENTED"}[event],
                "body": body, "commit_id": commit_id,
            })
            self.creations["review-create"] += 1
        self.cut.around("review-create", effect)

    def pull_reviews(self, number: int):
        return copy.deepcopy(self.reviews.get(number, []))

    def label_pull(self, _actor: str, number: int, labels: tuple[str, ...]) -> None:
        def effect():
            names = _label_names(self.pulls[number])
            names.update(labels)
            self.pulls[number]["labels"] = _labels(*sorted(names))
            self.mutations["pull-label"] += 1
        self.cut.around("pull-label", effect)

    def remove_pull_label(self, _actor: str, number: int, label: str) -> None:
        def effect():
            names = _label_names(self.pulls[number])
            names.discard(label)
            self.pulls[number]["labels"] = _labels(*sorted(names))
            self.mutations["pull-unlabel"] += 1
        self.cut.around("pull-unlabel", effect)

    def merged_pull_requests(self, limit: int):
        return [self.pull(number) for number, pr in self.pulls.items()
                if pr["state"] == "MERGED"][:limit]


class ProcessCrashOracle:
    def __init__(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.cut = CutPoint()
        self.github = DurableGitHub(self.cut)
        self.stack = ExitStack()
        self.worktree_heads: dict[str, str] = {}
        self.branch_worktrees: dict[str, Path] = {}
        self.audit_worktrees: dict[str, Path] = {}
        self.worktree_actions: dict[str, str] = {}
        self.dirty: set[str] = set()
        self.commit_heads: list[str] = []
        self.model_results: dict[str, dict[str, object]] = {}
        self.model_calls: Counter[str] = Counter()
        self.pushes = 0
        self.switch_head_during_model: str | None = None
        self.mutate_issue_during_model: tuple[str, int] | None = None

    def __enter__(self):
        self.stack.enter_context(mock.patch("automation.dispatcher.fetch_and_verify"))
        self.stack.enter_context(mock.patch("automation.dispatcher.verify_base"))
        self.stack.enter_context(mock.patch("automation.dispatcher.verify_remote_branch"))
        self.stack.enter_context(mock.patch("automation.dispatcher.ensure_safe_delta"))
        self.stack.enter_context(mock.patch("automation.dispatcher.stage_and_validate"))
        self.stack.enter_context(mock.patch("automation.dispatcher.current_head", side_effect=self.current_head))
        self.stack.enter_context(mock.patch("automation.dispatcher.author_worktree", side_effect=self.author_worktree))
        self.stack.enter_context(mock.patch("automation.dispatcher.audit_worktree", side_effect=self.audit_worktree))
        self.stack.enter_context(mock.patch("automation.dispatcher.changed_paths", side_effect=self.changed_paths))
        self.stack.enter_context(mock.patch("automation.dispatcher.commit_all", side_effect=self.commit))
        self.stack.enter_context(mock.patch("automation.dispatcher.push", side_effect=self.push))
        return self

    def __exit__(self, exception_type, exception, traceback):
        self.stack.close()
        self.temporary.cleanup()

    def current_head(self, repository: Path, ref: str = "HEAD") -> str:
        if ref == "origin/main":
            return self.github.main
        return self.worktree_heads.get(str(repository), self.github.main)

    def author_worktree(self, _repository: Path, root: Path, _key: str,
                        branch: str, base: str) -> Path:
        if branch not in self.branch_worktrees:
            path = root / ("author-" + str(len(self.branch_worktrees)))
            path.mkdir(parents=True, exist_ok=True)
            self.branch_worktrees[branch] = path
            self.worktree_heads[str(path)] = self.github.branch_heads.get(branch, base)
        return self.branch_worktrees[branch]

    def audit_worktree(self, _repository: Path, root: Path, key: str, head: str) -> Path:
        identity = str(root) + "|" + key
        if identity not in self.audit_worktrees:
            path = root / ("audit-" + str(len(self.audit_worktrees)))
            path.mkdir(parents=True, exist_ok=True)
            self.audit_worktrees[identity] = path
            self.worktree_heads[str(path)] = head
        return self.audit_worktrees[identity]

    def changed_paths(self, worktree: Path) -> list[str]:
        return ["automation/smoke-output/proof.txt"] if str(worktree) in self.dirty else []

    def model_run(self, _prompt, _schema, _profile, event_key: str, cwd: Path,
                  result_callback=None):
        action = event_key.rsplit("-", 1)[0]

        def effect():
            self.model_calls[action] += 1
            self.worktree_actions[str(cwd)] = action
            if action in {"B-author", "B-repair"}:
                self.dirty.add(str(cwd))
            if self.switch_head_during_model == action:
                self.worktree_heads[str(cwd)] = OTHER_HEAD
            if self.mutate_issue_during_model is not None and self.mutate_issue_during_model[0] == action:
                number = self.mutate_issue_during_model[1]
                self.github.issues[number]["body"] = str(self.github.issues[number]["body"]) + "\nconflicting appended prose\n"
            result = copy.deepcopy(self.model_results[action])
            if result_callback is not None:
                result_callback(copy.deepcopy(result))
            return result

        return self.cut.around("model:" + action, effect)

    def commit(self, worktree: Path, _message: str) -> str:
        def effect():
            if not self.commit_heads:
                raise AssertionError("oracle lacks a planned commit head")
            head = self.commit_heads.pop(0)
            self.worktree_heads[str(worktree)] = head
            self.dirty.discard(str(worktree))
            return head
        return self.cut.around("commit", effect)

    def push(self, worktree: Path, branch: str) -> None:
        def effect():
            self.github.branch_heads[branch] = self.worktree_heads[str(worktree)]
            self.pushes += 1
        self.cut.around("push", effect)

    def dispatcher(self, role: str, planner: bool = False) -> Dispatcher:
        dispatcher = Dispatcher(_config(self.root, role, planner))
        dispatcher.github = self.github.client(OWNER if role == "A" else DEVICE_B)
        dispatcher.codex.run = self.model_run
        dispatcher._run_validations = lambda *_args: None
        self._instrument_ledger(dispatcher.ledger)
        return dispatcher

    def _instrument_ledger(self, ledger: JobLedger) -> None:
        original_update = ledger.update
        original_mark = ledger.mark_mutation
        original_store = ledger.store_model_checkpoint
        original_reserve = ledger.reserve_counter
        original_commit = ledger.commit_counter
        original_finalize = ledger.finalize_counter

        def update(key, record):
            return self.cut.around("ledger-update:" + record.state,
                                   lambda: original_update(key, record))

        def mark(key, mutation):
            return self.cut.around("ledger-mutation:" + mutation.split(":", 1)[0],
                                   lambda: original_mark(key, mutation))

        def store(key, action, input_sha, head, result):
            return self.cut.around("ledger-model:" + action,
                                   lambda: original_store(key, action, input_sha, head, result))

        def reserve(key, field, marker, maximum):
            return self.cut.around("ledger-reserve:" + field,
                                   lambda: original_reserve(key, field, marker, maximum))

        def commit_counter(key, field, marker):
            return self.cut.around("ledger-commit:" + field,
                                   lambda: original_commit(key, field, marker))

        def finalize_counter(key, field, marker):
            return self.cut.around("ledger-finalize:" + field,
                                   lambda: original_finalize(key, field, marker))

        ledger.update = update
        ledger.mark_mutation = mark
        ledger.store_model_checkpoint = store
        ledger.reserve_counter = reserve
        ledger.commit_counter = commit_counter
        ledger.finalize_counter = finalize_counter

    def add_smoke(self) -> int:
        created = self.github.add_issue(
            DEVICE_B, "cold-restart smoke", smoke_issue_body(BASE), DEVICE_B,
            (LABELS["B_AUTHOR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
        )
        return int(created["number"])

    def issues_with_label(self, label: str) -> list[dict[str, object]]:
        return [item for item in self.github.issues.values() if label in _label_names(item)]

    def run_fresh(self, role: str, planner: bool = False) -> int:
        return self.dispatcher(role, planner).run_once()

    def finish(self, role: str, number: int, state: str, planner: bool = False) -> None:
        for _ in range(8):
            if LABELS[state] in _label_names(self.github.issues[number]):
                return
            self.run_fresh(role, planner)
        raise AssertionError("cold restart did not reach " + state)


def _author_result(name: str) -> dict[str, object]:
    return {
        "verdict": "SUCCESS", "summary": name, "commit_message": name,
        "tests": [], "pr_title": name, "pr_body": "durable oracle",
    }


def _audit_result(verdict: str, two_findings: bool = False) -> dict[str, object]:
    findings: list[dict[str, object]] = []
    if verdict == "REQUEST_CHANGES":
        findings = [{
            "path": "automation/smoke-output/proof.txt", "line": 1,
            "requirement": "repair the exact first finding",
        }]
        if two_findings:
            findings.append({
                "path": "automation/dispatcher.py", "line": 2,
                "requirement": "preserve the exact second finding",
            })
    return {
        "verdict": verdict, "summary": "independent audit", "findings": findings,
        "rethlas_required": False,
    }


def _proposal(task_id: str, base: str = MERGE) -> str:
    return """TASK_ID = {task_id}
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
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
""".format(task_id=task_id, lower=task_id.lower(), base=base)


def _planner_source() -> str:
    return """TASK_ID = PLAN-COLD-RESTART
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = infra/plan-cold-restart
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
TASK_KIND = INFRASTRUCTURE
EXPECTED_PR_AUTHOR = yuezidd-eng
""".format(base=BASE)


class RunningStateRecoveryTests(unittest.TestCase):
    def test_RUNNING_STATE_RECOVERY_MATRIX(self):
        legal = {
            "queued": {"queued"},
            "claimed": {"queued", "claimed"},
            "running": {"claimed", "running"},
        }
        for github_state, ledger_states in legal.items():
            for ledger_state in ledger_states:
                with self.subTest(github=github_state, ledger=ledger_state), ProcessCrashOracle() as oracle:
                    number = oracle.add_smoke()
                    issue = oracle.github.issues[number]
                    issue["labels"] = _labels(
                        LABELS["B_AUTHOR"], LABELS[github_state.upper()],
                        LABELS["CANONICAL_FORBIDDEN"],
                    )
                    dispatcher = oracle.dispatcher("B")
                    task = parse_task(str(issue["body"]))
                    key = dispatcher._task_key(issue, task, "B-author", "")
                    dispatcher.ledger.update(key, JobRecord(state=ledger_state))
                    fresh = oracle.dispatcher("B")
                    fresh._claim(fresh.github.issue(number), task, "B-author")
                    self.assertEqual(fresh.ledger.get(key).state, "running")
                    self.assertEqual(
                        _label_names(oracle.github.issues[number]),
                        {LABELS["B_AUTHOR"], LABELS["RUNNING"], LABELS["CANONICAL_FORBIDDEN"]},
                    )

    def test_all_other_active_state_pairs_fail_closed(self):
        legal = {
            ("queued", "queued"), ("claimed", "queued"),
            ("claimed", "claimed"), ("running", "claimed"),
            ("running", "running"),
        }
        for github_state in ("queued", "claimed", "running"):
            for ledger_state in ("queued", "claimed", "running"):
                if (github_state, ledger_state) in legal:
                    continue
                with self.subTest(github=github_state, ledger=ledger_state), ProcessCrashOracle() as oracle:
                    number = oracle.add_smoke()
                    issue = oracle.github.issues[number]
                    issue["labels"] = _labels(
                        LABELS["B_AUTHOR"], LABELS[github_state.upper()],
                        LABELS["CANONICAL_FORBIDDEN"],
                    )
                    dispatcher = oracle.dispatcher("B")
                    task = parse_task(str(issue["body"]))
                    key = dispatcher._task_key(issue, task, "B-author", "")
                    dispatcher.ledger.update(key, JobRecord(state=ledger_state))
                    with self.assertRaisesRegex(DispatchError, "illegal GitHub/ledger"):
                        oracle.dispatcher("B")._claim(
                            oracle.github.issue(number), task, "B-author",
                        )


class ColdRestartSmokeTests(unittest.TestCase):
    B_CUTS = (
        ("issue-label:claimed", "after"),
        ("comment-create:claim", "after"),
        ("ledger-update:claimed", "after"),
        ("issue-label:running", "after"),
        ("ledger-update:running", "after"),
        ("model:B-author", "before"),
        ("model:B-author", "after"),
        ("ledger-model:B-author", "after"),
        ("commit", "after"),
        ("ledger-mutation:commit", "after"),
        ("push", "after"),
        ("ledger-mutation:push", "after"),
        ("pr-create", "after"),
        ("ledger-mutation:pr", "after"),
        ("review-request", "after"),
        ("ready", "after"),
        ("issue-create:audit", "after"),
        ("comment-create:author-complete", "after"),
        ("ledger-update:review", "after"),
        ("issue-label:review", "after"),
    )

    A_CUTS = (
        ("issue-label:claimed", "after"),
        ("comment-create:claim", "after"),
        ("ledger-update:claimed", "after"),
        ("issue-label:running", "after"),
        ("ledger-update:running", "after"),
        ("model:A-audit", "before"),
        ("model:A-audit", "after"),
        ("ledger-model:A-audit", "after"),
        ("review-create", "after"),
        ("pull-label", "after"),
        ("comment-create:audit-complete", "after"),
        ("ledger-update:merge-ready", "after"),
        ("issue-label:merge-ready", "after"),
    )

    @staticmethod
    def prepare_author(oracle: ProcessCrashOracle) -> tuple[int, int]:
        source = oracle.add_smoke()
        oracle.commit_heads = [HEAD]
        oracle.model_results["B-author"] = _author_result("smoke author")
        oracle.run_fresh("B")
        audits = oracle.issues_with_label(LABELS["A_AUDIT"])
        if len(audits) != 1:
            raise AssertionError("author phase did not create one audit")
        return source, int(audits[0]["number"])

    @classmethod
    def prepare_repair(cls, oracle: ProcessCrashOracle) -> tuple[int, int, int]:
        source, audit = cls.prepare_author(oracle)
        oracle.model_results["A-audit"] = _audit_result("REQUEST_CHANGES", True)
        oracle.run_fresh("A")
        repairs = oracle.issues_with_label(LABELS["B_REPAIR"])
        if len(repairs) != 1:
            raise AssertionError("change request did not create one repair")
        return source, audit, int(repairs[0]["number"])

    @classmethod
    def prepare_reaudit(cls, oracle: ProcessCrashOracle) -> tuple[int, int, int, int]:
        source, audit, repair = cls.prepare_repair(oracle)
        oracle.commit_heads = [REPAIR_HEAD]
        oracle.model_results["B-repair"] = _author_result("smoke repair")
        oracle.run_fresh("B")
        audits = oracle.issues_with_label(LABELS["A_AUDIT"])
        if len(audits) != 2:
            raise AssertionError("repair did not create one fixed-head re-audit")
        return source, audit, repair, int(audits[-1]["number"])

    def test_COLD_RESTART_FULL_SMOKE_and_NO_DUPLICATE_MODEL_AFTER_DURABLE_PROGRESS(self):
        for stage, when in self.B_CUTS:
            with self.subTest(stage=stage, when=when), ProcessCrashOracle() as oracle:
                source = oracle.add_smoke()
                oracle.commit_heads = [HEAD]
                oracle.model_results["B-author"] = _author_result("smoke author")
                oracle.cut.arm(stage, when)
                with self.assertRaises(ProcessCrash):
                    oracle.run_fresh("B")
                self.assertTrue(oracle.cut.fired, stage)
                oracle.cut.clear()
                oracle.finish("B", source, "REVIEW")
                self.assertEqual(oracle.model_calls["B-author"], 1)
                self.assertEqual(len(oracle.issues_with_label(LABELS["A_AUDIT"])), 1)
                oracle.run_fresh("B")
                self.assertEqual(oracle.model_calls["B-author"], 1)

        for stage, when in self.A_CUTS:
            with self.subTest(stage=stage, when=when), ProcessCrashOracle() as oracle:
                _source, audit = self.prepare_author(oracle)
                oracle.model_results["A-audit"] = _audit_result("APPROVE")
                oracle.cut.arm(stage, when)
                with self.assertRaises(ProcessCrash):
                    oracle.run_fresh("A")
                self.assertTrue(oracle.cut.fired, stage)
                oracle.cut.clear()
                oracle.finish("A", audit, "MERGE_READY")
                self.assertEqual(oracle.model_calls["A-audit"], 1)
                # One controlling APPROVE plus one immutable COMMENT gate.
                self.assertEqual(oracle.github.creations["review-create"], 2)
                pr = next(iter(oracle.github.pulls.values()))
                self.assertEqual(
                    _label_names(pr),
                    {LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"]},
                )
                self.assertEqual(pr["state"], "OPEN")
                oracle.run_fresh("A")
                self.assertEqual(oracle.model_calls["A-audit"], 1)

    def test_terminal_ledger_running_label_and_terminal_label_running_ledger_recover(self):
        with ProcessCrashOracle() as oracle:
            source, _audit = self.prepare_author(oracle)
            task = parse_task(str(oracle.github.issues[source]["body"]))
            dispatcher = oracle.dispatcher("B")
            key = dispatcher._task_key(oracle.github.issues[source], task, "B-author", "")
            # New ordering: durable terminal ledger, old running GitHub label.
            oracle.github.issues[source]["labels"] = _labels(
                LABELS["B_AUTHOR"], LABELS["RUNNING"], LABELS["CANONICAL_FORBIDDEN"],
            )
            self.assertEqual(dispatcher.ledger.get(key).state, "review")
            oracle.run_fresh("B")
            self.assertIn(LABELS["REVIEW"], _label_names(oracle.github.issues[source]))

        with ProcessCrashOracle() as oracle:
            source, _audit = self.prepare_author(oracle)
            task = parse_task(str(oracle.github.issues[source]["body"]))
            dispatcher = oracle.dispatcher("B")
            key = dispatcher._task_key(oracle.github.issues[source], task, "B-author", "")
            record = dispatcher.ledger.get(key)
            record.state = "running"
            dispatcher.ledger.update(key, record)
            self.assertIn(LABELS["REVIEW"], _label_names(oracle.github.issues[source]))
            oracle.run_fresh("B")
            self.assertEqual(oracle.dispatcher("B").ledger.get(key).state, "review")
            self.assertEqual(oracle.model_calls["B-author"], 1)

    def test_COLD_RESTART_REPAIR_REAUDIT_and_COUNTER_CREATE_CRASH_ATOMICITY(self):
        rejection_cuts = (
            ("review-create", "after"),
            ("ledger-reserve:repair_cycles", "before"),
            ("ledger-reserve:repair_cycles", "after"),
            ("issue-create:repair", "before"),
            ("issue-create:repair", "after"),
            ("ledger-commit:repair_cycles", "before"),
            ("ledger-commit:repair_cycles", "after"),
            ("comment-create:audit-complete", "after"),
            ("ledger-update:repair", "after"),
            ("issue-label:repair", "after"),
        )
        for stage, when in rejection_cuts:
            with self.subTest(phase="reject", stage=stage, when=when), ProcessCrashOracle() as oracle:
                source, audit = self.prepare_author(oracle)
                oracle.model_results["A-audit"] = _audit_result("REQUEST_CHANGES", True)
                oracle.cut.arm(stage, when)
                with self.assertRaises(ProcessCrash):
                    oracle.run_fresh("A")
                self.assertTrue(oracle.cut.fired, stage)
                oracle.cut.clear()
                oracle.finish("A", audit, "REPAIR")
                repairs = oracle.issues_with_label(LABELS["B_REPAIR"])
                self.assertEqual(len(repairs), 1)
                self.assertEqual(oracle.github.creations["review-create"], 1)
                self.assertEqual(oracle.model_calls["A-audit"], 1)
                root = parse_task(str(oracle.github.issues[source]["body"]))
                chain_key = oracle.dispatcher("A").ledger.key(
                    REPOSITORY, next(iter(oracle.github.pulls)), root.task_id,
                    "repair-chain",
                )
                chain = oracle.dispatcher("A").ledger.get(chain_key)
                self.assertEqual(chain.repair_cycles, 1)
                self.assertEqual(chain.counter_reservations, {})
                oracle.run_fresh("A")
                self.assertEqual(oracle.github.creations["review-create"], 1)

        repair_cuts = (
            ("issue-label:claimed", "after"),
            ("comment-create:claim", "after"),
            ("ledger-update:claimed", "after"),
            ("issue-label:running", "after"),
            ("ledger-update:running", "after"),
            ("model:B-repair", "before"),
            ("model:B-repair", "after"),
            ("ledger-model:B-repair", "after"),
            ("commit", "after"),
            ("ledger-mutation:commit", "after"),
            ("push", "after"),
            ("ledger-mutation:push", "after"),
            ("issue-create:audit", "after"),
            ("comment-create:author-complete", "after"),
            ("ledger-update:review", "after"),
            ("issue-label:review", "after"),
        )
        for stage, when in repair_cuts:
            with self.subTest(phase="repair", stage=stage, when=when), ProcessCrashOracle() as oracle:
                _source, _audit, repair = self.prepare_repair(oracle)
                oracle.commit_heads = [REPAIR_HEAD]
                oracle.model_results["B-repair"] = _author_result("smoke repair")
                oracle.cut.arm(stage, when)
                with self.assertRaises(ProcessCrash):
                    oracle.run_fresh("B")
                self.assertTrue(oracle.cut.fired, stage)
                oracle.cut.clear()
                oracle.finish("B", repair, "REVIEW")
                self.assertEqual(oracle.model_calls["B-repair"], 1)
                self.assertEqual(len(oracle.issues_with_label(LABELS["A_AUDIT"])), 2)
                pr = next(iter(oracle.github.pulls.values()))
                self.assertEqual(pr["headRefOid"], REPAIR_HEAD)
                oracle.run_fresh("B")
                self.assertEqual(oracle.model_calls["B-repair"], 1)

        for stage, when in self.A_CUTS:
            with self.subTest(phase="reaudit", stage=stage, when=when), ProcessCrashOracle() as oracle:
                _source, _audit, _repair, reaudit = self.prepare_reaudit(oracle)
                oracle.model_results["A-audit"] = _audit_result("APPROVE")
                oracle.cut.arm(stage, when)
                with self.assertRaises(ProcessCrash):
                    oracle.run_fresh("A")
                self.assertTrue(oracle.cut.fired, stage)
                oracle.cut.clear()
                oracle.finish("A", reaudit, "MERGE_READY")
                self.assertEqual(oracle.model_calls["A-audit"], 2)
                # REQUEST_CHANGES, then APPROVE, then its immutable COMMENT gate.
                self.assertEqual(oracle.github.creations["review-create"], 3)
                pr = next(iter(oracle.github.pulls.values()))
                self.assertEqual(
                    _label_names(pr),
                    {LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"]},
                )
                self.assertEqual(pr["state"], "OPEN")
                oracle.run_fresh("A")
                self.assertEqual(oracle.model_calls["A-audit"], 2)


class PlannerRootRecoveryTests(unittest.TestCase):
    PLANNER_CUTS = (
        ("issue-label:claimed", "after"),
        ("comment-create:claim", "after"),
        ("ledger-update:claimed", "after"),
        ("issue-label:running", "after"),
        ("ledger-update:running", "after"),
        ("model:B-planner", "before"),
        ("model:B-planner", "after"),
        ("ledger-model:B-planner", "after"),
        ("issue-create:root-gate", "before"),
        ("issue-create:root-gate", "after"),
        ("ledger-update:completed", "after"),
        ("issue-label:completed", "after"),
    )
    ROOT_CUTS = (
        ("issue-label:claimed", "after"),
        ("comment-create:claim", "after"),
        ("ledger-update:claimed", "after"),
        ("issue-label:running", "after"),
        ("ledger-update:running", "after"),
        ("model:A-root-gate", "before"),
        ("model:A-root-gate", "after"),
        ("ledger-model:A-root-gate", "after"),
        ("comment-create:root-authorize", "after"),
        ("issue-create:author", "before"),
        ("issue-create:author", "after"),
        ("ledger-update:completed", "after"),
        ("issue-label:completed", "after"),
    )

    @staticmethod
    def add_planner(oracle: ProcessCrashOracle) -> tuple[int, list[str]]:
        created = oracle.github.add_issue(
            OWNER, "owner planner source", _planner_source(), DEVICE_B,
            (LABELS["B_PLANNER"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
        )
        proposals = [_proposal("MATH-COLD-{}".format(index), BASE) for index in range(1, 4)]
        oracle.model_results["B-planner"] = {
            "verdict": "PROPOSE", "summary": "durable planner",
            "proposals": proposals,
        }
        return int(created["number"]), proposals

    @classmethod
    def prepare_root_gate(cls, oracle: ProcessCrashOracle) -> tuple[int, int, list[str]]:
        planner, proposals = cls.add_planner(oracle)
        oracle.run_fresh("B", planner=True)
        roots = oracle.issues_with_label(LABELS["A_ROOT_GATE"])
        if len(roots) != 1:
            raise AssertionError("planner did not create one root gate")
        return planner, int(roots[0]["number"]), proposals

    def test_COLD_RESTART_PLANNER_ROOT_GATE(self):
        for stage, when in self.PLANNER_CUTS:
            with self.subTest(phase="planner", stage=stage, when=when), ProcessCrashOracle() as oracle:
                planner, _proposals = self.add_planner(oracle)
                oracle.cut.arm(stage, when)
                with self.assertRaises(ProcessCrash):
                    oracle.run_fresh("B", planner=True)
                self.assertTrue(oracle.cut.fired, stage)
                oracle.cut.clear()
                oracle.finish("B", planner, "COMPLETED", planner=True)
                self.assertEqual(oracle.model_calls["B-planner"], 1)
                self.assertEqual(len(oracle.issues_with_label(LABELS["A_ROOT_GATE"])), 1)
                oracle.run_fresh("B", planner=True)
                self.assertEqual(oracle.model_calls["B-planner"], 1)

        for stage, when in self.ROOT_CUTS:
            with self.subTest(phase="root", stage=stage, when=when), ProcessCrashOracle() as oracle:
                _planner, root_gate, proposals = self.prepare_root_gate(oracle)
                oracle.model_results["A-root-gate"] = {
                    "verdict": "AUTHORIZE", "summary": "owner gate",
                    "proposals": [proposals[0]],
                }
                oracle.cut.arm(stage, when)
                with self.assertRaises(ProcessCrash):
                    oracle.run_fresh("A")
                self.assertTrue(oracle.cut.fired, stage)
                oracle.cut.clear()
                oracle.finish("A", root_gate, "COMPLETED")
                self.assertEqual(oracle.model_calls["A-root-gate"], 1)
                self.assertEqual(len(oracle.issues_with_label(LABELS["B_AUTHOR"])), 1)
                comments = oracle.github.issue_comments(root_gate)
                authorizations = [row for row in comments if "sff-autopilot:root-authorize:" in str(row["body"])]
                self.assertEqual(len(authorizations), 1)
                self.assertEqual(authorizations[0]["user"], {"login": OWNER})
                oracle.run_fresh("A")
                self.assertEqual(oracle.model_calls["A-root-gate"], 1)

    def test_READONLY_WORKTREE_HEAD_PINNING(self):
        with ProcessCrashOracle() as oracle:
            _source, audit = ColdRestartSmokeTests.prepare_author(oracle)
            oracle.model_results["A-audit"] = _audit_result("APPROVE")
            oracle.switch_head_during_model = "A-audit"
            self.assertEqual(oracle.run_fresh("A"), 1)
            self.assertIn(LABELS["BLOCKED"], _label_names(oracle.github.issues[audit]))
            self.assertEqual(oracle.github.creations["review-create"], 0)

        with ProcessCrashOracle() as oracle:
            planner, _proposals = self.add_planner(oracle)
            oracle.switch_head_during_model = "B-planner"
            self.assertEqual(oracle.run_fresh("B", planner=True), 1)
            self.assertIn(LABELS["BLOCKED"], _label_names(oracle.github.issues[planner]))
            self.assertEqual(len(oracle.issues_with_label(LABELS["A_ROOT_GATE"])), 0)

        with ProcessCrashOracle() as oracle:
            _planner, root_gate, proposals = self.prepare_root_gate(oracle)
            oracle.model_results["A-root-gate"] = {
                "verdict": "AUTHORIZE", "summary": "must not publish",
                "proposals": [proposals[0]],
            }
            oracle.switch_head_during_model = "A-root-gate"
            self.assertEqual(oracle.run_fresh("A"), 1)
            self.assertIn(LABELS["BLOCKED"], _label_names(oracle.github.issues[root_gate]))
            self.assertEqual(len(oracle.issues_with_label(LABELS["B_AUTHOR"])), 0)


class AuthorityObjectRecoveryTests(unittest.TestCase):
    def test_block_publication_is_crash_atomic(self):
        for stage in (
            "comment-create:blocked", "ledger-update:blocked", "issue-label:blocked",
        ):
            with self.subTest(stage=stage), ProcessCrashOracle() as oracle:
                number = oracle.add_smoke()
                issue = oracle.github.issues[number]
                issue["labels"] = _labels(
                    LABELS["B_AUTHOR"], LABELS["RUNNING"],
                    LABELS["CANONICAL_FORBIDDEN"],
                )
                task = parse_task(str(issue["body"]))
                dispatcher = oracle.dispatcher("B")
                key = dispatcher._task_key(issue, task, "B-author", "")
                dispatcher.ledger.update(key, JobRecord(state="running"))
                oracle.cut.arm(stage, "after")
                with self.assertRaises(ProcessCrash):
                    dispatcher._block(issue, task, "B-author", "fixed failure")
                oracle.cut.clear()
                fresh = oracle.dispatcher("B")
                fresh._block(oracle.github.issue(number), task, "B-author", "fixed failure")
                fresh._block(oracle.github.issue(number), task, "B-author", "fixed failure")
                self.assertEqual(fresh.ledger.get(key).state, "blocked")
                self.assertEqual(
                    _label_names(oracle.github.issues[number]),
                    {LABELS["B_AUTHOR"], LABELS["BLOCKED"], LABELS["CANONICAL_FORBIDDEN"]},
                )
                comments = [
                    row for row in oracle.github.issue_comments(number)
                    if "sff-autopilot:blocked:" in str(row["body"])
                ]
                self.assertEqual(len(comments), 1)

    def test_REPAIR_FINDINGS_IMMUTABLE_BINDING(self):
        review_mutations = {
            "visible-body": lambda review: review.update(body=str(review["body"]).replace(
                "exact first finding", "silently changed finding", 1,
            )),
            "digest": lambda review: review.update(body=str(review["body"]).replace(
                "audit-findings:v1:", "audit-findings:v1:" + "0", 1,
            )),
            "review-id": lambda review: review.update(id=int(review["id"]) + 10),
            "review-head": lambda review: review.update(commit_id=OTHER_HEAD),
            "review-state": lambda review: review.update(state="APPROVED"),
        }
        for name, mutate in review_mutations.items():
            with self.subTest(source_review=name), ProcessCrashOracle() as oracle:
                _source, _audit, repair = ColdRestartSmokeTests.prepare_repair(oracle)
                pr_number = next(iter(oracle.github.reviews))
                change_request = oracle.github.reviews[pr_number][-1]
                mutate(change_request)
                candidate = oracle.github.issue(repair)
                task = parse_task(str(candidate["body"]))
                with self.assertRaises(DispatchError):
                    oracle.dispatcher("B")._validate_task_identity(candidate, task, "B-repair")

        repair_body_mutations = {
            "findings-digest": lambda body: body.replace(
                "SOURCE_AUDIT_FINDINGS_SHA256 = ",
                "SOURCE_AUDIT_FINDINGS_SHA256 = 0", 1,
            ),
            "review-id": lambda body: body.replace(
                "SOURCE_AUDIT_REVIEW_ID = ", "SOURCE_AUDIT_REVIEW_ID = 9", 1,
            ),
            "fixed-findings": lambda body: body.replace(
                "exact second finding", "rewritten second finding", 1,
            ),
            "appended-prose": lambda body: body + "unbound repair instruction\n",
        }
        for name, mutate in repair_body_mutations.items():
            with self.subTest(repair_issue=name), ProcessCrashOracle() as oracle:
                _source, _audit, repair = ColdRestartSmokeTests.prepare_repair(oracle)
                candidate = oracle.github.issue(repair)
                candidate["body"] = mutate(str(candidate["body"]))
                task = parse_task(str(candidate["body"]))
                with self.assertRaises(DispatchError):
                    oracle.dispatcher("B")._validate_task_identity(candidate, task, "B-repair")

    def test_MARKER_OBJECT_READBACK_VALIDATION(self):
        marker = "<!-- sff-autopilot:test-object:one -->"
        with ProcessCrashOracle() as oracle:
            for suffix in ("first", "second"):
                oracle.github.add_issue(
                    DEVICE_B, suffix, marker + "\nfixture", DEVICE_B,
                    (LABELS["B_AUTHOR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
                )
            with self.assertRaisesRegex(DispatchError, "multiple Issues"):
                oracle.dispatcher("B")._ensure_marker_issue(
                    marker, lambda: self.fail("duplicate marker must not create"),
                    lambda _found: None,
                )

        with ProcessCrashOracle() as oracle:
            created = oracle.github.add_issue(
                DEVICE_B, "expected", marker + "\nfixture", DEVICE_B,
                (LABELS["B_AUTHOR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
            )
            oracle.github.issues[int(created["number"])]["labels"].append({"name": "forged:extra"})
            dispatcher = oracle.dispatcher("B")
            allowed = {"queued", "claimed", "running", "review", "blocked"}
            with self.assertRaisesRegex(DispatchError, "labels are not canonical"):
                dispatcher._ensure_marker_issue(
                    marker, lambda: self.fail("existing marker must not create"),
                    lambda found: dispatcher._require_canonical_created_issue(
                        found, "expected", marker + "\nfixture", DEVICE_B,
                        DEVICE_B, LABELS["B_AUTHOR"], allowed,
                    ),
                )

    def test_chain_counter_create_is_crash_atomic(self):
        for stage, when in (
            ("ledger-reserve:chain_count", "before"),
            ("ledger-reserve:chain_count", "after"),
            ("issue-create:planner", "before"),
            ("issue-create:planner", "after"),
            ("ledger-commit:chain_count", "before"),
            ("ledger-commit:chain_count", "after"),
        ):
            with self.subTest(stage=stage, when=when), ProcessCrashOracle() as oracle:
                root = parse_task(_proposal("MATH-MERGED", BASE))
                pr_number = 900
                oracle.github.pulls[pr_number] = {
                    "number": pr_number, "title": "merged", "body": "fixture",
                    "state": "MERGED", "isDraft": False, "headRefOid": HEAD,
                    "headRefName": root.target_branch, "baseRefName": "main",
                    "author": {"login": DEVICE_B},
                    "headRepository": {"nameWithOwner": REPOSITORY},
                    "headRepositoryOwner": {"login": OWNER},
                    "labels": [], "mergedAt": "2026-09-02T00:00:00Z",
                    "mergeCommit": {"oid": MERGE},
                }
                oracle.github.reviews[pr_number] = []
                dispatcher = oracle.dispatcher("B", planner=True)
                oracle.cut.arm(stage, when)
                with mock.patch.object(
                    dispatcher, "_require_current_approved_merged_root",
                    return_value=(root, HEAD, MERGE),
                ), self.assertRaises(ProcessCrash):
                    dispatcher._post_merge_planner_trigger()
                self.assertTrue(oracle.cut.fired, stage)
                oracle.cut.clear()
                fresh = oracle.dispatcher("B", planner=True)
                with mock.patch.object(
                    fresh, "_require_current_approved_merged_root",
                    return_value=(root, HEAD, MERGE),
                ):
                    fresh._post_merge_planner_trigger()
                    fresh._post_merge_planner_trigger()
                planners = oracle.issues_with_label(LABELS["B_PLANNER"])
                self.assertEqual(len(planners), 1)
                chain_id, _depth = fresh._automatic_chain(root)
                key = fresh._auto_chain_key(chain_id)
                record = fresh.ledger.get(key)
                self.assertEqual(record.chain_count, 1)
                self.assertEqual(record.counter_reservations, {})
