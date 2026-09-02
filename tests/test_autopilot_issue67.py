"""Production-entry regressions for the nine Issue #67 resilience blockers."""
from __future__ import annotations

import copy
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from automation import smoke_test, verify_merge_gate
from automation.dispatcher import (
    AmbiguousPublication, AuthorityViolation, DispatchError, Dispatcher,
    ensure_canonical_issue_publication,
)
from automation.github_cli import (
    AmbiguousMutationOutcome, GitHubCLI, TransientReadFailure,
)
from automation.labels import ALL_LABELS, LABELS, SMOKE_ISSUE_LABELS
from automation.smoke_contract import fields_with_digest, issue_body, marker
from automation.task_parser import Task, parse_task
from tests.test_autopilot_transition_matrix import (
    BASE, DEVICE_B, HEAD, OWNER, REPAIR_HEAD, REPOSITORY, RuntimeHarness, _config,
    _created_issue, _label_names, _prepare_smoke_audit,
)


H2 = "5" * 40


def _approve_result() -> dict[str, object]:
    return {
        "verdict": "APPROVE", "summary": "Issue 67 exact-head approval",
        "findings": [], "rethlas_required": False,
    }


def _request_changes_result() -> dict[str, object]:
    return {
        "verdict": "REQUEST_CHANGES", "summary": "Issue 67 repair required",
        "findings": [{
            "path": "automation/smoke-output/proof.txt", "line": 1,
            "requirement": "retain the exact inspected head",
        }],
        "rethlas_required": False,
    }


def _author_result() -> dict[str, object]:
    return {
        "verdict": "SUCCESS", "summary": "Issue 67 repair",
        "commit_message": "Issue 67 repair", "tests": [],
        "pr_title": "Issue 67 repair", "pr_body": "exact-head repair",
    }


