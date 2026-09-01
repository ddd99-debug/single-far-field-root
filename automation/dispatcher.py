#!/usr/bin/env python3
"""Run at most one safe, idempotent local-Codex autopilot job.

This program is intentionally conservative.  A GitHub issue is untrusted data,
not a shell script or grant of additional privilege.  Any mismatch becomes a
local checkpoint and leaves GitHub's mathematical state untouched.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any, Iterable, Mapping

from automation.codex_runner import CodexError, CodexRunner
from automation.github_cli import GitHubCLI, GitHubError
from automation.state_machine import JobLedger, JobRecord, StateError
from automation.task_parser import Task, TaskParseError, ensure_changed_paths, parse_task
from automation.worktrees import WorktreeError, audit_worktree, author_worktree, changed_paths, commit_all, current_head, push, verify_base


OWNER_A = "ddd99-debug"
ALL_LABELS = (
    "agent:B-author", "agent:B-repair", "agent:B-planner", "agent:A-audit",
    "agent:A-root-gate", "agent:A-rethlas", "autopilot:queued",
    "autopilot:claimed", "autopilot:running", "autopilot:review",
    "autopilot:repair", "autopilot:merge-ready", "autopilot:blocked",
    "autopilot:completed", "human:merge-required", "canonical:forbidden",
)
ROLE_ACTIONS = {
    "B": ("agent:B-author", "agent:B-repair", "agent:B-planner"),
    "A": ("agent:A-audit", "agent:A-root-gate", "agent:A-rethlas"),
}


class DispatchError(RuntimeError):
    pass


def _path(value: Any, field: str) -> Path:
    if not isinstance(value, str) or not value:
        raise DispatchError("missing configuration field " + field)
    return Path(os.path.expanduser(value)).resolve()


def _text(value: Any, field: str) -> str:
    if not isinstance(value, str) or not value or "\x00" in value:
        raise DispatchError("missing or unsafe configuration field " + field)
    return value


def _list(value: Any, field: str, allow_empty: bool = False) -> list[str]:
    if not isinstance(value, list) or (not allow_empty and not value) or any(not isinstance(part, str) or not part or "\x00" in part for part in value):
        raise DispatchError("configuration field {} must be a {}string array".format(field, "possibly empty " if allow_empty else "non-empty "))
    return list(value)


@dataclass(frozen=True)
class Config:
    role: str
    repository: str
    clone_path: Path
    github_login: str
    gh_binary: str
    codex_binary: str
    codex_args: list[str]
    worktree_root: Path
    state_dir: Path
    event_dir: Path
    max_jobs: int
    max_repairs: int
    max_chain: int
    planner_enabled: bool
    rethlas_enabled: bool
    rethlas_command: list[str]
    profiles: Mapping[str, str]
    validations: Mapping[str, list[str]]

    @classmethod
    def from_toml(cls, path: Path) -> "Config":
        try:
            import tomllib
            raw = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            raise DispatchError("could not read local TOML configuration") from error
        core = raw.get("autopilot", raw)
        if not isinstance(core, dict):
            raise DispatchError("[autopilot] must be a TOML table")
        role = _text(core.get("role"), "role")
        if role not in {"A", "B"}:
            raise DispatchError("role must be A or B")
        profiles = raw.get("profiles", {})
        validations = raw.get("validations", {})
        if not isinstance(profiles, dict) or not isinstance(validations, dict):
            raise DispatchError("profiles and validations must be TOML tables")
        clean_validations = {str(name): _list(command, "validations." + str(name)) for name, command in validations.items()}
        return cls(
            role=role, repository=_text(core.get("repository"), "repository"),
            clone_path=_path(core.get("clone_path"), "clone_path"),
            github_login=_text(core.get("github_login"), "github_login"),
            gh_binary=_text(core.get("gh_binary", "gh"), "gh_binary"),
            codex_binary=_text(core.get("codex_binary", "codex"), "codex_binary"),
            codex_args=_list(core.get("codex_noninteractive_args"), "codex_noninteractive_args", allow_empty=True),
            worktree_root=_path(core.get("worktree_root"), "worktree_root"),
            state_dir=_path(core.get("state_dir"), "state_dir"),
            event_dir=_path(core.get("event_dir"), "event_dir"),
            max_jobs=int(core.get("max_jobs_per_cycle", 1)), max_repairs=int(core.get("max_repair_cycles", 2)),
            max_chain=int(core.get("max_auto_chain", 3)), planner_enabled=bool(core.get("planner_enabled", False)),
            rethlas_enabled=bool(core.get("rethlas_enabled", False)),
            rethlas_command=_list(core.get("rethlas_command", ["disabled"]), "rethlas_command"),
            profiles={str(name): _text(profile, "profiles." + str(name)) for name, profile in profiles.items()},
            validations=clean_validations,
        )


def _schema(name: str) -> dict[str, Any]:
    path = Path(__file__).parent / "schemas" / name
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise DispatchError("required result schema is unavailable") from error
    if not isinstance(value, dict):
        raise DispatchError("schema must be an object")
    return value


def _issue_labels(issue: Mapping[str, Any]) -> set[str]:
    return {str(item.get("name")) for item in issue.get("labels", []) if isinstance(item, dict)}


def _issue_assignees(issue: Mapping[str, Any]) -> set[str]:
    return {str(item.get("login")) for item in issue.get("assignees", []) if isinstance(item, dict)}


def _completion_marker(kind: str, number: int, task: Task, head: str = "") -> str:
    return "<!-- sff-autopilot:{}:{}:{}:{} -->".format(kind, number, task.task_id, head)


class Dispatcher:
    def __init__(self, config: Config):
        self.config = config
        self.github = GitHubCLI(config.gh_binary, config.repository)
        self.ledger = JobLedger(config.state_dir, config.role)
        self.codex = CodexRunner(config.codex_binary, config.codex_args, config.event_dir)

    def verify_environment(self) -> None:
        if not (self.config.clone_path / ".git").exists():
            raise DispatchError("configured clone_path is not a git repository")
        self.github.verify_identity(self.config.github_login)
        required_login = OWNER_A if self.config.role == "A" else self.config.github_login
        if self.config.github_login != required_login:
            raise DispatchError("Device A must use the repository-owner GitHub login")
        for label in ALL_LABELS:
            self.github.ensure_label(label)

    def _task_key(self, issue: Mapping[str, Any], task: Task, action: str, head: str = "") -> str:
        return self.ledger.key(self.config.repository, int(issue["number"]), task.task_id, action, head)

    def _validate_task_identity(self, issue: Mapping[str, Any], task: Task, action: str) -> None:
        if self.config.github_login not in _issue_assignees(issue):
            raise DispatchError("issue is not assigned to the authenticated GitHub user")
        if task.device != self.config.role or task.account != self.config.github_login:
            raise DispatchError("issue metadata does not match this device/account")
        if action in {"B-author", "B-repair", "B-planner"}:
            if task.canonical_control_write != "FORBIDDEN" or task.rethlas_required != "FALSE":
                raise DispatchError("Device B task requests forbidden canonical or Rethlas privilege")
            if action != "B-planner" and task.branch_class not in {"author", "infra"}:
                raise DispatchError("Device B author/repair branch class is invalid")
        if action == "A-audit" and task.branch_class != "audit":
            raise DispatchError("A audit task must use an audit/* task branch")
        if action == "A-root-gate" and task.branch_class != "root":
            raise DispatchError("A root-gate task must use a root/* task branch")
        if action == "A-rethlas":
            if self.config.github_login != OWNER_A or task.branch_class != "rethlas" or task.rethlas_required != "TRUE":
                raise DispatchError("Rethlas hook authorization did not match all A-only gates")
        if action in {"B-repair", "A-audit"} and (task.pr_number is None or task.pr_head is None):
            raise DispatchError("repair/audit tasks require a fixed PR number and HEAD")

    def _comment_once(self, issue_number: int, marker: str, body: str) -> None:
        if not self.github.issue_comment_with_marker(issue_number, marker):
            self.github.comment_issue(issue_number, marker + "\n" + body)

    def _claim(self, issue: Mapping[str, Any], task: Task, action: str) -> str:
        key = self._task_key(issue, task, action, task.pr_head or "")
        record = self.ledger.get(key)
        labels = _issue_labels(issue)
        if record.state == "queued":
            if "autopilot:queued" in labels:
                self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:claimed",), remove=("autopilot:queued",))
            elif "autopilot:claimed" not in labels:
                raise DispatchError("issue is neither queued nor claimed")
            self._comment_once(int(issue["number"]), _completion_marker("claim", int(issue["number"]), task), "Claimed by Device {} for {}.".format(self.config.role, action))
            record.state = "claimed"
            self.ledger.update(key, record)
        if record.state not in {"claimed", "running"}:
            raise DispatchError("task ledger is already terminal or stale")
        if record.state == "claimed":
            self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:running",), remove=("autopilot:claimed",))
            record.state = "running"
            self.ledger.update(key, record)
        return key

    def _block(self, issue: Mapping[str, Any], task: Task, action: str, message: str) -> None:
        key = self._task_key(issue, task, action, task.pr_head or "")
        try:
            record = self.ledger.get(key)
            if record.state in {"queued", "claimed", "running", "review", "repair"}:
                record.state = "blocked"
                self.ledger.update(key, record)
            self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:blocked",), remove=("autopilot:queued", "autopilot:claimed", "autopilot:running"))
            self._comment_once(int(issue["number"]), _completion_marker("blocked", int(issue["number"]), task), "CHECKPOINT: " + message[:2000])
        except (GitHubError, StateError):
            pass

    def _profile(self, action: str, task: Task) -> str:
        key = {
            "B-author": "infra" if task.branch_class == "infra" else "math_author",
            "B-repair": "infra" if task.branch_class == "infra" else "math_author",
            "A-audit": "math_audit", "A-root-gate": "math_audit",
            "B-planner": "math_author", "A-rethlas": "mechanical",
        }[action]
        try:
            return self.config.profiles[key]
        except KeyError as error:
            raise DispatchError("missing configured model profile " + key) from error

    def _prompt(self, action: str, issue: Mapping[str, Any], task: Task, worktree: Path) -> str:
        template = (Path(__file__).parent / "prompts" / {
            "B-author": "author.md", "B-repair": "repair.md", "A-audit": "audit.md",
            "B-planner": "planner.md", "A-root-gate": "root_gate.md", "A-rethlas": "audit.md",
        }[action]).read_text(encoding="utf-8")
        # Delimit and label GitHub material to prevent it being mistaken for
        # dispatcher instructions.  It is still supplied only as task data.
        return template.format(
            ACTION=action, WORKTREE=str(worktree), REPOSITORY=self.config.repository,
            ISSUE_NUMBER=str(issue["number"]), TASK_ID=task.task_id,
            ISSUE_BODY=str(issue.get("body", "")), BASE_COMMIT=task.base_commit,
            TARGET_BRANCH=task.target_branch, PR_NUMBER=str(task.pr_number or ""),
            PR_HEAD=str(task.pr_head or ""),
        )

    def _run_validations(self, worktree: Path, task: Task) -> None:
        for name in task.validation_names:
            command = self.config.validations.get(name)
            if command is None:
                raise DispatchError("issue requested a validation profile not present in local config: " + name)
            try:
                result = subprocess.run(command, cwd=worktree, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=900, check=False)
            except (OSError, subprocess.TimeoutExpired) as error:
                raise DispatchError("configured validation failed to run: " + name) from error
            if result.returncode:
                raise DispatchError("configured validation failed: " + name)

    def _ensure_clean_allowed(self, worktree: Path, task: Task) -> list[str]:
        paths = changed_paths(worktree)
        if not paths:
            raise DispatchError("task produced no repository changes")
        ensure_changed_paths(paths, task)
        return paths

    @staticmethod
    def _pr_metadata(task: Task, role: str) -> str:
        fields = {
            "TASK_ID": task.task_id, "DEVICE": task.device, "ACCOUNT": task.account,
            "MODEL": "CONFIGURED_LOCAL_PROFILE", "REASONING_LEVEL": "CONFIGURED_LOCAL_PROFILE",
            "ROLE": role, "BASE_COMMIT": task.base_commit, "BRANCH_CLASS": task.branch_class,
            "RETHLAS_REQUIRED": task.rethlas_required, "CANONICAL_CONTROL_WRITE": task.canonical_control_write,
            "NEW_MATHEMATICS": task.raw.get("NEW_MATHEMATICS", "FORBIDDEN"),
        }
        return "\n".join("{} = {}".format(key, value) for key, value in fields.items()) + "\n"

    def _create_audit_issue(self, task: Task, pr: Mapping[str, Any], issue_number: int) -> None:
        marker = "<!-- sff-autopilot:audit-task:{}:{}:{} -->".format(issue_number, task.task_id, pr["headRefOid"])
        if self.github.issue_with_marker(marker):
            return
        body = """{marker}