class CommitBoundMergeGateTests(unittest.TestCase):
    def _assert_invalidated(self, harness: RuntimeHarness,
                            context: dict[str, object]) -> None:
        pr_number = int(context["pr_number"])
        self.assertFalse({
            LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"],
        } & harness.github.pull_labels(pr_number))
        with self.assertRaises(AuthorityViolation):
            harness.a.verify_human_merge_gate(pr_number)
        audit = harness.github.issue(int(context["audit"]["number"]))
        self.assertIn(LABELS["BLOCKED"], _label_names(audit))
        self.assertFalse(any(mutation[0] == "merge" for mutation in harness.github.mutations))

    def test_APPROVAL_H1_PUSH_H2_BEFORE_GATE_MUTATION(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            original = harness.a._publish_merge_gate

            def push_before(*arguments, **keywords):
                harness.github.pulls[int(context["pr_number"])]["headRefOid"] = H2
                return original(*arguments, **keywords)

            with mock.patch.object(harness.a.codex, "run", return_value=_approve_result()), \
                    mock.patch.object(harness.a, "_publish_merge_gate", side_effect=push_before):
                self.assertEqual(harness.a.run_once(), 1)
            self._assert_invalidated(harness, context)
            self.assertFalse(any(
                review["state"] == "COMMENTED"
                for review in harness.github.pull_reviews(int(context["pr_number"]))
            ))

    def test_PUSH_DURING_GATE_ARTIFACT_MUTATION(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            original = harness.github.review_pull

            def push_during(actor: str, number: int, event: str,
                            body: str, commit_id: str) -> None:
                original(actor, number, event, body, commit_id)
                if event == "COMMENT":
                    harness.github.pulls[number]["headRefOid"] = H2

            with mock.patch.object(harness.a.codex, "run", return_value=_approve_result()), \
                    mock.patch.object(harness.github, "review_pull", side_effect=push_during):
                self.assertEqual(harness.a.run_once(), 1)
            self._assert_invalidated(harness, context)
            gates = [
                review for review in harness.github.pull_reviews(int(context["pr_number"]))
                if "sff-autopilot:merge-gate:v1" in str(review.get("body", ""))
            ]
            self.assertEqual(len(gates), 1)
            self.assertEqual(gates[0]["commit_id"], HEAD)

    def test_PUSH_IMMEDIATELY_AFTER_GATE_LABEL_MUTATION(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            original = harness.github.label_pull

            def push_after(actor: str, number: int, labels: tuple[str, ...]) -> None:
                original(actor, number, labels)
                if LABELS["MERGE_READY"] in labels:
                    harness.github.pulls[number]["headRefOid"] = H2

            with mock.patch.object(harness.a.codex, "run", return_value=_approve_result()), \
                    mock.patch.object(harness.github, "label_pull", side_effect=push_after):
                self.assertEqual(harness.a.run_once(), 1)
            self._assert_invalidated(harness, context)
            removals = [
                mutation for mutation in harness.github.mutations
                if mutation[0] == "pull-unlabel"
            ]
            self.assertEqual({mutation[3] for mutation in removals}, {
                LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"],
            })

    def test_CURRENT_HEAD_VERIFIER_AND_NEWER_REQUEST_CHANGES_REVOKE_GATE(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            with mock.patch.object(harness.a.codex, "run", return_value=_approve_result()):
                self.assertEqual(harness.a.run_once(), 0)
            pr_number = int(context["pr_number"])
            payload = harness.a.verify_human_merge_gate(pr_number)
            self.assertEqual(payload["pr_head"], HEAD)
            self.assertEqual(payload["repository"], REPOSITORY)
            self.assertEqual(payload["pr_number"], pr_number)
            self.assertEqual(payload["gate_version"], "v1")
            self.assertEqual(len(harness.github.pull_reviews(pr_number)), 2)

            # Removing UI hints does not erase the immutable owner gate.
            harness.github.client(OWNER).remove_pull_label(
                pr_number, LABELS["MERGE_READY"],
            )
            harness.github.client(OWNER).remove_pull_label(
                pr_number, LABELS["HUMAN_MERGE_REQUIRED"],
            )
            self.assertEqual(
                harness.a.verify_human_merge_gate(pr_number)["pr_head"], HEAD,
            )

            harness.github.client(OWNER).review_pull(
                pr_number, "REQUEST_CHANGES", "newer exact-head owner decision", HEAD,
            )
            self.assertEqual(harness.a.run_once(), 0)
            self._assert_invalidated(harness, context)
            task = parse_task(str(context["audit"]["body"]))
            key = harness.a._task_key(context["audit"], task, "A-audit", HEAD)
            self.assertEqual(harness.a.ledger.get(key).state, "blocked")

    def test_OWNER_ONLY_VERIFIER_ENTRYPOINT_REPORTS_EXACT_HEAD_AND_NEVER_MERGES(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            with mock.patch.object(
                    harness.a.codex, "run", return_value=_approve_result()):
                self.assertEqual(harness.a.run_once(), 0)
            output = io.StringIO()
            with mock.patch.object(
                    verify_merge_gate.Config, "from_toml",
                    return_value=harness.a.config,
                ), mock.patch.object(verify_merge_gate, "fetch_and_verify"), \
                    mock.patch.object(
                        verify_merge_gate, "Dispatcher", return_value=harness.a,
                    ), redirect_stdout(output):
                self.assertEqual(verify_merge_gate.main([
                    "--config", "fixture.toml", "--pr", str(context["pr_number"]),
                ]), 0)
            rendered = output.getvalue()
            self.assertIn("HUMAN_MERGE_GATE = VALID", rendered)
            self.assertIn("PR_HEAD = " + HEAD, rendered)
            self.assertIn("MERGED = FALSE", rendered)
            self.assertFalse(any(
                mutation[0] == "merge" for mutation in harness.github.mutations
            ))

    def test_B_AUTHOR_REVOKES_CURRENT_GATE_BEFORE_REPLACEMENT_HEAD_PUSH(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            with mock.patch.object(
                    harness.a.codex, "run", return_value=_approve_result()):
                self.assertEqual(harness.a.run_once(), 0)
            pr_number = int(context["pr_number"])
            self.assertEqual(
                harness.a.verify_human_merge_gate(pr_number)["pr_head"], HEAD,
            )
            harness.github.branch_heads[context["task"].target_branch] = H2
            observed = False

            def checked_push(repository: Path, branch: str) -> None:
                nonlocal observed
                observed = True
                with self.assertRaisesRegex(AuthorityViolation, "revoked"):
                    harness.b.verify_human_merge_gate(pr_number)
                harness._push(repository, branch)

            with mock.patch.object(
                    harness.b, "_load_model_checkpoint",
                    return_value=_author_result(),
                ), mock.patch.object(
                    harness.b.codex, "run",
                    side_effect=AssertionError("recovered head must not rerun the model"),
                ), mock.patch(
                        "automation.dispatcher.push", side_effect=checked_push,
                    ):
                self.assertEqual(harness.b.run_once(), 0)
            self.assertTrue(observed)
            revocations = [
                review for review in harness.github.pull_reviews(pr_number)
                if "sff-autopilot:merge-gate-revocation:v1" in str(
                    review.get("body", ""),
                )
            ]
            self.assertEqual(len(revocations), 1)
            self.assertEqual(revocations[0]["user"]["login"], DEVICE_B)
            self.assertEqual(revocations[0]["commit_id"], HEAD)
            self.assertIn(H2, str(revocations[0]["body"]))
            self.assertEqual(harness.github.pulls[pr_number]["headRefOid"], H2)
            with self.assertRaises(AuthorityViolation):
                harness.a.verify_human_merge_gate(pr_number)
            self.assertFalse(any(
                mutation[0] == "merge" for mutation in harness.github.mutations
            ))

    def test_B_REPAIR_REMOVES_ADVISORY_GATE_BEFORE_PUSH_AND_AFTER_PUBLICATION(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            with mock.patch.object(
                    harness.a.codex, "run", return_value=_request_changes_result()):
                self.assertEqual(harness.a.run_once(), 0)
            pr_number = int(context["pr_number"])
            repair = _created_issue(harness.github, LABELS["B_REPAIR"])
            harness.github.client(DEVICE_B).edit_issue_labels(
                int(context["source_number"]), add=(LABELS["COMPLETED"],),
                remove=(LABELS["QUEUED"],),
            )
            harness.github.client(OWNER).label_pull(
                pr_number,
                (LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"]),
            )
            harness.github.commit_heads = [REPAIR_HEAD]
            observed_pre_push: list[set[str]] = []

            def checked_push(repository: Path, branch: str) -> None:
                observed_pre_push.append(harness.github.pull_labels(pr_number))
                self.assertFalse({
                    LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"],
                } & observed_pre_push[-1])
                harness._push(repository, branch)

            with mock.patch.object(
                    harness.b, "_ensure_clean_allowed",
                    return_value=["automation/smoke-output/proof.txt"],
                ), mock.patch.object(harness.b, "_run_validations"), \
                    mock.patch.object(
                        harness.b.codex, "run", return_value=_author_result(),
                    ), mock.patch(
                        "automation.dispatcher.push", side_effect=checked_push,
                    ):
                self.assertEqual(harness.b.run_once(), 0)
            self.assertEqual(len(observed_pre_push), 1)
            self.assertEqual(
                harness.github.pulls[pr_number]["headRefOid"], REPAIR_HEAD,
            )
            self.assertFalse({
                LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"],
            } & harness.github.pull_labels(pr_number))
            with self.assertRaises(AuthorityViolation):
                harness.b.verify_human_merge_gate(pr_number)
            self.assertIn(LABELS["REVIEW"], _label_names(
                harness.github.issue(int(repair["number"])),
            ))

    def test_TERMINAL_HALF_PAIRS_CONVERGE_WITHOUT_DUPLICATE_MODEL_OR_GATE(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            with mock.patch.object(harness.a.codex, "run", return_value=_approve_result()):
                self.assertEqual(harness.a.run_once(), 0)
            audit = harness.github.issue(int(context["audit"]["number"]))
            task = parse_task(str(audit["body"]))
            key = harness.a._task_key(audit, task, "A-audit", HEAD)
            record = harness.a.ledger.get(key)
            record.state = "running"
            harness.a.ledger.update(key, record)
            with mock.patch.object(
                    harness.a.codex, "run",
                    side_effect=AssertionError("durable model decision must be reused")):
                self.assertEqual(harness.a.run_once(), 0)
            self.assertEqual(harness.a.ledger.get(key).state, "merge-ready")
            gates = [
                review for review in harness.github.pull_reviews(int(context["pr_number"]))
                if "sff-autopilot:merge-gate:v1" in str(review.get("body", ""))
            ]
            self.assertEqual(len(gates), 1)

            harness.a._set_issue_state(int(audit["number"]), "blocked")
            self.assertEqual(harness.a.run_once(), 0)
            self.assertEqual(harness.a.ledger.get(key).state, "blocked")
            with self.assertRaisesRegex(AuthorityViolation, "revoked"):
                harness.a.verify_human_merge_gate(int(context["pr_number"]))
            owner_revocations = [
                review for review in harness.github.pull_reviews(
                    int(context["pr_number"]),
                )
                if (review.get("user", {}).get("login") == OWNER and
                    "sff-autopilot:merge-gate-revocation:v1" in str(
                        review.get("body", ""),
                    ))
            ]
            self.assertEqual(len(owner_revocations), 1)
            self.assertIn("0" * 40, str(owner_revocations[0]["body"]))


class RepairLastMomentTests(unittest.TestCase):
    def test_NEWER_OWNER_REVIEW_IMMEDIATELY_BEFORE_REPAIR_CREATE_USES_NO_SLOT(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            original = harness.a._ensure_marker_issue
            inserted = False

            def supersede(marker_text, create, validate):
                nonlocal inserted
                if not inserted and "sff-autopilot:repair-task:v2" in marker_text:
                    inserted = True
                    harness.github.client(OWNER).review_pull(
                        int(context["pr_number"]), "APPROVE",
                        "newer owner decision before repair publication", HEAD,
                    )
                return original(marker_text, create, validate)

            with mock.patch.object(
                    harness.a.codex, "run", return_value=_request_changes_result()), \
                    mock.patch.object(
                        harness.a, "_ensure_marker_issue", side_effect=supersede,
                    ):
                self.assertEqual(harness.a.run_once(), 1)
            self.assertTrue(inserted)
            repairs = [
                issue for issue in harness.github.issues.values()
                if LABELS["B_REPAIR"] in _label_names(issue)
            ]
            self.assertEqual(repairs, [])
            root = parse_task(str(context["source"]["body"]))
            chain_key = harness.a.ledger.key(
                REPOSITORY, int(context["pr_number"]), root.task_id, "repair-chain",
            )
            chain = harness.a.ledger.get(chain_key)
            self.assertEqual(chain.repair_cycles, 0)
            self.assertEqual(chain.counter_reservations, {})

    def test_PROCESS_DEATH_AFTER_REPAIR_MARKER_READBACK_COLD_RESTART_RETIRES_STALE_SLOT(self):
        with tempfile.TemporaryDirectory() as temporary, \
                RuntimeHarness(Path(temporary)) as harness:
            context = _prepare_smoke_audit(harness)
            original = harness.a._ensure_marker_issue

            def die_after_readback(marker_text, create, validate):
                publication = original(marker_text, create, validate)
                if "sff-autopilot:repair-task:v2" in marker_text:
                    raise ProcessDeath("after canonical repair marker readback")
                return publication

            with mock.patch.object(
                    harness.a.codex, "run", return_value=_request_changes_result()), \
                    mock.patch.object(
                        harness.a, "_ensure_marker_issue", side_effect=die_after_readback,
                    ):
                with self.assertRaises(ProcessDeath):
                    harness.a.run_once()
            repairs = [
                issue for issue in harness.github.issues.values()
                if LABELS["B_REPAIR"] in _label_names(issue)
            ]
            self.assertEqual(len(repairs), 1)
            root = parse_task(str(context["source"]["body"]))
            chain_key = harness.a.ledger.key(
                REPOSITORY, int(context["pr_number"]), root.task_id, "repair-chain",
            )
            self.assertEqual(
                harness.a.ledger.pending_counter_reservations("repair_cycles")[0]["phase"],
                "reserved",
            )
            harness.github.client(OWNER).review_pull(
                int(context["pr_number"]), "APPROVE",
                "newer owner decision after repair publication crash", HEAD,
            )
            fresh = Dispatcher(harness.a.config)
            fresh.github = harness.github.client(OWNER)
            fresh.codex.run = mock.Mock(
                side_effect=AssertionError("cold restart must reuse the model checkpoint"),
            )
            self.assertEqual(fresh.run_once(), 1)
            self.assertEqual(fresh.codex.run.call_count, 0)
            self.assertIn(
                LABELS["BLOCKED"],
                _label_names(harness.github.issue(int(repairs[0]["number"]))),
            )
            chain = fresh.ledger.get(chain_key)
            self.assertEqual(chain.repair_cycles, 0)
            self.assertEqual(chain.counter_reservations, {})


def _queue_task_body() -> str:
    return """TASK_ID = INFRA-PAGED-QUEUE
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = 1111111111111111111111111111111111111111
TARGET_BRANCH = infra/paged-queue
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
TASK_KIND = INFRASTRUCTURE
EXPECTED_PR_AUTHOR = yuezidd-eng
"""


class QueuePagesCLI(GitHubCLI):
    def __init__(self) -> None:
        super().__init__("unused", REPOSITORY)
        self.rows: list[dict[str, object]] = []
        body = _queue_task_body()
        for number in range(1, 102):
            active = number == 101
            labels = [
                {"name": LABELS["B_AUTHOR"]},
                {"name": LABELS["QUEUED"] if active else LABELS["REVIEW"]},
                {"name": LABELS["CANONICAL_FORBIDDEN"]},
            ]
            self.rows.append({
                "number": number, "title": "queue fixture", "body": body,
                "labels": labels, "assignees": [{"login": DEVICE_B}],
                "state": "OPEN", "user": {"login": OWNER},
                "created_at": "2026-09-02T00:{:02d}:{:02d}Z".format(
                    number // 60, number % 60,
                ),
                "html_url": "https://example.invalid/issues/{}".format(number),
            })
        self.invocations: list[tuple[str, ...]] = []

    def run(self, *arguments: str, **_keywords) -> str:
        self.invocations.append(tuple(arguments))
        if (arguments[0] == "api" and "/issues?state=open&" in arguments[1]
                and "--paginate" in arguments):
            return json.dumps(self.rows[:100]) + "\n" + json.dumps(self.rows[100:])
        raise AssertionError("unexpected paged queue call: {!r}".format(arguments))

    def issue(self, number: int) -> dict[str, object]:
        row = copy.deepcopy(self.rows[number - 1])
        row["author"] = row.pop("user")
        row["url"] = row.pop("html_url")
        row["createdAt"] = row.pop("created_at")
        return row


def _merged_rest_row(number: int) -> dict[str, object]:
    head = "{:040x}".format(1000 + number)
    merge_sha = "{:040x}".format(5000 + number)
    return {
        "number": number, "merged_at": "2026-09-02T{:02d}:{:02d}:00Z".format(
            number // 60, number % 60,
        ),
        "merge_commit_sha": merge_sha, "draft": False, "body": "fixture",
        "user": {"login": DEVICE_B}, "labels": [],
        "head": {
            "sha": head, "ref": "author/paged-{}".format(number),
            "repo": {
                "full_name": REPOSITORY, "name": "single-far-field-root",
                "owner": {"login": OWNER},
            },
        },
        "base": {"ref": "main", "repo": {"full_name": REPOSITORY}},
    }


class MergedPagesCLI(GitHubCLI):
    def __init__(self) -> None:
        super().__init__("unused", REPOSITORY)
        self.rest_rows = [_merged_rest_row(number) for number in range(1, 102)]
        self.live: dict[int, dict[str, object]] = {}
        self.issues: list[dict[str, object]] = []
        self.creates = 0

    def run(self, *arguments: str, **_keywords) -> str:
        if (arguments[0] == "api" and "/pulls?state=closed" in arguments[1]
                and "--paginate" in arguments):
            return json.dumps(self.rest_rows[:100]) + "\n" + json.dumps(self.rest_rows[100:])
        raise AssertionError("unexpected merged-page call: {!r}".format(arguments))

    def merged_pull_requests(self) -> list[dict[str, object]]:
        rows = super().merged_pull_requests()
        self.live = {int(row["number"]): copy.deepcopy(row) for row in rows}
        return rows

    def pull(self, number: int) -> dict[str, object]:
        return copy.deepcopy(self.live[number])

    def issues_with_marker(self, marker_text: str) -> list[dict[str, object]]:
        return [
            copy.deepcopy(issue) for issue in self.issues
            if marker_text in str(issue.get("body", ""))
        ]

    def create_issue(self, title: str, body: str, assignee: str, labels):
        self.creates += 1
        issue = {
            "number": 500 + self.creates, "title": title, "body": body,
            "author": {"login": DEVICE_B}, "assignees": [{"login": assignee}],
            "labels": [{"name": label} for label in labels], "state": "OPEN",
        }
        self.issues.append(issue)
        return {"number": issue["number"], "url": "https://example.invalid/issues/x"}


class LabelPagesCLI(GitHubCLI):
    def __init__(self) -> None:
        super().__init__("unused", REPOSITORY)
        self.labels = ["fixture-label-{:03d}".format(index) for index in range(1, 102)]
        self.payloads: list[dict[str, object]] = []

    def run(self, *arguments: str, stdin: str | None = None, **_keywords) -> str:
        if arguments[0] != "api" or "/issues/77/labels" not in arguments[1]:
            raise AssertionError("unexpected label-page call: {!r}".format(arguments))
        if "--method" in arguments:
            payload = json.loads(stdin or "")
            self.payloads.append(payload)
            self.labels = sorted(set(self.labels) | set(payload["labels"]))
            return json.dumps([{"name": name} for name in self.labels])
        return (
            json.dumps([{"name": name} for name in self.labels[:100]]) + "\n" +
            json.dumps([{"name": name} for name in self.labels[100:]])
        )


class PaginationAndStarvationTests(unittest.TestCase):
    def test_GT100_TERMINAL_ISSUES_DO_NOT_STARVE_ACTIVE_ISSUE_101(self):
        with tempfile.TemporaryDirectory() as temporary:
            dispatcher = Dispatcher(_config(Path(temporary), "B"))
            dispatcher.github = QueuePagesCLI()
            dispatched: list[int] = []
            with mock.patch.object(dispatcher, "verify_environment"), \
                    mock.patch.object(dispatcher, "_post_merge_planner_trigger"), \
                    mock.patch.object(
                        dispatcher, "_dispatch_one",
                        side_effect=lambda _action, issue: dispatched.append(int(issue["number"])),
                    ):
                self.assertEqual(dispatcher.run_once(), 0)
            self.assertEqual(dispatched, [101])
            self.assertTrue(any("--paginate" in call for call in dispatcher.github.invocations))

    def test_GT100_MERGED_PRS_PROCESS_OLDER_ELIGIBLE_ONCE_WITH_DURABLE_CURSOR(self):
        with tempfile.TemporaryDirectory() as temporary:
            dispatcher = Dispatcher(_config(Path(temporary), "B", planner=True))
            github = MergedPagesCLI()
            dispatcher.github = github
            root = parse_task("""TASK_ID = MATH-PAGED-MERGE
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = 1111111111111111111111111111111111111111
TARGET_BRANCH = author/math-paged-merge
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = research/MATH-PAGED-MERGE/**
VALIDATIONS = autopilot_tests
TASK_KIND = MATHEMATICAL
RESEARCH_ROOT = research/MATH-PAGED-MERGE
ROOT_GATE_ISSUE = 61
ROOT_GATE_MARKER = <!-- sff-autopilot:root-authorize:v1:61:MATH-PAGED-MERGE -->
EXPECTED_PR_AUTHOR = yuezidd-eng
NEW_MATHEMATICS = CANDIDATE_ONLY
""")

            def resolve(pr, expected_merge="", expected_head="", expected_root_task=""):
                if int(pr["number"]) != 1:
                    raise DispatchError("ineligible fixture")
                head = str(pr["headRefOid"])
                merge_sha = str(pr["mergeCommit"]["oid"])
                if expected_merge and expected_merge != merge_sha:
                    raise DispatchError("merge changed")
                if expected_head and expected_head != head:
                    raise DispatchError("head changed")
                if expected_root_task and expected_root_task != root.task_id:
                    raise DispatchError("root changed")
                return root, head, merge_sha

            with mock.patch.object(
                    dispatcher, "_require_current_approved_merged_root",
                    side_effect=resolve,
                ):
                dispatcher._post_merge_planner_trigger()
                dispatcher._post_merge_planner_trigger()
            planners = [
                issue for issue in github.issues
                if LABELS["B_PLANNER"] in _label_names(issue)
            ]
            self.assertEqual(len(planners), 1)
            self.assertIn("MERGED_PR = 1", str(planners[0]["body"]))
            self.assertEqual(github.creates, 1)
            cursor = dispatcher.ledger.get(dispatcher._merge_cursor_key()).merge_cursor
            self.assertEqual(cursor["number"], 101)

    def test_GT100_PR_LABELS_PRESERVE_LABEL_101_WITH_ADDITIVE_POST(self):
        github = LabelPagesCLI()
        github.label_pull(
            77, (LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"]),
        )
        self.assertIn("fixture-label-101", github.labels)
        self.assertEqual(len(github.labels), 103)
        self.assertEqual(github.payloads, [{"labels": [
            LABELS["MERGE_READY"], LABELS["HUMAN_MERGE_REQUIRED"],
        ]}])


class AmbiguousIssueService:
    def __init__(self, canonical: dict[str, object]) -> None:
        self.canonical = canonical
        self.issues: list[dict[str, object]] = []
        self.creates = 0
        self.reads = 0
        self.fail_read_after_create = False
        self.crash_read_after_create = False

    def issues_with_marker(self, marker_text: str) -> list[dict[str, object]]:
        self.reads += 1
        if self.issues and self.crash_read_after_create:
            self.crash_read_after_create = False
            raise ProcessDeath("readback crash")
        if self.issues and self.fail_read_after_create:
            self.fail_read_after_create = False
            raise TransientReadFailure("readback unavailable")
        return [
            copy.deepcopy(issue) for issue in self.issues
            if marker_text in str(issue.get("body", ""))
        ]

    def ambiguous_create(self) -> None:
        self.creates += 1
        self.issues.append(copy.deepcopy(self.canonical))
        raise AmbiguousMutationOutcome("client failed after server success")


class ProcessDeath(BaseException):
    pass


def _publication_object(kind: str) -> tuple[str, dict[str, object]]:
    marker_text = "<!-- sff-autopilot:issue67-{} -->".format(kind)
    return marker_text, {
        "number": 1, "title": "canonical " + kind,
        "body": marker_text + "\nsource=19\npr=66\nhead=" + HEAD,
        "author": {"login": DEVICE_B}, "assignees": [{"login": OWNER}],
        "labels": [{"name": LABELS["QUEUED"]}], "state": "OPEN",
        "source": 19, "pr": 66, "head": HEAD,
    }


class AmbiguousPublicationRecoveryTests(unittest.TestCase):
    KINDS = ("smoke", "audit", "repair", "planner", "root-gate", "author")

    @staticmethod
    def _validator(expected: dict[str, object]):
        def validate(actual) -> None:
            if actual != expected:
                raise AuthorityViolation("canonical publication fields changed")
        return validate

    def test_SERVER_SUCCESS_CLIENT_FAILURE_RECONCILES_ALL_SIX_PUBLICATIONS(self):
        for kind in self.KINDS:
            with self.subTest(kind=kind):
                marker_text, canonical = _publication_object(kind)
                service = AmbiguousIssueService(canonical)
                found = ensure_canonical_issue_publication(
                    service, marker_text, service.ambiguous_create,
                    self._validator(canonical),
                )
                self.assertEqual(found, canonical)
                again = ensure_canonical_issue_publication(
                    service, marker_text, service.ambiguous_create,
                    self._validator(canonical),
                )
                self.assertEqual(again, canonical)
                self.assertEqual(service.creates, 1)

    def test_CREATE_SUCCESS_THEN_READ_FAILURE_RECOVERS_ON_COLD_RESTART(self):
        marker_text, canonical = _publication_object("audit")
        service = AmbiguousIssueService(canonical)
        service.fail_read_after_create = True
        with self.assertRaises(AmbiguousPublication):
            ensure_canonical_issue_publication(
                service, marker_text, service.ambiguous_create,
                self._validator(canonical),
            )
        found = ensure_canonical_issue_publication(
            service, marker_text, service.ambiguous_create,
            self._validator(canonical),
        )
        self.assertEqual(found, canonical)
        self.assertEqual(service.creates, 1)

    def test_PROCESS_DEATH_BEFORE_AND_AFTER_MARKER_READBACK_CONVERGES(self):
        marker_text, canonical = _publication_object("repair")
        service = AmbiguousIssueService(canonical)
        service.crash_read_after_create = True
        with self.assertRaises(ProcessDeath):
            ensure_canonical_issue_publication(
                service, marker_text, service.ambiguous_create,
                self._validator(canonical),
            )
        self.assertEqual(ensure_canonical_issue_publication(
            service, marker_text, service.ambiguous_create,
            self._validator(canonical),
        ), canonical)
        self.assertEqual(service.creates, 1)

        marker_text, canonical = _publication_object("planner")
        service = AmbiguousIssueService(canonical)
        crashed = False

        def crash_after_readback(actual) -> None:
            nonlocal crashed
            self._validator(canonical)(actual)
            if not crashed:
                crashed = True
                raise ProcessDeath("after marker readback")

        with self.assertRaises(ProcessDeath):
            ensure_canonical_issue_publication(
                service, marker_text, service.ambiguous_create, crash_after_readback,
            )
        self.assertEqual(ensure_canonical_issue_publication(
            service, marker_text, service.ambiguous_create,
            self._validator(canonical),
        ), canonical)
        self.assertEqual(service.creates, 1)

    def test_DUPLICATE_CANONICAL_MARKERS_FAIL_CLOSED(self):
        marker_text, canonical = _publication_object("author")
        service = AmbiguousIssueService(canonical)
        service.issues = [copy.deepcopy(canonical), {**canonical, "number": 2}]
        with self.assertRaises(AuthorityViolation):
            ensure_canonical_issue_publication(
                service, marker_text, service.ambiguous_create,
                self._validator(canonical),
            )


class SmokeCanonicalService:
    def __init__(self, candidates: list[dict[str, object]], body: str) -> None:
        self.candidates = candidates
        self.body = body
        self.creates = 0

    def verify_identity(self, expected: str) -> None:
        if expected != DEVICE_B:
            raise AssertionError("wrong smoke identity")

    def label_names(self) -> set[str]:
        return set(ALL_LABELS)

    def issues_with_marker(self, marker_text: str) -> list[dict[str, object]]:
        return [
            copy.deepcopy(issue) for issue in self.candidates
            if marker_text in str(issue.get("body", ""))
        ]

    def create_issue(self, title: str, body: str, assignee: str, labels):
        self.creates += 1
        issue = {
            "number": 900 + self.creates, "title": title, "body": body,
            "author": {"login": DEVICE_B}, "assignees": [{"login": assignee}],
            "labels": [{"name": label} for label in labels], "state": "OPEN",
        }
        self.candidates.append(issue)
        return {"number": issue["number"], "url": "https://example.invalid/issues/x"}


class CanonicalSmokeReadbackTests(unittest.TestCase):
    def test_INVALID_CLOSED_PARTIAL_DUPLICATE_LOOKALIKES_DO_NOT_SUPPRESS_SMOKE(self):
        body = issue_body(BASE)
        digest = fields_with_digest(BASE)["SMOKE_CONTRACT_SHA256"]
        marker_text = marker(BASE, digest)
        canonical = {
            "number": 1, "title": smoke_test.SMOKE_TITLE, "body": body,
            "author": {"login": DEVICE_B}, "assignees": [{"login": DEVICE_B}],
            "labels": [{"name": label} for label in SMOKE_ISSUE_LABELS],
            "state": "OPEN",
        }
        candidates: list[dict[str, object]] = []
        mutations = (
            lambda row: row.update(state="CLOSED"),
            lambda row: row.update(author={"login": OWNER}),
            lambda row: row.update(assignees=[{"login": OWNER}]),
            lambda row: row.update(labels=[{"name": LABELS["QUEUED"]}]),
            lambda row: row.update(title="copied smoke"),
            lambda row: row.update(body=marker_text + "\npartial marker object"),
        )
        for number, mutate in enumerate(mutations, 10):
            row = copy.deepcopy(canonical)
            row["number"] = number
            mutate(row)
            candidates.append(row)
        candidates.append(copy.deepcopy(candidates[-1]))
        candidates[-1]["number"] = 99
        service = SmokeCanonicalService(candidates, body)
        with tempfile.TemporaryDirectory() as temporary:
            config = _config(Path(temporary), "B")
            with mock.patch.object(smoke_test.Config, "from_toml", return_value=config), \
                    mock.patch.object(smoke_test, "GitHubCLI", return_value=service), \
                    mock.patch.object(smoke_test, "fetch_and_verify"), \
                    mock.patch.object(smoke_test, "current_head", return_value=BASE):
                self.assertEqual(smoke_test.main(["--config", "fixture.toml"]), 0)
                self.assertEqual(smoke_test.main(["--config", "fixture.toml"]), 0)
        self.assertEqual(service.creates, 1)
        accepted = []
        for candidate in service.candidates:
            try:
                smoke_test._require_canonical_smoke(candidate, body)
            except DispatchError:
                continue
            accepted.append(candidate)
        self.assertEqual(len(accepted), 1)


def _chain_root(task_id: str, base: str, branch: str,
                chain_id: str = "", depth: int = 0) -> Task:
    fields = [
        "TASK_ID = " + task_id,
        "DEVICE = B", "ACCOUNT = yuezidd-eng", "BASE_BRANCH = main",
        "BASE_COMMIT = " + base, "TARGET_BRANCH = " + branch,
        "CANONICAL_CONTROL_WRITE = FORBIDDEN", "RETHLAS_REQUIRED = FALSE",
        "ALLOWED_PATHS = research/{}/**".format(task_id),
        "VALIDATIONS = autopilot_tests", "TASK_KIND = MATHEMATICAL",
        "RESEARCH_ROOT = research/{}".format(task_id),
        "ROOT_GATE_ISSUE = 61",
        "ROOT_GATE_MARKER = <!-- sff-autopilot:root-authorize:v1:61:{} -->".format(task_id),
        "EXPECTED_PR_AUTHOR = yuezidd-eng", "NEW_MATHEMATICS = CANDIDATE_ONLY",
    ]
    if chain_id:
        fields.extend((
            "AUTO_CHAIN_VERSION = v1", "AUTO_CHAIN_ID = " + chain_id,
            "AUTO_CHAIN_DEPTH = " + str(depth),
        ))
    return parse_task("\n".join(fields) + "\n")


class ChainGitHub:
    def __init__(self) -> None:
        self.pulls: list[dict[str, object]] = []
        self.issues: list[dict[str, object]] = []
        self.creates = 0

    def add_merge(self, root: Task) -> None:
        number = len(self.pulls) + 1
        self.pulls.append({
            "number": number, "state": "MERGED", "isDraft": False,
            "mergedAt": "2026-09-03T00:{:02d}:00Z".format(number),
            "headRefOid": "{:040x}".format(8000 + number),
            "headRefName": root.target_branch, "baseRefName": "main",
            "author": {"login": DEVICE_B},
            "headRepository": {"nameWithOwner": REPOSITORY},
            "mergeCommit": {"oid": "{:040x}".format(9000 + number)},
            "body": "fixture", "labels": [], "_root": root,
        })

    def merged_pull_requests(self) -> list[dict[str, object]]:
        return copy.deepcopy(self.pulls)

    def pull(self, number: int) -> dict[str, object]:
        return copy.deepcopy(self.pulls[number - 1])

    def issues_with_marker(self, marker_text: str) -> list[dict[str, object]]:
        return [
            copy.deepcopy(issue) for issue in self.issues
            if marker_text in str(issue.get("body", ""))
        ]

    def create_issue(self, title: str, body: str, assignee: str, labels):
        self.creates += 1
        issue = {
            "number": 1000 + self.creates, "title": title, "body": body,
            "author": {"login": DEVICE_B}, "assignees": [{"login": assignee}],
            "labels": [{"name": label} for label in labels], "state": "OPEN",
        }
        self.issues.append(issue)
        return {"number": issue["number"], "url": "https://example.invalid/issues/x"}

    def edit_issue_labels(self, number: int, add=(), remove=()) -> None:
        issue = next(item for item in self.issues if int(item["number"]) == number)
        names = _label_names(issue)
        names.difference_update(remove)
        names.update(add)
        issue["labels"] = [{"name": name} for name in sorted(names)]


class GlobalAutomaticChainTests(unittest.TestCase):
    def test_AUTHORITY_CHANGE_AFTER_PLANNER_CREATE_BLOCKS_CHILD_AND_RELEASES_SLOT(self):
        with tempfile.TemporaryDirectory() as temporary:
            dispatcher = Dispatcher(_config(Path(temporary), "B", planner=True))
            github = ChainGitHub()
            dispatcher.github = github
            root = _chain_root(
                "MATH-PLANNER-RACE", BASE, "author/math-planner-race",
            )
            github.add_merge(root)
            authority = True

            def resolve(pr, expected_merge="", expected_head="",
                        expected_root_task=""):
                if not authority:
                    raise DispatchError("newer owner decision revoked authority")
                return root, str(pr["headRefOid"]), str(pr["mergeCommit"]["oid"])

            original_create = github.create_issue

            def create_then_revoke(*arguments, **keywords):
                nonlocal authority
                value = original_create(*arguments, **keywords)
                authority = False
                return value

            with mock.patch.object(
                    dispatcher, "_require_current_approved_merged_root",
                    side_effect=resolve,
                ), mock.patch.object(
                    github, "create_issue", side_effect=create_then_revoke,
                ):
                with self.assertRaises(AuthorityViolation):
                    dispatcher._post_merge_planner_trigger()
            chain_id, _ = dispatcher._automatic_chain(root)
            chain = dispatcher.ledger.get(dispatcher._auto_chain_key(chain_id))
            self.assertEqual(chain.chain_count, 0)
            self.assertEqual(chain.counter_reservations, {})
            self.assertEqual(len(github.issues), 1)
            self.assertIn(LABELS["BLOCKED"], _label_names(github.issues[0]))
            self.assertIsNone(
                dispatcher.ledger.get(dispatcher._merge_cursor_key()).merge_cursor,
            )

    def test_PROCESS_DEATH_AFTER_CURSOR_WRITE_RECONCILES_ONE_PLANNER_AND_COUNTER(self):
        with tempfile.TemporaryDirectory() as temporary:
            dispatcher = Dispatcher(_config(Path(temporary), "B", planner=True))
            github = ChainGitHub()
            dispatcher.github = github
            root = _chain_root(
                "MATH-CURSOR-CRASH", BASE, "author/math-cursor-crash",
            )
            github.add_merge(root)

            def resolve(pr, expected_merge="", expected_head="",
                        expected_root_task=""):
                live_root = pr["_root"]
                head = str(pr["headRefOid"])
                merge_sha = str(pr["mergeCommit"]["oid"])
                if expected_merge and expected_merge != merge_sha:
                    raise DispatchError("merge identity changed")
                if expected_head and expected_head != head:
                    raise DispatchError("head identity changed")
                if expected_root_task and expected_root_task != live_root.task_id:
                    raise DispatchError("root identity changed")
                return live_root, head, merge_sha

            original_advance = dispatcher.ledger.advance_merge_cursor
            died = False

            def die_after_cursor(*arguments, **keywords):
                nonlocal died
                value = original_advance(*arguments, **keywords)
                if not died:
                    died = True
                    raise ProcessDeath("after durable cursor write")
                return value

            with mock.patch.object(
                    dispatcher, "_require_current_approved_merged_root",
                    side_effect=resolve,
                ), mock.patch.object(
                    dispatcher.ledger, "advance_merge_cursor",
                    side_effect=die_after_cursor,
                ):
                with self.assertRaises(ProcessDeath):
                    dispatcher._post_merge_planner_trigger()
            chain_id, _ = dispatcher._automatic_chain(root)
            chain_key = dispatcher._auto_chain_key(chain_id)
            pending = dispatcher.ledger.pending_counter_reservations("chain_count")
            self.assertEqual(len(pending), 1)
            self.assertEqual(pending[0]["phase"], "committed")
            self.assertEqual(github.creates, 1)

            fresh = Dispatcher(dispatcher.config)
            fresh.github = github
            with mock.patch.object(
                    fresh, "_require_current_approved_merged_root",
                    side_effect=resolve,
                ):
                fresh._post_merge_planner_trigger()
                fresh._post_merge_planner_trigger()
            self.assertEqual(github.creates, 1)
            chain = fresh.ledger.get(chain_key)
            self.assertEqual(chain.chain_count, 1)
            self.assertEqual(chain.counter_reservations, {})
            self.assertEqual(
                fresh.ledger.get(fresh._merge_cursor_key()).merge_cursor["number"],
                1,
            )

    def test_FOUR_SEQUENTIAL_DESCENDANTS_STOP_AT_THREE_AND_OWNER_CHAINS_INDEPENDENT(self):
        with tempfile.TemporaryDirectory() as temporary:
            dispatcher = Dispatcher(_config(Path(temporary), "B", planner=True))
            github = ChainGitHub()
            dispatcher.github = github
            first = _chain_root("MATH-CHAIN-ROOT", BASE, "author/math-chain-root")
            chain_id, depth = dispatcher._automatic_chain(first)
            self.assertEqual(depth, 0)
            roots = [
                first,
                _chain_root("MATH-CHAIN-ONE", "2" * 40, "author/math-chain-one", chain_id, 1),
                _chain_root("MATH-CHAIN-TWO", "3" * 40, "author/math-chain-two", chain_id, 2),
                _chain_root("MATH-CHAIN-THREE", "4" * 40, "author/math-chain-three", chain_id, 3),
            ]

            def resolve(pr, expected_merge="", expected_head="", expected_root_task=""):
                root = pr["_root"]
                head = str(pr["headRefOid"])
                merge_sha = str(pr["mergeCommit"]["oid"])
                if expected_merge and expected_merge != merge_sha:
                    raise DispatchError("merge identity changed")
                if expected_head and expected_head != head:
                    raise DispatchError("head identity changed")
                if expected_root_task and expected_root_task != root.task_id:
                    raise DispatchError("root identity changed")
                return root, head, merge_sha

            with mock.patch.object(
                    dispatcher, "_require_current_approved_merged_root",
                    side_effect=resolve,
                ):
                for root in roots:
                    github.add_merge(root)
                    dispatcher._post_merge_planner_trigger()
                dispatcher._post_merge_planner_trigger()
                planners = [
                    issue for issue in github.issues
                    if LABELS["B_PLANNER"] in _label_names(issue)
                ]
                checkpoints = [
                    issue for issue in github.issues
                    if LABELS["BLOCKED"] in _label_names(issue)
                ]
                self.assertEqual(len(planners), 3)
                self.assertEqual(len(checkpoints), 1)
                self.assertIn("AUTO_CHAIN_DEPTH = 4", str(checkpoints[0]["body"]))
                chain = dispatcher.ledger.get(dispatcher._auto_chain_key(chain_id))
                self.assertEqual(chain.chain_count, 3)
                self.assertEqual(chain.counter_reservations, {})

                unrelated = _chain_root(
                    "MATH-INDEPENDENT", "6" * 40, "author/math-independent",
                )
                unrelated_id, unrelated_depth = dispatcher._automatic_chain(unrelated)
                self.assertNotEqual(unrelated_id, chain_id)
                self.assertEqual(unrelated_depth, 0)
                github.add_merge(unrelated)
                dispatcher._post_merge_planner_trigger()
                dispatcher._post_merge_planner_trigger()
            planners = [
                issue for issue in github.issues
                if LABELS["B_PLANNER"] in _label_names(issue)
            ]
            self.assertEqual(len(planners), 4)
            self.assertEqual(
                dispatcher.ledger.get(dispatcher._auto_chain_key(unrelated_id)).chain_count,
                1,
            )
            self.assertEqual(github.creates, 5)


if __name__ == "__main__":
    unittest.main()