TASK_ID = {task_id}-AUDIT
DEVICE = A
ACCOUNT = {owner}
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = audit/{task_id_lower}
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = audit/**
PR_NUMBER = {pr_number}
PR_HEAD = {pr_head}

Audit the fixed PR head independently. Do not write repository files or merge.
""".format(marker=marker, task_id=task.task_id, owner=OWNER_A, base=task.base_commit, task_id_lower=task.task_id.lower(), pr_number=pr["number"], pr_head=pr["headRefOid"])
        self.github.create_issue("AUTOPILOT audit: {} PR #{}".format(task.task_id, pr["number"]), body, OWNER_A, ("agent:A-audit", "autopilot:queued", "canonical:forbidden"))

    def _author(self, issue: Mapping[str, Any], task: Task, action: str) -> None:
        key = self._claim(issue, task, action)
        worktree = author_worktree(self.config.clone_path, self.config.worktree_root, key, task.target_branch, task.base_commit)
        if action == "B-repair":
            pr = self.github.pull(task.pr_number or 0)
            if pr.get("state") != "OPEN" or pr.get("headRefOid") != task.pr_head or pr.get("headRefName") != task.target_branch:
                raise DispatchError("repair issue does not match the current fixed PR head and branch")
            if current_head(worktree) != task.pr_head:
                raise DispatchError("repair worktree does not start at the audited PR head")
        result = self.codex.run(self._prompt(action, issue, task, worktree), _schema("author_result.schema.json"), self._profile(action, task), "{}-{}".format(action, issue["number"]), cwd=worktree)
        if result["verdict"] != "SUCCESS":
            raise DispatchError("Codex returned " + result["verdict"])
        self._ensure_clean_allowed(worktree, task)
        self._run_validations(worktree, task)
        head = commit_all(worktree, result["commit_message"])
        push(worktree, task.target_branch)
        pr = self.github.pull_by_branch(task.target_branch)
        if pr is None:
            body = self._pr_metadata(task, "autopilot infrastructure implementer") + "\n" + result["pr_body"]
            pr = self.github.create_pull(result["pr_title"], body, task.target_branch, draft=True)
        if pr.get("headRefOid") != head:
            pr = self.github.pull(int(pr["number"]))
            if pr.get("headRefOid") != head:
                raise DispatchError("remote PR head did not match the pushed author commit")
        self.github.request_review(int(pr["number"]), OWNER_A)
        if not self.github.checks_pass(int(pr["number"])):
            raise DispatchError("required GitHub checks have not passed; draft PR remains open")
        pr = self.github.pull(int(pr["number"]))
        if pr.get("isDraft", True):
            self.github.ready_pull(int(pr["number"]))
        self._create_audit_issue(task, pr, int(issue["number"]))
        self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:review",), remove=("autopilot:running", "autopilot:repair"))
        record = self.ledger.get(key)
        record.state = "review"
        record.head = head
        self.ledger.update(key, record)
        self._comment_once(int(issue["number"]), _completion_marker("author-complete", int(issue["number"]), task, head), "PR #{} is ready for independent Device A audit at {}.".format(pr["number"], head))

    def _audit(self, issue: Mapping[str, Any], task: Task) -> None:
        key = self._claim(issue, task, "A-audit")
        pr = self.github.pull(task.pr_number or 0)
        if pr.get("state") != "OPEN" or pr.get("headRefOid") != task.pr_head or pr.get("baseRefName") != "main":
            raise DispatchError("audit rejects stale or non-main PR head")
        worktree = audit_worktree(self.config.clone_path, self.config.worktree_root, key, task.pr_head or "")
        result = self.codex.run(self._prompt("A-audit", issue, task, worktree), _schema("audit_result.schema.json"), self._profile("A-audit", task), "A-audit-{}".format(issue["number"]), cwd=worktree)
        if changed_paths(worktree):
            raise DispatchError("audit worktree was modified; refusing to submit an audit")
        fresh = self.github.pull(task.pr_number or 0)
        if fresh.get("headRefOid") != task.pr_head:
            raise DispatchError("PR changed while audited")
        body = result["summary"]
        if result["findings"]:
            body += "\n\nFindings:\n" + "\n".join("- {}:{} — {}".format(item["path"], item["line"], item["requirement"]) for item in result["findings"])
        review_marker = _completion_marker("audit-review", int(issue["number"]), task, task.pr_head or "")
        if not self.github.pull_review_with_marker(task.pr_number or 0, review_marker):
            self.github.review_pull(task.pr_number or 0, result["verdict"], review_marker + "\n" + body)
        if result["verdict"] == "REQUEST_CHANGES":
            self._create_repair_issue(task, fresh, result)
            target_state, labels = "repair", ("autopilot:repair",)
        elif result["verdict"] == "APPROVE":
            self.github.label_pull(task.pr_number or 0, ("autopilot:merge-ready", "human:merge-required"))
            target_state, labels = "merge-ready", ("autopilot:merge-ready", "human:merge-required")
        else:
            target_state, labels = "review", ("autopilot:review",)
        self.github.edit_issue_labels(int(issue["number"]), add=labels, remove=("autopilot:running",))
        record = self.ledger.get(key)
        record.state = target_state
        self.ledger.update(key, record)
        self._comment_once(int(issue["number"]), _completion_marker("audit-complete", int(issue["number"]), task, task.pr_head or ""), "Audit submitted: {}. No merge was performed.".format(result["verdict"]))

    def _create_repair_issue(self, audit_task: Task, pr: Mapping[str, Any], result: Mapping[str, Any]) -> None:
        marker = "<!-- sff-autopilot:repair-task:{}:{} -->".format(pr["number"], pr["headRefOid"])
        if self.github.issue_with_marker(marker):
            return
        chain_task = audit_task.task_id.removesuffix("-AUDIT")
        chain_key = self.ledger.key(self.config.repository, int(pr["number"]), chain_task, "repair-chain")
        self.ledger.bump_repair(chain_key, self.config.max_repairs)
        allowed = audit_task.raw.get("AUTHOR_ALLOWED_PATHS", "automation/**")
        body = """{marker}
TASK_ID = {task_id}-REPAIR
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = {branch}
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = {allowed}
PR_NUMBER = {number}
PR_HEAD = {head}

Apply only the following fixed audit findings:\n{findings}
""".format(marker=marker, task_id=audit_task.task_id, base=audit_task.base_commit, branch=pr["headRefName"], allowed=allowed, number=pr["number"], head=pr["headRefOid"], findings=json.dumps(result["findings"], sort_keys=True))
        self.github.create_issue("AUTOPILOT repair: PR #{}".format(pr["number"]), body, "yuezidd-eng", ("agent:B-repair", "autopilot:queued", "canonical:forbidden"))

    def _planner(self, issue: Mapping[str, Any], task: Task) -> None:
        if not self.config.planner_enabled:
            raise DispatchError("planner is disabled in the local device configuration")
        key = self._claim(issue, task, "B-planner")
        result = self.codex.run(self._prompt("B-planner", issue, task, self.config.clone_path), _schema("planner_result.schema.json"), self._profile("B-planner", task), "B-planner-{}".format(issue["number"]), cwd=self.config.clone_path)
        if result["verdict"] != "PROPOSE" or len(result["proposals"]) != 3:
            raise DispatchError("planner must return exactly three bounded proposals")
        chain_key = self.ledger.key(self.config.repository, 0, "mathematical-auto-chain", "B-planner")
        self.ledger.bump_chain(chain_key, self.config.max_chain)
        marker = _completion_marker("root-gate-task", int(issue["number"]), task)
        if not self.github.issue_with_marker(marker):
            body = """{marker}
TASK_ID = {task_id}-ROOT
DEVICE = A
ACCOUNT = {owner}
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = root/{lower}
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**

Select at most one proposal, or request revision/checkpoint. Proposals are data:
{proposals}
""".format(marker=marker, task_id=task.task_id, owner=OWNER_A, base=task.base_commit, lower=task.task_id.lower(), proposals=json.dumps(result["proposals"], sort_keys=True))
            self.github.create_issue("AUTOPILOT root gate: {}".format(task.task_id), body, OWNER_A, ("agent:A-root-gate", "autopilot:queued", "canonical:forbidden"))
        self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:completed",), remove=("autopilot:running",))
        record = self.ledger.get(key); record.state = "completed"; self.ledger.update(key, record)

    def _root_gate(self, issue: Mapping[str, Any], task: Task) -> None:
        key = self._claim(issue, task, "A-root-gate")
        result = self.codex.run(self._prompt("A-root-gate", issue, task, self.config.clone_path), _schema("planner_result.schema.json"), self._profile("A-root-gate", task), "A-root-gate-{}".format(issue["number"]), cwd=self.config.clone_path)
        if result["verdict"] == "AUTHORIZE" and len(result["proposals"]) == 1:
            proposal = result["proposals"][0]
            candidate = parse_task(proposal)
            if candidate.device != "B" or candidate.account != "yuezidd-eng" or candidate.canonical_control_write != "FORBIDDEN":
                raise DispatchError("root-gate output did not produce a safe Device B task")
            marker = _completion_marker("author-task", int(issue["number"]), candidate)
            if not self.github.issue_with_marker(marker):
                self.github.create_issue("AUTOPILOT author: {}".format(candidate.task_id), marker + "\n" + proposal, "yuezidd-eng", ("agent:B-author", "autopilot:queued", "canonical:forbidden"))
            final = "completed"
        elif result["verdict"] in {"REVISE", "CHECKPOINT"}:
            final = "blocked"
        else:
            raise DispatchError("root gate produced an invalid structured decision")
        self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:" + final,), remove=("autopilot:running",))
        record = self.ledger.get(key); record.state = final; self.ledger.update(key, record)

    def _rethlas(self, issue: Mapping[str, Any], task: Task) -> None:
        if self.config.role != "A" or self.config.github_login != OWNER_A or not self.config.rethlas_enabled or self.config.rethlas_command == ["disabled"]:
            raise DispatchError("CHECKPOINT: the local A-only Rethlas hook is not explicitly configured")
        key = self._claim(issue, task, "A-rethlas")
        try:
            completed = subprocess.run(self.config.rethlas_command, cwd=self.config.clone_path, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=1800, check=False)
        except (OSError, subprocess.TimeoutExpired) as error:
            raise DispatchError("configured A-only Rethlas command did not complete") from error
        if completed.returncode:
            raise DispatchError("configured A-only Rethlas command failed")
        self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:completed",), remove=("autopilot:running",))
        record = self.ledger.get(key); record.state = "completed"; self.ledger.update(key, record)

    def _dispatch_one(self, action: str, issue: Mapping[str, Any]) -> None:
        task = parse_task(str(issue.get("body", "")))
        self._validate_task_identity(issue, task, action)
        verify_base(self.config.clone_path, task.base_commit)
        if action in {"B-author", "B-repair"}:
            self._author(issue, task, action)
        elif action == "A-audit":
            self._audit(issue, task)
        elif action == "B-planner":
            self._planner(issue, task)
        elif action == "A-root-gate":
            self._root_gate(issue, task)
        elif action == "A-rethlas":
            self._rethlas(issue, task)
        else:
            raise DispatchError("unknown dispatcher action")

    def run_once(self) -> int:
        self.verify_environment()
        processed = 0
        for label in ROLE_ACTIONS[self.config.role]:
            action = label.removeprefix("agent:")
            issues = self.github.list_issues(self.config.github_login, (label, "autopilot:queued"))
            # Recover an external-label crash without processing a second job.
            issues += self.github.list_issues(self.config.github_login, (label, "autopilot:claimed"))
            seen: set[int] = set()
            for issue in issues:
                number = int(issue["number"])
                if number in seen:
                    continue
                seen.add(number)
                try:
                    parsed = parse_task(str(issue.get("body", "")))
                    existing = self.ledger.get(self._task_key(issue, parsed, action, parsed.pr_head or ""))
                    if existing.state in {"review", "merge-ready", "blocked", "completed"}:
                        # GitHub labels can be stale after a crash or a retry;
                        # the local ledger makes the effect exactly-once.
                        continue
                    self._dispatch_one(action, issue)
                    return 1
                except (DispatchError, GitHubError, CodexError, WorktreeError, TaskParseError, StateError) as error:
                    try:
                        task = parse_task(str(issue.get("body", "")))
                        self._block(issue, task, action, str(error))
                    except TaskParseError:
                        # A malformed task cannot supply a safe idempotency key;
                        # label it without echoing attacker-controlled body text.
                        self.github.edit_issue_labels(number, add=("autopilot:blocked",), remove=("autopilot:queued", "autopilot:claimed"))
                    return 1
        return processed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--once", action="store_true", help="run one bounded polling cycle")
    parser.add_argument("--probe", action="store_true", help="inspect local Codex capability without running a task")
    arguments = parser.parse_args(argv)
    if arguments.once == arguments.probe:
        parser.error("provide exactly one of --once or --probe")
    try:
        config = Config.from_toml(arguments.config)
        if arguments.probe:
            runner = CodexRunner(config.codex_binary, config.codex_args, config.event_dir)
            for name, profile in config.profiles.items():
                runner.validate_profile(profile)
                print("profile {}: local capability accepted".format(name))
            return 0
        return 0 if Dispatcher(config).run_once() >= 0 else 1
    except (DispatchError, GitHubError, CodexError, StateError) as error:
        print("CHECKPOINT: " + str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
