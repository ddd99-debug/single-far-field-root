#!/usr/bin/env python3
"""Run at most one safe, idempotent local-Codex autopilot job.

This program is intentionally conservative.  A GitHub issue is untrusted data,
not a shell script or grant of additional privilege.  Any mismatch becomes a
local checkpoint and leaves GitHub's mathematical state untouched.
"""
from __future__ import annotations

import argparse
import base64
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Any, Iterable, Mapping

from automation.codex_runner import CodexError, CodexRunner, Profile, redact, validate_schema
from automation.github_cli import GitHubCLI, GitHubError
from automation.labels import ALL_LABELS, LABELS, provision_all_labels
from automation.smoke_contract import SMOKE_EXPECTED_AUTHOR, verifies as verifies_smoke_contract
from automation.state_machine import JobLedger, JobRecord, StateError, process_lock, transition
from automation.task_parser import Task, TaskParseError, ensure_changed_paths, parse_task
from automation.worktrees import WorktreeError, audit_worktree, author_worktree, changed_between, changed_paths, commit_all, current_head, ensure_fresh_research_root, ensure_safe_delta, fetch_and_verify, push, stage_and_validate, verify_base, verify_remote_branch


OWNER_A = "ddd99-debug"
DEVICE_B = SMOKE_EXPECTED_AUTHOR
CONTRACT_SOURCE_OWNER = "OWNER_AUTHORED"
CONTRACT_SOURCE_EXACT_SMOKE_V3 = "EXACT_CURRENT_SMOKE_V3"
GENERATED_HANDOFF_AUTHOR = DEVICE_B
POST_MERGE_PLANNER_VERSION = "v1"
AUDIT_FINDINGS_VERSION = "v1"
_GENERATED_HANDOFF_ACTIVE_STATES = frozenset((
    LABELS["QUEUED"], LABELS["CLAIMED"], LABELS["RUNNING"],
))
_PLANNER_SOURCE_STATES = frozenset((*_GENERATED_HANDOFF_ACTIVE_STATES, LABELS["COMPLETED"]))
_LEDGER_TO_STATE_LABEL = {
    "queued": LABELS["QUEUED"], "claimed": LABELS["CLAIMED"],
    "running": LABELS["RUNNING"], "review": LABELS["REVIEW"],
    "repair": LABELS["REPAIR"], "merge-ready": LABELS["MERGE_READY"],
    "blocked": LABELS["BLOCKED"], "completed": LABELS["COMPLETED"],
}
_STATE_LABEL_TO_LEDGER = {label: state for state, label in _LEDGER_TO_STATE_LABEL.items()}
_ACTION_FINAL_STATES = {
    "B-author": frozenset(("review", "blocked")),
    "B-repair": frozenset(("review", "blocked")),
    "B-planner": frozenset(("completed", "blocked")),
    "A-audit": frozenset(("review", "repair", "merge-ready", "blocked")),
    "A-root-gate": frozenset(("completed", "blocked")),
    "A-rethlas": frozenset(("blocked",)),
}
_ROOT_GATE_TASK_MARKER = re.compile(
    r"<!-- sff-autopilot:root-gate-task:([1-9][0-9]*):([A-Z][A-Z0-9-]{2,80}): -->"
)
_POST_MERGE_PLANNER_MARKER = re.compile(
    r"<!-- sff-autopilot:post-merge-planner:v1:([1-9][0-9]*):"
    r"([0-9a-f]{40}):([0-9a-f]{40}):([A-Z][A-Z0-9-]{2,80}) -->"
)
ROLE_ACTIONS = {
    "B": ("agent:B-author", "agent:B-repair", "agent:B-planner"),
    "A": ("agent:A-audit", "agent:A-root-gate", "agent:A-rethlas"),
}
ACTION_LABELS = {
    action_label.removeprefix("agent:"): action_label
    for action_labels in ROLE_ACTIONS.values() for action_label in action_labels
}
ROLE_PROFILES = {
    # Device A has no author/planner/mechanical invocation in v1; Rethlas is a
    # hard checkpoint before a runner can be selected.
    "A": ("math_audit",),
    # The planner is intentionally distinct: it is GPT-5.6 Sol/xhigh but read-only.
    "B": ("math_author", "math_planner", "infra", "mechanical"),
}
REQUIRED_CHECKS_BY_KIND = {
    "MATHEMATICAL": ("Validate research PR policy",),
    "INFRASTRUCTURE": ("Validate research PR policy", "test"),
}
ROOT_AUTHORIZATION_VERSION = "v1"
VALIDATION_DIAGNOSTIC_LIMIT = 8000
_VALIDATION_CREDENTIAL_ENV = re.compile(
    r"(?i)(?:api[_-]?key|access[_-]?key|private[_-]?key|token|secret|"
    r"password|authorization|credential|bearer|(?:^|[_-])key(?:[_-]|$))"
)
_VALIDATION_ENV_BLOCKLIST = frozenset({"GIT_ASKPASS", "NETRC", "SSH_AUTH_SOCK"})


class DispatchError(RuntimeError):
    pass


def re_full_sha(value: object) -> bool:
    return isinstance(value, str) and len(value) == 64 and all(character in "0123456789abcdef" for character in value)


def git_sha(value: object) -> bool:
    return isinstance(value, str) and len(value) == 40 and all(character in "0123456789abcdef" for character in value)


def _canonical_findings(findings: object) -> tuple[list[dict[str, object]], str, str]:
    """Validate and encode the one immutable audit-findings representation."""
    if not isinstance(findings, list) or len(findings) > 100:
        raise DispatchError("audit findings are malformed")
    normalized: list[dict[str, object]] = []
    for item in findings:
        if not isinstance(item, dict) or set(item) != {"path", "line", "requirement"}:
            raise DispatchError("audit finding shape is malformed")
        path = item.get("path")
        line = item.get("line")
        requirement = item.get("requirement")
        if (not isinstance(path, str) or len(path) > 500 or
                not isinstance(line, int) or isinstance(line, bool) or
                not isinstance(requirement, str) or len(requirement) > 4000 or
                "<!-- sff-autopilot:" in path or "<!-- sff-autopilot:" in requirement):
            raise DispatchError("audit finding fields are malformed")
        normalized.append({"path": path, "line": line, "requirement": requirement})
    raw = json.dumps(
        normalized, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    return normalized, digest, base64.urlsafe_b64encode(raw).decode("ascii")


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


def _validation_command(value: Any, field: str, python_binary: str) -> list[str]:
    """Accept only locally configured, argv-safe Python validation commands."""
    command = _list(value, field)
    if command[0] != python_binary:
        raise DispatchError(field + " must use the configured absolute python_binary")
    if not os.path.isabs(command[0]):
        raise DispatchError("python_binary must be an absolute executable path")
    if any(part in {"bash", "sh", "eval"} for part in command):
        raise DispatchError(field + " must not invoke a shell")
    return command


def _validation_environment() -> dict[str, str]:
    """Construct the reproducible, credential-free environment for validations."""
    environment = {
        key: value for key, value in os.environ.items()
        if not key.upper().startswith("PYTHON")
        and key.upper() not in _VALIDATION_ENV_BLOCKLIST
        and not _VALIDATION_CREDENTIAL_ENV.search(key)
    }
    environment.update({"PYTHONDONTWRITEBYTECODE": "1", "PYTHONHASHSEED": "0"})
    return environment


def _bounded_head_tail(value: str, limit: int) -> str:
    """Keep failure context from both ends without exceeding ``limit``."""
    if len(value) <= limit:
        return value
    marker = "\n... [output truncated; head and tail retained] ...\n"
    if limit <= len(marker):
        return marker[:limit]
    remaining = limit - len(marker)
    head = remaining // 2
    tail = remaining - head
    return value[:head] + marker + value[-tail:]


def _validation_diagnostic(name: str, returncode: int, stdout: str | None, stderr: str | None) -> str:
    """Render a redacted, bounded failure checkpoint with head and tail context."""
    prefix = "configured validation failed: {} (exit {})".format(name, returncode)
    if len(prefix) >= VALIDATION_DIAGNOSTIC_LIMIT:
        return prefix[:VALIDATION_DIAGNOSTIC_LIMIT]
    output = "\n\n".join(
        "{}:\n{}".format(label, value.strip())
        for label, value in (("stdout", stdout), ("stderr", stderr)) if value
    )
    if not output:
        return prefix
    separator = "\n--- redacted validation output (bounded head/tail) ---\n"
    available = VALIDATION_DIAGNOSTIC_LIMIT - len(prefix) - len(separator)
    if available <= 0:
        return prefix
    excerpt = _bounded_head_tail(redact(output).strip(), available)
    return prefix + separator + excerpt


@dataclass(frozen=True)
class Config:
    role: str
    repository: str
    clone_path: Path
    github_login: str
    gh_binary: str
    codex_binary: str
    worktree_root: Path
    state_dir: Path
    event_dir: Path
    max_jobs: int
    max_repairs: int
    max_chain: int
    planner_enabled: bool
    rethlas_enabled: bool
    rethlas_command: list[str]
    profiles: Mapping[str, Profile]
    validations: Mapping[str, list[str]]
    required_checks: Mapping[str, tuple[str, ...]]
    python_binary: str = "python3"

    def active_profiles(self) -> tuple[str, ...]:
        return ROLE_PROFILES[self.role]

    def checks_for(self, task: Task) -> tuple[str, ...]:
        """Select the immutable task-class check set, never a mutable repair set."""
        try:
            return tuple(self.required_checks[task.task_kind])
        except KeyError as error:
            raise DispatchError("missing required checks for task class " + task.task_kind) from error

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
        profile_args = raw.get("profile_args", {})
        profile_probes = raw.get("profile_probes", {})
        profile_capabilities = raw.get("profile_capabilities", {})
        validations = raw.get("validations", {})
        if not all(isinstance(value, dict) for value in (profiles, profile_args, profile_probes, profile_capabilities, validations)):
            raise DispatchError("profiles, profile arguments, capabilities, and validations must be TOML tables")
        python_binary = _text(core.get("python_binary", "python3"), "python_binary")
        clean_validations = {
            str(name): _validation_command(command, "validations." + str(name), python_binary)
            for name, command in validations.items()
        }
        required_profiles = ROLE_PROFILES[role]
        missing_profiles = [name for name in required_profiles if name not in profiles]
        if missing_profiles:
            raise DispatchError("missing required local profiles: " + ", ".join(missing_profiles))
        configured_profiles: dict[str, Profile] = {}
        for name in required_profiles:
            capability = profile_capabilities.get(name)
            if not isinstance(capability, dict):
                raise DispatchError("missing capability contract for profile " + name)
            configured_profiles[name] = Profile(
                name=name, identifier=_text(profiles[name], "profiles." + name),
                arguments=tuple(_list(profile_args.get(name), "profile_args." + name, allow_empty=True)),
                probe_arguments=tuple(_list(profile_probes.get(name), "profile_probes." + name, allow_empty=True)),
                workspace_mode=_text(capability.get("workspace_mode"), "profile_capabilities." + name + ".workspace_mode"),
                network_enabled=bool(capability.get("network_enabled", True)),
                merge_enabled=bool(capability.get("merge_enabled", True)),
            )
        if len({profile.arguments for profile in configured_profiles.values()}) != len(configured_profiles):
            raise DispatchError("each local model/reasoning profile requires a distinct exact invocation array")
        configured_checks = core.get("required_checks")
        if not isinstance(configured_checks, dict):
            raise DispatchError("required_checks must be an explicit task-class TOML table")
        required_checks: dict[str, tuple[str, ...]] = {}
        for task_kind, expected in REQUIRED_CHECKS_BY_KIND.items():
            checks = tuple(_list(configured_checks.get(task_kind), "required_checks." + task_kind))
            if checks != expected:
                raise DispatchError("required_checks.{} must be exactly {}".format(task_kind, ", ".join(expected)))
            required_checks[task_kind] = checks
        return cls(
            role=role, repository=_text(core.get("repository"), "repository"),
            clone_path=_path(core.get("clone_path"), "clone_path"),
            github_login=_text(core.get("github_login"), "github_login"),
            gh_binary=_text(core.get("gh_binary", "gh"), "gh_binary"),
            codex_binary=_text(core.get("codex_binary", "codex"), "codex_binary"),
            worktree_root=_path(core.get("worktree_root"), "worktree_root"),
            state_dir=_path(core.get("state_dir"), "state_dir"),
            event_dir=_path(core.get("event_dir"), "event_dir"),
            max_jobs=int(core.get("max_jobs_per_cycle", 1)), max_repairs=int(core.get("max_repair_cycles", 2)),
            max_chain=int(core.get("max_auto_chain", 3)), planner_enabled=bool(core.get("planner_enabled", False)),
            rethlas_enabled=bool(core.get("rethlas_enabled", False)),
            rethlas_command=_list(core.get("rethlas_command", ["disabled"]), "rethlas_command"),
            profiles=configured_profiles, validations=clean_validations,
            required_checks=required_checks,
            python_binary=python_binary,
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
        self.codex = CodexRunner(config.codex_binary, config.profiles, config.event_dir, profile_cache_path=config.state_dir / "profile-capabilities.json")

    @staticmethod
    def _issue_state(issue: Mapping[str, Any]) -> str:
        labels = _issue_labels(issue)
        states = labels & set(_STATE_LABEL_TO_LEDGER)
        if len(states) != 1:
            raise DispatchError("Issue must have exactly one autopilot state label")
        return _STATE_LABEL_TO_LEDGER[next(iter(states))]

    @staticmethod
    def _require_canonical_created_issue(issue: Mapping[str, Any], title: str, body: str,
                                         creator: str, assignee: str, action_label: str,
                                         allowed_states: Iterable[str]) -> None:
        if (not isinstance(issue, Mapping) or issue.get("state") != "OPEN" or
                issue.get("title") != title or issue.get("body") != body or
                Dispatcher._author_login(issue) != creator or
                _issue_assignees(issue) != {assignee}):
            raise DispatchError("marker-bearing Issue failed canonical object readback")
        state = Dispatcher._issue_state(issue)
        normalized_allowed = {
            _STATE_LABEL_TO_LEDGER.get(value, value) for value in allowed_states
        }
        if state not in normalized_allowed:
            raise DispatchError("marker-bearing Issue has an impossible lifecycle state")
        expected_labels = {action_label, LABELS["CANONICAL_FORBIDDEN"], _LEDGER_TO_STATE_LABEL[state]}
        if state == "merge-ready":
            expected_labels.add(LABELS["HUMAN_MERGE_REQUIRED"])
        if _issue_labels(issue) != expected_labels:
            raise DispatchError("marker-bearing Issue labels are not canonical")

    def _marker_issues(self, marker: str) -> list[Mapping[str, Any]]:
        reader = getattr(self.github, "issues_with_marker", None)
        if not callable(reader):
            raise DispatchError("GitHub client cannot perform canonical marker-object readback")
        value = reader(marker)
        if not isinstance(value, list) or any(not isinstance(item, Mapping) for item in value):
            raise DispatchError("marker-bearing Issue readback was malformed")
        if len(value) > 1:
            raise DispatchError("multiple Issues contain one supposedly unique idempotency marker")
        return value

    def _ensure_marker_issue(self, marker: str, create: Any, validate: Any) -> Mapping[str, Any]:
        """Create at most once, then require one complete canonical live Issue."""
        matches = self._marker_issues(marker)
        if not matches:
            create()
            matches = self._marker_issues(marker)
        if len(matches) != 1:
            raise DispatchError("marker-bearing Issue was absent after creation")
        validate(matches[0])
        return matches[0]

    @staticmethod
    def _require_worktree_head(worktree: Path, expected: str, context: str) -> None:
        if not git_sha(expected) or current_head(worktree) != expected:
            raise DispatchError(context + " worktree HEAD changed from the exact inspected commit")

    def _model_input_digest(self, action: str, prompt: str, schema_name: str,
                            profile: str, expected_head: str) -> str:
        configured = self.config.profiles.get(profile)
        if configured is None:
            raise DispatchError("model checkpoint names an unavailable profile")
        raw = json.dumps({
            "action": action, "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
            "schema_name": schema_name, "schema": _schema(schema_name),
            "profile": {
                "name": configured.name, "identifier": configured.identifier,
                "arguments": configured.arguments,
                "workspace_mode": configured.workspace_mode,
                "network_enabled": configured.network_enabled,
                "merge_enabled": configured.merge_enabled,
            },
            "worktree_head": expected_head,
        }, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return hashlib.sha256(raw).hexdigest()

    def _load_model_checkpoint(self, key: str, action: str, prompt: str,
                               schema_name: str, profile: str,
                               expected_head: str) -> Mapping[str, Any] | None:
        checkpoint = self.ledger.get(key).model_checkpoint
        if checkpoint is None:
            return None
        expected_input = self._model_input_digest(
            action, prompt, schema_name, profile, expected_head,
        )
        if (checkpoint.get("action") != action or
                checkpoint.get("input_sha256") != expected_input or
                checkpoint.get("worktree_head") != expected_head or
                not isinstance(checkpoint.get("result"), dict)):
            raise DispatchError("durable model decision does not match this exact task and HEAD")
        result = dict(checkpoint["result"])
        try:
            validate_schema(result, _schema(schema_name))
        except CodexError as error:
            raise DispatchError("durable model decision failed schema revalidation") from error
        return result

    def _run_model_once(self, key: str, action: str, issue: Mapping[str, Any], task: Task,
                        worktree: Path, schema_name: str, expected_head: str,
                        event_key: str) -> Mapping[str, Any]:
        """Run once or reuse the exact durable decision after a cold restart."""
        prompt = self._prompt(action, issue, task, worktree)
        profile = self._profile(action, task)
        self._require_worktree_head(worktree, expected_head, "pre-model " + action)
        existing = self._load_model_checkpoint(
            key, action, prompt, schema_name, profile, expected_head,
        )
        if existing is not None:
            return existing
        if changed_paths(worktree):
            raise DispatchError("uncheckpointed worktree changes remain after an interrupted model call")
        input_sha = self._model_input_digest(
            action, prompt, schema_name, profile, expected_head,
        )

        def checkpoint(value: dict[str, Any]) -> None:
            self.ledger.store_model_checkpoint(
                key, action, input_sha, expected_head, value,
            )

        result = self.codex.run(
            prompt, _schema(schema_name), profile, event_key, cwd=worktree,
            result_callback=checkpoint,
        )
        self._require_worktree_head(worktree, expected_head, "post-model " + action)
        # Keep this idempotent store for narrow test adapters and as a direct
        # assertion that the runner callback persisted the exact returned
        # value before any downstream work.
        self.ledger.store_model_checkpoint(
            key, action, input_sha, expected_head, dict(result),
        )
        return result

    def verify_environment(self) -> None:
        if not (self.config.clone_path / ".git").exists():
            raise DispatchError("configured clone_path is not a git repository")
        fetch_and_verify(self.config.clone_path, self.config.repository)
        self.github.verify_identity(self.config.github_login)
        required_login = OWNER_A if self.config.role == "A" else DEVICE_B
        if self.config.github_login != required_login:
            raise DispatchError("configured device role does not use its fixed authenticated GitHub login")
        # Bootstrap validates profiles once and stores a nonsecret fingerprint.
        # Empty queue polling must never cause a Codex/model invocation.
        provision_all_labels(self.github)

    def _task_key(self, issue: Mapping[str, Any], task: Task, action: str, head: str = "") -> str:
        return self.ledger.key(self.config.repository, int(issue["number"]), task.task_id, action, head)

    @staticmethod
    def _author_login(issue: Mapping[str, Any]) -> str:
        author = issue.get("author", {})
        return str(author.get("login", "")) if isinstance(author, dict) else ""

    @staticmethod
    def _pr_author(pr: Mapping[str, Any]) -> str:
        author = pr.get("author", {})
        return str(author.get("login", "")) if isinstance(author, dict) else ""

    def _same_repository(self, pr: Mapping[str, Any]) -> bool:
        """Fail closed unless a PR head names this configured repository exactly.

        Newer GitHub CLI releases expose ``headRepository.nameWithOwner``.
        GitHub CLI 2.45 instead exposes ``headRepository.name`` and the
        separate ``headRepositoryOwner.login``.  A PR author, repository ID,
        branch, or either component on its own is never repository proof.
        """
        if not isinstance(pr, Mapping):
            return False
        repository = pr.get("headRepository")
        if not isinstance(repository, Mapping):
            return False
        name_with_owner = repository.get("nameWithOwner")
        if name_with_owner is not None:
            # A full identity is authoritative.  Never fall back to separate
            # fields when it disagrees, and reject any supplied contradiction.
            if not isinstance(name_with_owner, str) or name_with_owner != self.config.repository:
                return False
            expected_owner, separator, expected_name = self.config.repository.partition("/")
            if not separator or not expected_owner or not expected_name or "/" in expected_name:
                return False
            name = repository.get("name")
            if name is not None and name != expected_name:
                return False
            owner = pr.get("headRepositoryOwner")
            if owner is not None:
                if not isinstance(owner, Mapping) or owner.get("login") != expected_owner:
                    return False
            return True
        expected_owner, separator, expected_name = self.config.repository.partition("/")
        if not separator or not expected_owner or not expected_name or "/" in expected_name:
            return False
        owner = pr.get("headRepositoryOwner")
        return (isinstance(repository.get("name"), str) and repository.get("name") == expected_name and
                isinstance(owner, Mapping) and isinstance(owner.get("login"), str) and
                owner.get("login") == expected_owner)

    def _require_exact_root_pr(self, pr: Mapping[str, Any], root: Task, head: str,
                               context: str) -> None:
        """Require the immutable root task's exact open, ready PR identity."""
        if (not git_sha(head) or not isinstance(pr, Mapping) or pr.get("state") != "OPEN" or
                pr.get("isDraft") is not False or pr.get("headRefOid") != head or
                pr.get("headRefName") != root.target_branch or pr.get("baseRefName") != "main" or
                self._pr_author(pr) != root.expected_pr_author or not self._same_repository(pr)):
            raise DispatchError("{} rejects stale, draft, foreign, wrong-branch, wrong-author, or non-main PR head".format(context))

    @staticmethod
    def _require_generated_issue_envelope(issue: Mapping[str, Any], action_label: str,
                                          assignee: str,
                                          allowed_states: Iterable[str]) -> None:
        """Require the exact GitHub envelope emitted by a dispatcher create.

        The GitHub issue author is deliberately *not* inferred from the
        assignee.  A real Device-B ``gh issue create --assignee ddd99-debug``
        call is authored by Device B.  Creator classification and assignee
        verification therefore remain separate checks.
        """
        if issue.get("state") != "OPEN":
            raise DispatchError("generated issue is not open")
        if _issue_assignees(issue) != {assignee}:
            raise DispatchError("generated issue does not have its one exact assignee")
        labels = _issue_labels(issue)
        allowed = frozenset(allowed_states)
        state_labels = labels & allowed
        expected = {action_label, LABELS["CANONICAL_FORBIDDEN"]}
        # The dispatcher creates exactly these labels, then changes only the
        # one active state label while recovering a crash.  Any extra or
        # conflicting label makes a generated object fail closed.
        if len(state_labels) != 1 or labels - state_labels != expected:
            raise DispatchError("generated issue labels are not its canonical state")

    @staticmethod
    def _require_generated_handoff_envelope(issue: Mapping[str, Any], action_label: str) -> None:
        Dispatcher._require_generated_issue_envelope(
            issue, action_label, OWNER_A, _GENERATED_HANDOFF_ACTIVE_STATES,
        )

    @staticmethod
    def _require_one_canonical_marker(body: str, prefix: str, expected: str,
                                      kind: str) -> None:
        if not isinstance(body, str):
            raise DispatchError(kind + " issue body was malformed")
        markers = re.findall(re.escape(prefix) + r"[^>]* -->", body)
        if markers != [expected]:
            raise DispatchError(kind + " issue lacks one exact canonical dispatcher marker")

    @staticmethod
    def _contract_payload(issue: Mapping[str, Any], task: Task) -> dict[str, Any]:
        """Return the one stable root-contract payload shape.

        Keeping this shape unchanged preserves the byte semantics of existing
        owner-authored contracts.  Non-owner authority is never encoded as a
        caller-controlled flag; it is derived from the live source below.
        """
        return {
            "source_issue": int(issue["number"]), "source_author": Dispatcher._author_login(issue),
            "task_body": str(issue.get("body", "")), "metadata": dict(task.raw),
        }

    @staticmethod
    def _encode_contract_payload(payload: Mapping[str, Any]) -> tuple[str, str]:
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return base64.urlsafe_b64encode(raw).decode("ascii"), hashlib.sha256(raw).hexdigest()

    def _verify_contract_source_authority(self, source_issue: Mapping[str, Any], source: Task,
                                          payload: Mapping[str, Any] | None = None) -> str:
        """Classify one root-contract source, failing closed on every other case.

        The only non-owner class is the complete, current, hash-bound v3 smoke
        issue.  A marker, task ID, branch, assignee, PR author, or digest by
        itself is deliberately not an authority grant.
        """
        if not isinstance(source_issue, Mapping):
            raise DispatchError("root contract source issue was malformed")
        number = source_issue.get("number")
        body = source_issue.get("body")
        if not isinstance(number, int) or isinstance(number, bool) or number < 1:
            raise DispatchError("root contract source issue must have a positive integer number")
        if not isinstance(body, str):
            raise DispatchError("root contract source issue body was malformed")
        try:
            parsed = parse_task(body)
        except TaskParseError as error:
            raise DispatchError("root contract source issue task was malformed") from error
        if dict(parsed.raw) != dict(source.raw):
            raise DispatchError("root contract source issue no longer matches parsed task metadata")

        expected_payload = self._contract_payload(source_issue, parsed)
        if payload is not None:
            if not isinstance(payload, Mapping) or dict(payload) != expected_payload:
                raise DispatchError("root contract payload no longer matches its live source issue")

        author = self._author_login(source_issue)
        if author == OWNER_A:
            return CONTRACT_SOURCE_OWNER
        if author != SMOKE_EXPECTED_AUTHOR:
            raise DispatchError("root contract source is neither owner-authored nor the exact smoke authority")

        # The smoke verifier compares every frozen v3 field (including the
        # marker and digest) to the fetched origin/main SHA.  Keep the explicit
        # base comparison as a second, easy-to-audit stale-main gate.
        fetch_and_verify(self.config.clone_path, self.config.repository)
        fetched_main = current_head(self.config.clone_path, "origin/main")
        if fetched_main != parsed.base_commit:
            raise DispatchError("exact current smoke source is stale after origin/main advanced")
        if not verifies_smoke_contract(body, parsed.raw, fetched_main):
            raise DispatchError("non-owner root contract source is not the exact current smoke contract (v3)")
        if (parsed.task_kind != "INFRASTRUCTURE" or parsed.device != "B" or
                parsed.account != SMOKE_EXPECTED_AUTHOR or
                parsed.expected_pr_author != SMOKE_EXPECTED_AUTHOR):
            raise DispatchError("exact smoke source did not retain frozen Device-B authority fields")
        return CONTRACT_SOURCE_EXACT_SMOKE_V3

    def _canonical_contract(self, issue: Mapping[str, Any], task: Task) -> tuple[str, str]:
        """Serialize a verified original author task for audit/repair replay."""
        self._verify_contract_source_authority(issue, task)
        return self._encode_contract_payload(self._contract_payload(issue, task))

    def _decode_contract(self, encoded: str, expected: str,
                         source_issue: Mapping[str, Any] | None = None) -> tuple[Task, dict[str, Any]]:
        if not encoded or not re_full_sha(expected):
            raise DispatchError("task lacks a hash-bound root author contract")
        try:
            raw = base64.urlsafe_b64decode(encoded.encode("ascii"))
            payload = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError) as error:
            raise DispatchError("author contract is malformed") from error
        if hashlib.sha256(raw).hexdigest() != expected or not isinstance(payload, dict):
            raise DispatchError("author contract hash did not verify")
        if not isinstance(payload.get("source_issue"), int) or isinstance(payload.get("source_issue"), bool) or payload["source_issue"] < 1:
            raise DispatchError("author contract source issue must be a positive integer")
        if not isinstance(payload.get("task_body"), str) or not isinstance(payload.get("metadata"), dict):
            raise DispatchError("author contract payload was malformed")
        source = parse_task(payload["task_body"])
        if payload.get("metadata") != dict(source.raw):
            raise DispatchError("author contract metadata/body mismatch")
        live_source = source_issue if source_issue is not None else self.github.issue(int(payload["source_issue"]))
        self._verify_contract_source_authority(live_source, source, payload)
        return source, payload

    def _read_root_contract(self, task: Task) -> tuple[Task, dict[str, Any]]:
        encoded = task.raw.get("ROOT_AUTHOR_CONTRACT_B64", "")
        expected = task.raw.get("ROOT_AUTHOR_CONTRACT_SHA256", "")
        source, payload = self._decode_contract(encoded, expected)
        if (task.raw.get("ROOT_AUTHOR_TASK_ID") != source.task_id or
                task.raw.get("ROOT_AUTHOR_ISSUE") != str(payload["source_issue"])):
            raise DispatchError("root author identity does not match its immutable contract")
        return source, payload

    @staticmethod
    def _task_body(raw: Mapping[str, str]) -> str:
        """Render metadata deterministically; never render untrusted prose."""
        return "\n".join("{} = {}".format(name, value) for name, value in raw.items())

    @staticmethod
    def _root_authorization_marker(root_gate_issue: int, task_id: str) -> str:
        return "<!-- sff-autopilot:root-authorize:{}:{}:{} -->".format(
            ROOT_AUTHORIZATION_VERSION, root_gate_issue, task_id,
        )

    @staticmethod
    def _root_authorization_payload(root_gate_issue: int, authorized_issue_body: str,
                                    authorized: Task) -> tuple[str, str]:
        """Bind the exact issued task body and every mutable math boundary."""
        payload = {
            "version": ROOT_AUTHORIZATION_VERSION,
            "root_gate_issue": root_gate_issue,
            "root_author_task_id": authorized.task_id,
            "authorized_issue_body": authorized_issue_body,
            "authorized_issue_body_sha256": hashlib.sha256(authorized_issue_body.encode("utf-8")).hexdigest(),
            "authorized_metadata": dict(authorized.raw),
            "base_commit": authorized.base_commit,
            "target_branch": authorized.target_branch,
            "task_kind": authorized.task_kind,
            "research_root": authorized.research_root or "",
            "allowed_paths": list(authorized.allowed_paths),
            "validations": list(authorized.validation_names),
        }
        encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return base64.urlsafe_b64encode(encoded).decode("ascii"), hashlib.sha256(encoded).hexdigest()

    @staticmethod
    def _root_authorization_comment(marker: str, root_gate_issue: int, authorized: Task,
                                    payload_b64: str, digest: str) -> str:
        payload = json.loads(base64.urlsafe_b64decode(payload_b64.encode("ascii")).decode("utf-8"))
        return "\n".join((
            marker,
            "ROOT_AUTHORIZATION_VERSION = " + ROOT_AUTHORIZATION_VERSION,
            "ROOT_GATE_ISSUE = " + str(root_gate_issue),
            "ROOT_AUTHOR_TASK_ID = " + authorized.task_id,
            "AUTHORIZED_AUTHOR_TASK_B64 = " + payload_b64,
            "AUTHORIZED_AUTHOR_TASK_SHA256 = " + digest,
            "AUTHORIZED_AUTHOR_ISSUE_BODY_SHA256 = " + str(payload["authorized_issue_body_sha256"]),
            "BASE_COMMIT = " + authorized.base_commit,
            "TARGET_BRANCH = " + authorized.target_branch,
            "TASK_KIND = " + authorized.task_kind,
            "RESEARCH_ROOT = " + (authorized.research_root or ""),
            "ALLOWED_PATHS = " + ",".join(authorized.allowed_paths),
            "VALIDATIONS = " + ",".join(authorized.validation_names),
            "Root authorization is immutable data; Device B must verify this owner comment before claim or model execution.",
        ))

    @staticmethod
    def _comment_fields(body: str) -> dict[str, str]:
        fields: dict[str, str] = {}
        for name, value in re.findall(r"(?m)^([A-Z][A-Z0-9_]*)\s*=\s*([^\r\n]+?)\s*$", body):
            if name in fields:
                raise DispatchError("duplicate root authorization comment field")
            fields[name] = value
        return fields

    def _verify_root_owner_authorization(self, author_issue: Mapping[str, Any], root: Task) -> None:
        """Accept one immutable owner-authored root authorization comment only.

        The author task issue and the root-gate issue are independently
        mutable GitHub objects.  The comment payload cryptographically binds
        both, and GitHub's immutable comment author is the owner identity.
        """
        if root.task_kind != "MATHEMATICAL":
            return
        if root.root_gate_issue is None or root.root_gate_marker is None:
            raise DispatchError("mathematical root task lacks immutable root authorization reference")
        marker = self._root_authorization_marker(root.root_gate_issue, root.task_id)
        if root.root_gate_marker != marker:
            raise DispatchError("mathematical root task marker is not the current authorization version")
        expected_body = str(author_issue.get("body", ""))
        matching_comments = [
            comment for comment in self.github.issue_comments(root.root_gate_issue)
            if marker in str(comment.get("body", ""))
        ]
        if len(matching_comments) != 1:
            raise DispatchError("mathematical root authorization marker is not unique")
        for comment in matching_comments:
            user = comment.get("user", {})
            if not isinstance(user, dict) or user.get("login") != OWNER_A:
                continue
            try:
                fields = self._comment_fields(str(comment.get("body", "")))
                encoded = fields["AUTHORIZED_AUTHOR_TASK_B64"]
                digest = fields["AUTHORIZED_AUTHOR_TASK_SHA256"]
                raw = base64.urlsafe_b64decode(encoded.encode("ascii"))
                payload = json.loads(raw.decode("utf-8"))
            except (KeyError, ValueError, UnicodeDecodeError, json.JSONDecodeError) as error:
                raise DispatchError("owner root authorization comment is malformed") from error
            if (not re_full_sha(digest) or hashlib.sha256(raw).hexdigest() != digest or
                    fields.get("ROOT_AUTHORIZATION_VERSION") != ROOT_AUTHORIZATION_VERSION or
                    fields.get("ROOT_GATE_ISSUE") != str(root.root_gate_issue) or
                    fields.get("ROOT_AUTHOR_TASK_ID") != root.task_id or
                    fields.get("AUTHORIZED_AUTHOR_ISSUE_BODY_SHA256") != hashlib.sha256(expected_body.encode("utf-8")).hexdigest()):
                raise DispatchError("owner root authorization digest did not verify")
            expected = {
                "version": ROOT_AUTHORIZATION_VERSION,
                "root_gate_issue": root.root_gate_issue,
                "root_author_task_id": root.task_id,
                "authorized_issue_body": expected_body,
                "authorized_issue_body_sha256": hashlib.sha256(expected_body.encode("utf-8")).hexdigest(),
                "authorized_metadata": dict(root.raw),
                "base_commit": root.base_commit,
                "target_branch": root.target_branch,
                "task_kind": root.task_kind,
                "research_root": root.research_root or "",
                "allowed_paths": list(root.allowed_paths),
                "validations": list(root.validation_names),
            }
            if payload != expected:
                raise DispatchError("owner root authorization does not match the full current author task")
            # Redundant visible fields make a bad/mismatched comment fail
            # closed even before an operator decodes the payload.
            visible = {
                "BASE_COMMIT": root.base_commit,
                "TARGET_BRANCH": root.target_branch,
                "TASK_KIND": root.task_kind,
                "RESEARCH_ROOT": root.research_root or "",
                "ALLOWED_PATHS": ",".join(root.allowed_paths),
                "VALIDATIONS": ",".join(root.validation_names),
            }
            if any(fields.get(name) != value for name, value in visible.items()):
                raise DispatchError("owner root authorization visible contract does not match")
            return
        raise DispatchError("mathematical author task lacks a matching owner root authorization comment")

    def _root_handoff(self, task: Task, issue: Mapping[str, Any]) -> tuple[Task, dict[str, Any], str, str, int, int]:
        """Return immutable root data for a first or later audit handoff."""
        if "ROOT_AUTHOR_CONTRACT_B64" in task.raw or "ROOT_AUTHOR_CONTRACT_SHA256" in task.raw:
            root, payload = self._read_root_contract(task)
            encoded = task.raw["ROOT_AUTHOR_CONTRACT_B64"]
            digest = task.raw["ROOT_AUTHOR_CONTRACT_SHA256"]
            cycle = self._repair_cycle(task)
            return root, payload, encoded, digest, int(payload["source_issue"]), cycle
        # A Device-B smoke source is mutable GitHub data.  Re-read it at the
        # last possible point before serializing the immutable root contract.
        # The source visible at claim time must still be byte-identical.
        source_issue = self.github.issue(int(issue["number"]))
        if (source_issue.get("number") != issue.get("number") or
                source_issue.get("body") != issue.get("body") or
                self._author_login(source_issue) != self._author_login(issue)):
            raise DispatchError("author source issue changed before immutable audit handoff")
        source_task = parse_task(str(source_issue.get("body", "")))
        if dict(source_task.raw) != dict(task.raw):
            raise DispatchError("author source metadata changed before immutable audit handoff")
        encoded, digest = self._canonical_contract(source_issue, source_task)
        root, payload = self._decode_contract(encoded, digest, source_issue)
        return root, payload, encoded, digest, int(source_issue["number"]), 0

    def _audit_handoff_body(self, root: Task, contract_b64: str, contract_sha: str,
                            root_issue: int, cycle: int, pr: Mapping[str, Any]) -> str:
        """Render the one canonical B-created, A-assigned audit handoff."""
        marker = "<!-- sff-autopilot:audit-task:{}:{}:{} -->".format(
            root_issue, root.task_id, pr["headRefOid"],
        )
        root_auth = ""
        if root.task_kind == "MATHEMATICAL":
            root_auth = "ROOT_GATE_ISSUE = {}\nROOT_GATE_MARKER = {}\n".format(
                root.root_gate_issue, root.root_gate_marker,
            )
        return """{marker}
TASK_ID = {task_id}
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
ROOT_AUTHOR_TASK_ID = {root_task_id}
ROOT_AUTHOR_ISSUE = {root_issue}
ROOT_AUTHOR_CONTRACT_B64 = {contract_b64}
ROOT_AUTHOR_CONTRACT_SHA256 = {contract_sha}
{root_auth}CHAIN_ID = {chain_id}
REPAIR_CYCLE = {cycle}
EXPECTED_PR_AUTHOR = {expected_author}

Audit the fixed PR head independently. Do not write repository files or merge.
""".format(
            marker=marker, task_id=root.task_id, owner=OWNER_A,
            base=root.base_commit, task_id_lower=root.task_id.lower(),
            pr_number=pr["number"], pr_head=pr["headRefOid"],
            root_task_id=root.task_id, root_issue=root_issue,
            contract_b64=contract_b64, contract_sha=contract_sha,
            root_auth=root_auth, chain_id=self._chain_id(int(pr["number"]), root),
            cycle=cycle, expected_author=root.expected_pr_author,
        )

    def _root_gate_handoff_prefix(self, planner_issue: int, planner: Task) -> str:
        marker = _completion_marker("root-gate-task", planner_issue, planner)
        return """{marker}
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
""".format(
            marker=marker, task_id=planner.task_id, owner=OWNER_A,
            base=planner.base_commit, lower=planner.task_id.lower(),
        )

    def _root_gate_handoff_body(self, planner_issue: int, planner: Task,
                                proposals: list[str]) -> str:
        return self._root_gate_handoff_prefix(planner_issue, planner) + json.dumps(
            proposals, sort_keys=True,
        ) + "\n"

    @staticmethod
    def _validated_planner_proposals(proposals: object, planner: Task) -> list[Task]:
        """Validate the complete Device-B boundary of three proposed tasks."""
        if (not isinstance(proposals, list) or len(proposals) != 3 or
                any(not isinstance(proposal, str) or len(proposal) > 16_000
                    for proposal in proposals)):
            raise DispatchError("planner handoff must contain exactly three bounded proposals")
        try:
            candidates = [parse_task(proposal) for proposal in proposals]
        except TaskParseError as error:
            raise DispatchError("planner handoff contained a non-task proposal") from error
        if len({candidate.task_id for candidate in candidates}) != 3:
            raise DispatchError("planner handoff proposals must have three distinct task identities")
        for candidate in candidates:
            if (candidate.device != "B" or candidate.account != DEVICE_B or
                    candidate.base_commit != planner.base_commit or
                    candidate.branch_class not in {"author", "infra"} or
                    candidate.canonical_control_write != "FORBIDDEN" or
                    candidate.rethlas_required != "FALSE" or
                    candidate.expected_pr_author != DEVICE_B or
                    candidate.pr_number is not None or candidate.pr_head is not None):
                raise DispatchError("planner proposal escaped its exact Device-B base and authority boundary")
        return candidates

    @staticmethod
    def _post_merge_planner_marker(pr_number: int, pr_head: str, merge_sha: str,
                                   root_task_id: str) -> str:
        return "<!-- sff-autopilot:post-merge-planner:{}:{}:{}:{}:{} -->".format(
            POST_MERGE_PLANNER_VERSION, pr_number, pr_head, merge_sha, root_task_id,
        )

    def _require_current_approved_merged_root(self, pr: Mapping[str, Any],
                                              expected_merge: str = "",
                                              expected_head: str = "",
                                              expected_root_task: str = "") -> tuple[Task, str, str]:
        """Resolve one live, current-main merged mathematical PR and its root."""
        number = pr.get("number") if isinstance(pr, Mapping) else None
        merge = pr.get("mergeCommit") if isinstance(pr, Mapping) else None
        merge_sha = str(merge.get("oid", "")) if isinstance(merge, Mapping) else ""
        pr_head = str(pr.get("headRefOid", "")) if isinstance(pr, Mapping) else ""
        if (not isinstance(number, int) or isinstance(number, bool) or number < 1 or
                pr.get("state") != "MERGED" or pr.get("isDraft") is not False or
                not isinstance(pr.get("mergedAt"), str) or not pr.get("mergedAt") or
                pr.get("baseRefName") != "main" or self._pr_author(pr) != DEVICE_B or
                not self._same_repository(pr) or not git_sha(pr_head) or not git_sha(merge_sha)):
            raise DispatchError("post-merge planner source is not one exact merged same-repository PR")
        if expected_merge and merge_sha != expected_merge:
            raise DispatchError("post-merge planner trigger changed its exact merge SHA")
        if expected_head and pr_head != expected_head:
            raise DispatchError("post-merge planner trigger changed its exact PR head")
        root = self._approved_root_for_merged_pr(pr)
        if root is None or root.task_kind != "MATHEMATICAL":
            raise DispatchError("post-merge planner source lacks an exact-head owner-approved mathematical root")
        if expected_root_task and root.task_id != expected_root_task:
            raise DispatchError("post-merge planner trigger changed its root author task")
        fetch_and_verify(self.config.clone_path, self.config.repository)
        if current_head(self.config.clone_path, "origin/main") != merge_sha:
            raise DispatchError("post-merge planner trigger is not based on the exact current origin/main")
        return root, pr_head, merge_sha

    def _post_merge_planner_trigger_body(self, pr_number: int, pr_head: str,
                                         merge_sha: str, root: Task) -> str:
        marker = self._post_merge_planner_marker(pr_number, pr_head, merge_sha, root.task_id)
        return """{marker}
TASK_ID = AUTOPILOT-PLAN-{number}
DEVICE = B
ACCOUNT = {device_b}
BASE_BRANCH = main
BASE_COMMIT = {merge}
TARGET_BRANCH = infra/post-merge-planner-{number}
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/**
TASK_KIND = INFRASTRUCTURE
EXPECTED_PR_AUTHOR = {device_b}
POST_MERGE_TRIGGER_VERSION = {version}
MERGED_PR = {number}
MERGED_PR_HEAD = {pr_head}
MERGE_SHA = {merge}
ROOT_AUTHOR_TASK_ID = {root_task}

Create exactly three bounded planning proposals from this fixed, human-merged mathematical PR. This is read-only planning and cannot authorize a task directly.
""".format(
            marker=marker, number=pr_number, device_b=DEVICE_B, merge=merge_sha,
            version=POST_MERGE_PLANNER_VERSION, pr_head=pr_head,
            root_task=root.task_id,
        )

    def _verify_generated_planner_trigger(self, issue: Mapping[str, Any],
                                          task: Task) -> None:
        """Admit only the exact Device-B object rendered from a live merge."""
        if self._author_login(issue) != DEVICE_B:
            raise DispatchError("generated planner trigger was not created by Device B")
        self._require_generated_issue_envelope(
            issue, LABELS["B_PLANNER"], DEVICE_B, _PLANNER_SOURCE_STATES,
        )
        body = issue.get("body")
        if not isinstance(body, str):
            raise DispatchError("generated planner trigger body was malformed")
        try:
            body_task = parse_task(body)
        except TaskParseError as error:
            raise DispatchError("generated planner trigger metadata was malformed") from error
        if dict(body_task.raw) != dict(task.raw):
            raise DispatchError("generated planner trigger metadata did not match its GitHub body")
        markers = re.findall(r"<!-- sff-autopilot:post-merge-planner:[^>]* -->", body)
        if len(markers) != 1:
            raise DispatchError("generated planner trigger lacks one unique canonical marker")
        match = _POST_MERGE_PLANNER_MARKER.fullmatch(markers[0])
        if match is None:
            raise DispatchError("generated planner trigger marker was malformed")
        pr_number = int(match.group(1))
        pr_head, merge_sha, root_task_id = match.group(2), match.group(3), match.group(4)
        pr = self.github.pull(pr_number)
        if pr.get("number") != pr_number:
            raise DispatchError("generated planner trigger did not resolve its exact merged PR")
        root, live_head, live_merge = self._require_current_approved_merged_root(
            pr, merge_sha, pr_head, root_task_id,
        )
        expected_title = "AUTOPILOT planner trigger: merged PR #{}".format(pr_number)
        if issue.get("title") != expected_title:
            raise DispatchError("generated planner trigger title was not canonical")
        expected_body = self._post_merge_planner_trigger_body(
            pr_number, live_head, live_merge, root,
        )
        if body != expected_body:
            raise DispatchError("B-authored planner issue was not the exact canonical dispatcher trigger")

    def _verify_bounded_planner_source(self, source_issue: Mapping[str, Any],
                                       source: Task) -> None:
        """Verify an owner task or the one exact Device-B post-merge trigger."""
        author = self._author_login(source_issue)
        if author == DEVICE_B:
            self._verify_generated_planner_trigger(source_issue, source)
            return
        if author != OWNER_A:
            raise DispatchError("root-gate planner source has no accepted immutable creator")
        self._require_generated_issue_envelope(
            source_issue, LABELS["B_PLANNER"], DEVICE_B, _PLANNER_SOURCE_STATES,
        )
        if (source.device != "B" or source.account != DEVICE_B or
                source.task_kind != "INFRASTRUCTURE" or source.branch_class != "infra" or
                source.canonical_control_write != "FORBIDDEN" or
                source.rethlas_required != "FALSE"):
            raise DispatchError("root-gate planner source did not retain the Device-B bounded planner contract")

    def _verify_generated_audit_handoff(self, issue: Mapping[str, Any], task: Task) -> None:
        """Accept exactly one B-created audit handoff and no lookalikes."""
        self._require_generated_handoff_envelope(issue, LABELS["A_AUDIT"])
        body = issue.get("body")
        if not isinstance(body, str):
            raise DispatchError("audit issue body was malformed")
        try:
            body_task = parse_task(body)
        except TaskParseError as error:
            raise DispatchError("audit issue task metadata was malformed") from error
        if dict(body_task.raw) != dict(task.raw):
            raise DispatchError("audit issue task metadata did not match its GitHub body")
        root, payload = self._read_root_contract(task)
        self._verify_root_chain(task, root, payload, require_repair=False)
        source_issue = self.github.issue(int(payload["source_issue"]))
        source_task = parse_task(str(source_issue.get("body", "")))
        self._verify_contract_source_authority(source_issue, source_task, payload)
        if source_task.raw != root.raw:
            raise DispatchError("generated audit source did not match its immutable root contract")
        self._verify_root_owner_authorization(source_issue, root)
        canonical_b64, canonical_sha = self._canonical_contract(source_issue, source_task)
        if (task.raw.get("ROOT_AUTHOR_CONTRACT_B64") != canonical_b64 or
                task.raw.get("ROOT_AUTHOR_CONTRACT_SHA256") != canonical_sha):
            raise DispatchError("generated audit did not retain the canonical immutable root contract")
        pr = self.github.pull(task.pr_number or 0)
        if pr.get("number") != task.pr_number:
            raise DispatchError("generated audit did not reread its fixed PR number")
        self._require_exact_root_pr(pr, root, task.pr_head or "", "generated audit handoff")
        expected_marker = "<!-- sff-autopilot:audit-task:{}:{}:{} -->".format(
            payload["source_issue"], root.task_id, task.pr_head,
        )
        self._require_one_canonical_marker(body, "<!-- sff-autopilot:audit-task:",
                                           expected_marker, "audit")
        expected_body = self._audit_handoff_body(
            root, canonical_b64, canonical_sha, int(payload["source_issue"]),
            self._repair_cycle(task), pr,
        )
        if body != expected_body:
            raise DispatchError("B-authored audit issue was not the exact canonical dispatcher handoff")
        expected_title = "AUTOPILOT audit: {} PR #{} cycle {}".format(
            root.task_id, pr["number"], self._repair_cycle(task),
        )
        if issue.get("title") != expected_title:
            raise DispatchError("B-authored audit issue title was not canonical")

    def _verify_generated_root_gate_handoff(self, issue: Mapping[str, Any],
                                            task: Task) -> None:
        """Accept exactly one B-created root-gate handoff and no lookalikes."""
        self._require_generated_handoff_envelope(issue, LABELS["A_ROOT_GATE"])
        body = issue.get("body")
        if not isinstance(body, str):
            raise DispatchError("root-gate issue body was malformed")
        try:
            body_task = parse_task(body)
        except TaskParseError as error:
            raise DispatchError("root-gate issue task metadata was malformed") from error
        if dict(body_task.raw) != dict(task.raw):
            raise DispatchError("root-gate issue task metadata did not match its GitHub body")
        markers = re.findall(r"<!-- sff-autopilot:root-gate-task:[^>]* -->", body)
        if len(markers) != 1:
            raise DispatchError("root-gate issue lacks one exact canonical planner marker")
        marker_match = _ROOT_GATE_TASK_MARKER.fullmatch(markers[0])
        if marker_match is None:
            raise DispatchError("root-gate issue planner marker was malformed")
        planner_number = int(marker_match.group(1))
        planner_issue = self.github.issue(planner_number)
        if planner_issue.get("number") != planner_number:
            raise DispatchError("root-gate planner marker did not resolve its exact source issue")
        planner_body = planner_issue.get("body")
        if not isinstance(planner_body, str):
            raise DispatchError("root-gate planner source body was malformed")
        planner = parse_task(planner_body)
        if planner.task_id != marker_match.group(2):
            raise DispatchError("root-gate planner marker did not name its exact source task")
        self._verify_bounded_planner_source(planner_issue, planner)
        expected_marker = _completion_marker("root-gate-task", planner_number, planner)
        self._require_one_canonical_marker(body, "<!-- sff-autopilot:root-gate-task:",
                                           expected_marker, "root-gate")
        prefix = self._root_gate_handoff_prefix(planner_number, planner)
        if not body.startswith(prefix):
            raise DispatchError("root-gate issue did not preserve the canonical planner handoff header")
        try:
            proposals = json.loads(body[len(prefix):])
        except json.JSONDecodeError as error:
            raise DispatchError("root-gate issue planner proposals were malformed") from error
        self._validated_planner_proposals(proposals, planner)
        if body != self._root_gate_handoff_body(planner_number, planner, proposals):
            raise DispatchError("B-authored root-gate issue was not the exact canonical dispatcher handoff")
        if issue.get("title") != "AUTOPILOT root gate: {}".format(planner.task_id):
            raise DispatchError("B-authored root-gate issue title was not canonical")

    def _root_gate_proposals(self, issue: Mapping[str, Any]) -> list[str]:
        """Recover the exact three live-source proposals bound into a root gate."""
        body = issue.get("body")
        if not isinstance(body, str):
            raise DispatchError("root-gate issue body was malformed")
        markers = re.findall(r"<!-- sff-autopilot:root-gate-task:[^>]* -->", body)
        if len(markers) != 1:
            raise DispatchError("root-gate issue lacks one exact planner marker")
        match = _ROOT_GATE_TASK_MARKER.fullmatch(markers[0])
        if match is None:
            raise DispatchError("root-gate issue planner marker was malformed")
        planner_number = int(match.group(1))
        planner_issue = self.github.issue(planner_number)
        planner = parse_task(str(planner_issue.get("body", "")))
        if planner.task_id != match.group(2):
            raise DispatchError("root-gate planner marker changed its source task")
        self._verify_bounded_planner_source(planner_issue, planner)
        prefix = self._root_gate_handoff_prefix(planner_number, planner)
        if not body.startswith(prefix):
            raise DispatchError("root-gate issue changed its canonical planner header")
        try:
            proposals = json.loads(body[len(prefix):])
        except json.JSONDecodeError as error:
            raise DispatchError("root-gate proposals were malformed") from error
        self._validated_planner_proposals(proposals, planner)
        if body != self._root_gate_handoff_body(planner_number, planner, proposals):
            raise DispatchError("root-gate issue changed its canonical proposal payload")
        return proposals

    def _latest_owner_decision_at_head(self, pr_number: int,
                                       head: str) -> Mapping[str, Any] | None:
        """Return GitHub's latest immutable owner decision at one exact HEAD."""
        reviews = self.github.pull_reviews(pr_number)

        def review_order(item: tuple[int, Mapping[str, Any]]) -> tuple[str, int, int]:
            index, review = item
            review_id = review.get("id")
            try:
                stable_id = int(review_id)
            except (TypeError, ValueError):
                stable_id = index
            return str(review.get("submitted_at", "")), stable_id, index

        controlling = [
            review for _, review in sorted(enumerate(reviews), key=review_order)
            if isinstance(review.get("user"), dict) and
            review["user"].get("login") == OWNER_A and
            review.get("commit_id") == head and
            review.get("state") in {"APPROVED", "CHANGES_REQUESTED", "DISMISSED"}
        ]
        return controlling[-1] if controlling else None

    @staticmethod
    def _audit_review_body(review_marker: str, result: Mapping[str, Any]) -> str:
        summary = result.get("summary")
        if (not isinstance(summary, str) or "<!-- sff-autopilot:" in summary or
                "AUDIT_FINDINGS_B64" in summary):
            raise DispatchError("audit summary contains reserved authority syntax")
        findings, findings_sha, findings_b64 = _canonical_findings(result.get("findings"))
        body = review_marker + "\n" + summary
        if findings:
            body += "\n\nFindings:\n" + "\n".join(
                "- {}:{} — {}".format(item["path"], item["line"], item["requirement"])
                for item in findings
            )
            body += (
                "\n\n<!-- sff-autopilot:audit-findings:{}:{} -->\n"
                "AUDIT_FINDINGS_B64 = {}\n"
            ).format(AUDIT_FINDINGS_VERSION, findings_sha, findings_b64)
        return body

    @staticmethod
    def _findings_from_review(review: Mapping[str, Any],
                              expected_review_marker: str) -> tuple[list[dict[str, object]], str, str]:
        """Recover the exact canonical findings from one immutable owner review."""
        body = review.get("body")
        if not isinstance(body, str):
            raise DispatchError("source owner review body was malformed")
        review_markers = re.findall(r"<!-- sff-autopilot:audit-review:[^>]* -->", body)
        if review_markers != [expected_review_marker]:
            raise DispatchError("source owner review lacks one exact audit marker")
        findings_markers = re.findall(r"<!-- sff-autopilot:audit-findings:[^>]* -->", body)
        tail = re.search(
            r"\n\n<!-- sff-autopilot:audit-findings:v1:([0-9a-f]{64}) -->\n"
            r"AUDIT_FINDINGS_B64 = ([A-Za-z0-9_-]+={0,2})\n\Z",
            body,
        )
        if tail is None or findings_markers != [tail.group(0).splitlines()[2]]:
            raise DispatchError("source owner review lacks one canonical findings binding")
        digest, encoded = tail.group(1), tail.group(2)
        try:
            raw = base64.urlsafe_b64decode(encoded.encode("ascii"))
            findings = json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError) as error:
            raise DispatchError("source owner review findings payload was malformed") from error
        normalized, actual_digest, actual_encoded = _canonical_findings(findings)
        if not normalized or digest != actual_digest or encoded != actual_encoded:
            raise DispatchError("source owner review findings digest did not verify")
        return normalized, digest, hashlib.sha256(body.encode("utf-8")).hexdigest()

    def _ensure_formal_review(self, pr_number: int, event: str, body: str,
                              head: str, marker: str,
                              inspected_worktree: Path | None = None) -> Mapping[str, Any]:
        expected_state = {
            "APPROVE": "APPROVED", "REQUEST_CHANGES": "CHANGES_REQUESTED",
            "COMMENT": "COMMENTED",
        }[event]

        def matches() -> list[Mapping[str, Any]]:
            rows = [
                review for review in self.github.pull_reviews(pr_number)
                if marker in str(review.get("body", ""))
            ]
            if len(rows) > 1:
                raise DispatchError("multiple formal reviews contain one idempotency marker")
            return rows

        rows = matches()
        if not rows:
            if inspected_worktree is not None:
                self._require_worktree_head(
                    inspected_worktree, head, "pre-formal-review mutation",
                )
            self.github.review_pull(pr_number, event, body, head)
            rows = matches()
        if len(rows) != 1:
            raise DispatchError("formal review was absent after publication")
        review = rows[0]
        user = review.get("user", {})
        if (not isinstance(user, Mapping) or user.get("login") != OWNER_A or
                review.get("commit_id") != head or review.get("state") != expected_state or
                review.get("body") != body):
            raise DispatchError("formal review failed canonical exact-head readback")
        return review

    @staticmethod
    def _repair_marker(audit_number: int, pr_number: int, pr_head: str,
                       review_id: int, findings_sha: str) -> str:
        return "<!-- sff-autopilot:repair-task:v2:{}:{}:{}:{}:{} -->".format(
            audit_number, pr_number, pr_head, review_id, findings_sha,
        )

    def _source_change_request(self, audit_issue: Mapping[str, Any], audit_task: Task,
                               pr_number: int, pr_head: str
                               ) -> tuple[Mapping[str, Any], list[dict[str, object]], str, str]:
        expected_marker = _completion_marker(
            "audit-review", int(audit_issue["number"]), audit_task, pr_head,
        )
        review = self._latest_owner_decision_at_head(pr_number, pr_head)
        review_body = str(review.get("body", "")) if review is not None else ""
        review_markers = re.findall(r"<!-- sff-autopilot:audit-review:[^>]* -->", review_body)
        user = review.get("user", {}) if review is not None else {}
        review_id = review.get("id") if review is not None else None
        if (review is None or review.get("state") != "CHANGES_REQUESTED" or
                not isinstance(user, Mapping) or user.get("login") != OWNER_A or
                not isinstance(review_id, int) or isinstance(review_id, bool) or review_id < 1 or
                review.get("commit_id") != pr_head or review_markers != [expected_marker]):
            raise DispatchError("repair task lacks the latest exact-head owner REQUEST_CHANGES review")
        findings, findings_sha, review_sha = self._findings_from_review(
            review, expected_marker,
        )
        return review, findings, findings_sha, review_sha

    def _repair_fields(self, original: Task, audit_task: Task,
                       audit_issue: Mapping[str, Any], pr_number: int,
                       pr_head: str, pr_branch: str, cycle: int,
                       review: Mapping[str, Any], findings_sha: str,
                       review_sha: str, payload: Mapping[str, Any]) -> dict[str, str]:
        repair = dict(original.raw)
        repair.update({
            "TASK_ID": "REPAIR-{}-{}".format(
                hashlib.sha256(original.task_id.encode("utf-8")).hexdigest()[:12].upper(), cycle,
            ),
            "DEVICE": "B", "ACCOUNT": DEVICE_B, "BASE_BRANCH": "main",
            "BASE_COMMIT": original.base_commit, "TARGET_BRANCH": pr_branch,
            "CANONICAL_CONTROL_WRITE": "FORBIDDEN", "RETHLAS_REQUIRED": "FALSE",
            "PR_NUMBER": str(pr_number), "PR_HEAD": pr_head,
            "ROOT_AUTHOR_TASK_ID": original.task_id,
            "ROOT_AUTHOR_ISSUE": str(payload["source_issue"]),
            "ROOT_AUTHOR_CONTRACT_B64": audit_task.raw["ROOT_AUTHOR_CONTRACT_B64"],
            "ROOT_AUTHOR_CONTRACT_SHA256": audit_task.raw["ROOT_AUTHOR_CONTRACT_SHA256"],
            "CHAIN_ID": self._chain_id(pr_number, original), "REPAIR_CYCLE": str(cycle),
            "EXPECTED_PR_AUTHOR": original.expected_pr_author,
            "SOURCE_AUDIT_ISSUE": str(audit_issue["number"]),
            "SOURCE_AUDIT_REVIEW_MARKER": _completion_marker(
                "audit-review", int(audit_issue["number"]), audit_task, pr_head,
            ),
            "SOURCE_AUDIT_REVIEW_ID": str(review["id"]),
            "SOURCE_AUDIT_REVIEW_SHA256": review_sha,
            "SOURCE_AUDIT_FINDINGS_SHA256": findings_sha,
        })
        return repair

    @staticmethod
    def _repair_issue_body(marker: str, fields: Mapping[str, str],
                           findings: object) -> str:
        normalized, _, _ = _canonical_findings(findings)
        canonical = json.dumps(
            normalized, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
        )
        return (
            marker + "\n" + Dispatcher._task_body(fields) +
            "\n\nApply only the following fixed audit findings:\n" + canonical + "\n"
        )

    def _verify_repair_source_audit(self, issue: Mapping[str, Any],
                                    task: Task) -> None:
        """Bind an owner-created repair to the exact A change request it follows."""
        raw_number = task.raw.get("SOURCE_AUDIT_ISSUE", "")
        if not raw_number.isdigit() or int(raw_number) < 1:
            raise DispatchError("repair task lacks its exact source audit Issue")
        audit_number = int(raw_number)
        audit_issue = self.github.issue(audit_number)
        if audit_issue.get("number") != audit_number:
            raise DispatchError("repair source audit Issue number changed")
        self._require_generated_issue_envelope(
            audit_issue, LABELS["A_AUDIT"], OWNER_A,
            (LABELS["RUNNING"], LABELS["REPAIR"]),
        )
        try:
            audit = parse_task(str(audit_issue.get("body", "")))
        except TaskParseError as error:
            raise DispatchError("repair source audit task was malformed") from error
        root, payload = self._read_root_contract(audit)
        self._verify_root_chain(audit, root, payload, require_repair=False)
        source_issue = self.github.issue(int(payload["source_issue"]))
        self._verify_contract_source_authority(source_issue, root, payload)
        self._verify_root_owner_authorization(source_issue, root)
        review, findings, findings_sha, review_sha = self._source_change_request(
            audit_issue, audit, task.pr_number or 0, task.pr_head or "",
        )
        expected_review_marker = _completion_marker(
            "audit-review", audit_number, audit, audit.pr_head or "",
        )
        if (task.raw.get("SOURCE_AUDIT_REVIEW_MARKER") != expected_review_marker or
                task.raw.get("SOURCE_AUDIT_REVIEW_ID") != str(review["id"]) or
                task.raw.get("SOURCE_AUDIT_REVIEW_SHA256") != review_sha or
                task.raw.get("SOURCE_AUDIT_FINDINGS_SHA256") != findings_sha):
            raise DispatchError("repair task changed its immutable owner review binding")
        if (audit.pr_number != task.pr_number or audit.pr_head != task.pr_head or
                audit.raw.get("ROOT_AUTHOR_CONTRACT_B64") != task.raw.get("ROOT_AUTHOR_CONTRACT_B64") or
                audit.raw.get("ROOT_AUTHOR_CONTRACT_SHA256") != task.raw.get("ROOT_AUTHOR_CONTRACT_SHA256") or
                audit.raw.get("CHAIN_ID") != task.raw.get("CHAIN_ID") or
                self._repair_cycle(task) != self._repair_cycle(audit) + 1):
            raise DispatchError("repair task changed its exact audit contract or cycle")
        live_pr = self.github.pull(task.pr_number or 0)
        if (live_pr.get("state") != "OPEN" or
                live_pr.get("headRefName") != task.target_branch or
                live_pr.get("baseRefName") != "main" or
                self._pr_author(live_pr) != task.expected_pr_author or
                not self._same_repository(live_pr)):
            raise DispatchError("repair task no longer names the same open Device-B PR")
        audit_author = self._author_login(audit_issue)
        if audit_author == DEVICE_B:
            contract_b64, contract_sha = self._canonical_contract(source_issue, root)
            expected_body = self._audit_handoff_body(
                root, contract_b64, contract_sha, int(payload["source_issue"]),
                self._repair_cycle(audit),
                {"number": audit.pr_number, "headRefOid": audit.pr_head},
            )
            expected_title = "AUTOPILOT audit: {} PR #{} cycle {}".format(
                root.task_id, audit.pr_number, self._repair_cycle(audit),
            )
            if audit_issue.get("body") != expected_body or audit_issue.get("title") != expected_title:
                raise DispatchError("repair source was not the exact Device-B audit handoff")
        elif audit_author != OWNER_A:
            raise DispatchError("repair source audit has no accepted immutable creator")
        expected_title = "AUTOPILOT repair: PR #{}".format(task.pr_number)
        if issue.get("title") != expected_title:
            raise DispatchError("repair Issue title was not canonical")
        expected_fields = self._repair_fields(
            root, audit, audit_issue, task.pr_number or 0, task.pr_head or "",
            task.target_branch, self._repair_cycle(task), review, findings_sha,
            review_sha, payload,
        )
        if dict(task.raw) != expected_fields:
            raise DispatchError("repair task metadata is not the exact owner-review reconstruction")
        expected_marker = self._repair_marker(
            audit_number, task.pr_number or 0, task.pr_head or "", int(review["id"]), findings_sha,
        )
        self._require_one_canonical_marker(
            str(issue.get("body", "")), "<!-- sff-autopilot:repair-task:",
            expected_marker, "repair",
        )
        if issue.get("body") != self._repair_issue_body(expected_marker, expected_fields, findings):
            raise DispatchError("repair Issue body diverged from the exact owner review findings")

    def _chain_id(self, pr_number: int, root: Task) -> str:
        return "{}|{}|{}".format(self.config.repository, pr_number, root.task_id)

    def _repair_cycle(self, task: Task) -> int:
        raw = task.raw.get("REPAIR_CYCLE", "0")
        if not raw.isdigit() or int(raw) not in {0, 1, 2}:
            raise DispatchError("repair cycle must be exactly 0, 1, or 2")
        return int(raw)

    def _verify_root_chain(self, task: Task, root: Task, payload: Mapping[str, Any], require_repair: bool) -> None:
        if task.pr_number is None or task.pr_head is None:
            raise DispatchError("root contract handoff requires a fixed PR number and head")
        if task.raw.get("CHAIN_ID") != self._chain_id(task.pr_number, root):
            raise DispatchError("task chain ID is not bound to the root author task and PR")
        if task.base_commit != root.base_commit or task.expected_pr_author != root.expected_pr_author:
            raise DispatchError("task changed the root contract base or expected PR author")
        cycle = self._repair_cycle(task)
        if require_repair:
            if cycle not in {1, 2}:
                raise DispatchError("repair task must be in bounded cycle 1 or 2")
            if task.target_branch != root.target_branch or task.task_kind != root.task_kind:
                raise DispatchError("repair task changed the root target branch or task kind")
            if (task.allowed_paths != root.allowed_paths or task.forbidden_paths != root.forbidden_paths or
                    task.validation_names != root.validation_names or task.research_root != root.research_root):
                raise DispatchError("repair task does not exactly preserve the root author contract")
        root_issue = task.raw.get("ROOT_AUTHOR_ISSUE", "")
        if not root_issue.isdigit() or int(payload["source_issue"]) != int(root_issue):
            raise DispatchError("root author issue changed during task handoff")
        if root.task_kind == "MATHEMATICAL" and (
                task.raw.get("ROOT_GATE_ISSUE") != str(root.root_gate_issue) or
                task.raw.get("ROOT_GATE_MARKER") != root.root_gate_marker):
            raise DispatchError("root owner authorization reference was not carried through the chain")

    def _verify_author_provenance(self, issue: Mapping[str, Any], task: Task, action: str) -> None:
        author = self._author_login(issue)
        if action == "B-author":
            # This is the only non-owner entry point.  The classifier admits
            # the complete current v3 smoke contract, never a partial signal.
            self._verify_contract_source_authority(issue, task)
        elif action == "B-planner":
            # An owner may issue an ordinary bounded planner task.  Device B
            # may create only the canonical post-merge trigger reconstructed
            # from the live merged PR, exact owner review, and current main.
            self._verify_bounded_planner_source(issue, task)
            return
        elif author == OWNER_A:
            # Ordinary externally supplied tasks retain strict repository-owner
            # authority.  The B-created A handoffs below are deliberately
            # typed exceptions, not an assignee-derived owner identity.
            pass
        elif author == GENERATED_HANDOFF_AUTHOR and action == "A-audit":
            self._verify_generated_audit_handoff(issue, task)
            return
        elif author == GENERATED_HANDOFF_AUTHOR and action == "A-root-gate":
            self._verify_generated_root_gate_handoff(issue, task)
            return
        else:
            # Repairs, canonical operations, Rethlas, and arbitrary B-authored
            # planner/audit/root-gate lookalikes remain owner-only.
            raise DispatchError("non-author task issue was not created by the repository owner")
        if task.task_kind == "MATHEMATICAL" and action == "B-author":
            if author != OWNER_A or task.root_gate_issue is None or task.root_gate_marker is None:
                raise DispatchError("mathematical author task lacks owner root-gate authorization")
            root = self.github.issue(task.root_gate_issue)
            if root.get("state") != "OPEN" and root.get("state") != "CLOSED":
                raise DispatchError("mathematical author root-gate is not a valid GitHub issue")
            self._verify_root_owner_authorization(issue, task)
        if action == "B-repair":
            root, payload = self._read_root_contract(task)
            self._verify_root_chain(task, root, payload, require_repair=True)
            source_issue = self.github.issue(int(payload["source_issue"]))
            self._verify_contract_source_authority(source_issue, root, payload)
            self._verify_root_owner_authorization(source_issue, root)
            self._verify_repair_source_audit(issue, task)
        if action == "A-audit":
            root, payload = self._read_root_contract(task)
            self._verify_root_chain(task, root, payload, require_repair=False)
            source_issue = self.github.issue(int(payload["source_issue"]))
            self._verify_contract_source_authority(source_issue, root, payload)
            self._verify_root_owner_authorization(source_issue, root)
            expected = "<!-- sff-autopilot:audit-task:{}:{}:{} -->".format(payload["source_issue"], root.task_id, task.pr_head)
            if expected not in str(issue.get("body", "")):
                raise DispatchError("audit issue lacks its canonical author-task marker")
        if action == "A-root-gate":
            if "<!-- sff-autopilot:root-gate-task:" not in str(issue.get("body", "")):
                raise DispatchError("root-gate issue lacks its canonical planner marker")
            self._root_gate_proposals(issue)

    def _validate_task_identity(self, issue: Mapping[str, Any], task: Task, action: str) -> None:
        if _issue_assignees(issue) != {self.config.github_login}:
            raise DispatchError("issue is not assigned only to the authenticated GitHub user")
        if task.device != self.config.role or task.account != self.config.github_login:
            raise DispatchError("issue metadata does not match this device/account")
        if action in {"B-author", "B-repair", "B-planner"}:
            if task.canonical_control_write != "FORBIDDEN" or task.rethlas_required != "FALSE":
                raise DispatchError("Device B task requests forbidden canonical or Rethlas privilege")
            if action != "B-planner" and task.branch_class not in {"author", "infra"}:
                raise DispatchError("Device B author/repair branch class is invalid")
            if task.task_kind == "MATHEMATICAL" and action in {"B-author", "B-repair"} and task.branch_class != "author":
                raise DispatchError("mathematical author/repair tasks require an author/* branch")
        if action == "A-audit" and task.branch_class != "audit":
            raise DispatchError("A audit task must use an audit/* task branch")
        if action == "A-root-gate" and task.branch_class != "root":
            raise DispatchError("A root-gate task must use a root/* task branch")
        if action == "A-rethlas":
            if self.config.github_login != OWNER_A or task.branch_class != "rethlas" or task.rethlas_required != "TRUE":
                raise DispatchError("Rethlas hook authorization did not match all A-only gates")
        if action in {"B-repair", "A-audit"} and (task.pr_number is None or task.pr_head is None):
            raise DispatchError("repair/audit tasks require a fixed PR number and HEAD")
        try:
            action_label = ACTION_LABELS[action]
        except KeyError as error:
            raise DispatchError("unknown dispatcher action envelope") from error
        self._require_generated_issue_envelope(
            issue, action_label, self.config.github_login,
            _GENERATED_HANDOFF_ACTIVE_STATES,
        )
        self._verify_author_provenance(issue, task, action)

    def _reread_and_verify_task(self, issue: Mapping[str, Any], task: Task,
                                action: str) -> tuple[Mapping[str, Any], Task]:
        """Rebind a long-running transition to the same live GitHub Issue."""
        number = issue.get("number") if isinstance(issue, Mapping) else None
        if not isinstance(number, int) or isinstance(number, bool) or number < 1:
            raise DispatchError("task issue number is not a positive integer")
        live = self.github.issue(number)
        if (live.get("number") != number or live.get("body") != issue.get("body") or
                self._author_login(live) != self._author_login(issue)):
            raise DispatchError("task issue changed during the production transition")
        try:
            live_task = parse_task(str(live.get("body", "")))
        except TaskParseError as error:
            raise DispatchError("task issue became malformed during the production transition") from error
        if dict(live_task.raw) != dict(task.raw):
            raise DispatchError("task metadata changed during the production transition")
        self._validate_task_identity(live, live_task, action)
        return live, live_task

    def _ensure_exact_comment(self, issue_number: int, marker: str, expected: str) -> None:
        def matches() -> list[Mapping[str, Any]]:
            rows = [
                comment for comment in self.github.issue_comments(issue_number)
                if marker in str(comment.get("body", ""))
            ]
            if len(rows) > 1:
                raise DispatchError("multiple Issue comments contain one idempotency marker")
            return rows

        rows = matches()
        if not rows:
            self.github.comment_issue(issue_number, expected)
            rows = matches()
        if len(rows) != 1:
            raise DispatchError("Issue comment was absent after publication")
        user = rows[0].get("user", {})
        if (rows[0].get("body") != expected or not isinstance(user, Mapping) or
                user.get("login") != self.config.github_login):
            raise DispatchError("marker-bearing Issue comment failed canonical readback")

    def _comment_once(self, issue_number: int, marker: str, body: str) -> None:
        if not callable(getattr(self.github, "issue_comments", None)):
            # Compatibility for narrow legacy test adapters.  The production
            # GitHub client always takes the strict full-readback path above.
            if not self.github.issue_comment_with_marker(issue_number, marker):
                self.github.comment_issue(issue_number, marker + "\n" + body)
            return
        self._ensure_exact_comment(issue_number, marker, marker + "\n" + body)

    def _claim(self, issue: Mapping[str, Any], task: Task, action: str) -> str:
        key = self._task_key(issue, task, action, task.pr_head or "")
        record = self.ledger.get(key)
        github_state = self._issue_state(issue)
        legal_pairs = {
            "queued": {"queued"},
            "claimed": {"queued", "claimed"},
            "running": {"claimed", "running"},
        }
        if github_state not in legal_pairs or record.state not in legal_pairs[github_state]:
            raise DispatchError(
                "illegal GitHub/ledger recovery pair: {}/{}".format(github_state, record.state),
            )
        if github_state == "queued":
            self.github.edit_issue_labels(
                int(issue["number"]), add=(LABELS["CLAIMED"],), remove=(LABELS["QUEUED"],),
            )
            github_state = "claimed"
        self._comment_once(
            int(issue["number"]), _completion_marker("claim", int(issue["number"]), task),
            "Claimed by Device {} for {}.".format(self.config.role, action),
        )
        if record.state == "queued":
            record.state = transition(record.state, "claimed")
            self.ledger.update(key, record)
        if github_state == "claimed":
            self.github.edit_issue_labels(
                int(issue["number"]), add=(LABELS["RUNNING"],), remove=(LABELS["CLAIMED"],),
            )
            github_state = "running"
        if record.state == "claimed":
            record.state = transition(record.state, "running")
            self.ledger.update(key, record)
        if github_state != "running" or record.state != "running":
            raise DispatchError("claim recovery did not converge on running/running")
        return key

    def _block(self, issue: Mapping[str, Any], task: Task, action: str, message: str) -> None:
        key = self._task_key(issue, task, action, task.pr_head or "")
        try:
            # Publish the reconstructible, idempotent effect before committing
            # the terminal ledger state; the GitHub label remains last.  This
            # leaves no crash window in which a terminal record can suppress
            # its required checkpoint diagnostic.
            self._comment_once(
                int(issue["number"]), _completion_marker("blocked", int(issue["number"]), task),
                "CHECKPOINT: " + _bounded_head_tail(redact(message), VALIDATION_DIAGNOSTIC_LIMIT),
            )
            record = self.ledger.get(key)
            if record.state in {"queued", "claimed", "running", "review", "repair"}:
                record.state = transition(record.state, "blocked")
                self.ledger.update(key, record)
            self._set_issue_state(int(issue["number"]), "blocked")
        except (GitHubError, StateError):
            pass

    def _profile(self, action: str, task: Task) -> str:
        key = {
            "B-author": "infra" if task.branch_class == "infra" else "math_author",
            "B-repair": "infra" if task.branch_class == "infra" else "math_author",
            "A-audit": "math_audit", "A-root-gate": "math_audit",
            "B-planner": "math_planner", "A-rethlas": "mechanical",
        }[action]
        try:
            if key not in self.config.profiles:
                raise KeyError(key)
            required_mode = "read-only" if action in {"A-audit", "A-root-gate", "B-planner"} else "workspace-write"
            if self.config.profiles[key].workspace_mode != required_mode:
                raise DispatchError("configured profile {} does not satisfy {} workspace contract".format(key, required_mode))
            return key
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
                result = subprocess.run(
                    command, cwd=worktree, env=_validation_environment(), text=True,
                    stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                    timeout=900, check=False, shell=False,
                )
            except subprocess.TimeoutExpired as error:
                raise DispatchError("CHECKPOINT: configured validation timed out: " + name) from error
            except OSError as error:
                raise DispatchError("CHECKPOINT: configured validation executable is unavailable: " + name) from error
            if result.returncode:
                raise DispatchError(_validation_diagnostic(name, result.returncode, result.stdout, result.stderr))

    def _ensure_clean_allowed(self, worktree: Path, task: Task, action: str) -> list[str]:
        paths = changed_paths(worktree)
        if not paths:
            raise DispatchError("task produced no repository changes")
        ensure_changed_paths(paths, task, action)
        return paths

    @staticmethod
    def _pr_metadata(task: Task, role: str) -> str:
        fields = {
            "TASK_ID": task.task_id, "DEVICE": task.device, "ACCOUNT": task.account,
            "MODEL": "CONFIGURED_LOCAL_PROFILE", "REASONING_LEVEL": "CONFIGURED_LOCAL_PROFILE",
            "ROLE": role, "BASE_COMMIT": task.base_commit, "BRANCH_CLASS": task.branch_class,
            "RETHLAS_REQUIRED": task.rethlas_required, "CANONICAL_CONTROL_WRITE": task.canonical_control_write,
            "NEW_MATHEMATICS": task.raw.get("NEW_MATHEMATICS", "FORBIDDEN"),
            "AUTO_MERGE_MATH": "FALSE",
        }
        return "\n".join("{} = {}".format(key, value) for key, value in fields.items()) + "\n"

    def _create_audit_issue(self, task: Task, pr: Mapping[str, Any], issue: Mapping[str, Any]) -> None:
        root, payload, contract_b64, contract_sha, root_issue, cycle = self._root_handoff(task, issue)
        self._require_exact_root_pr(pr, root, str(pr.get("headRefOid", "")), "audit handoff")
        marker = "<!-- sff-autopilot:audit-task:{}:{}:{} -->".format(root_issue, root.task_id, pr["headRefOid"])
        body = self._audit_handoff_body(
            root, contract_b64, contract_sha, root_issue, cycle, pr,
        )
        title = "AUTOPILOT audit: {} PR #{} cycle {}".format(
            root.task_id, pr["number"], cycle,
        )
        allowed = set(_GENERATED_HANDOFF_ACTIVE_STATES)
        allowed.update(_ACTION_FINAL_STATES["A-audit"])
        self._ensure_marker_issue(
            marker,
            lambda: self.github.create_issue(
                title, body, OWNER_A,
                (LABELS["A_AUDIT"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
            ),
            lambda found: self._require_canonical_created_issue(
                found, title, body, GENERATED_HANDOFF_AUTHOR, OWNER_A,
                LABELS["A_AUDIT"], allowed,
            ),
        )

    def _author(self, issue: Mapping[str, Any], task: Task, action: str) -> None:
        key = self._claim(issue, task, action)
        fetch_and_verify(self.config.clone_path, self.config.repository)
        verify_base(self.config.clone_path, task.base_commit)
        worktree = author_worktree(self.config.clone_path, self.config.worktree_root, key, task.target_branch, task.base_commit)
        start_head = task.base_commit
        head_before = current_head(worktree)
        if action == "B-repair":
            pr = self.github.pull(task.pr_number or 0)
            if (pr.get("state") != "OPEN" or
                    pr.get("headRefName") != task.target_branch or pr.get("baseRefName") != "main" or
                    self._pr_author(pr) != task.expected_pr_author or not self._same_repository(pr)):
                raise DispatchError("repair issue does not match the fixed PR provenance and branch")
            start_head = task.pr_head or ""
            # A recovered repair may already have pushed its checkpoint-bound
            # commit.  No other live PR head is a legal continuation.
            allowed_live_heads = {start_head}
            if head_before != start_head:
                allowed_live_heads.add(head_before)
            if pr.get("headRefOid") not in allowed_live_heads:
                raise DispatchError("repair issue does not match the audited or recovered PR head")
        if action == "B-author" and task.task_kind == "MATHEMATICAL":
            ensure_fresh_research_root(worktree, task.base_commit, task.research_root or "")
        prompt = self._prompt(action, issue, task, worktree)
        profile = self._profile(action, task)
        result = self._load_model_checkpoint(
            key, action, prompt, "author_result.schema.json", profile, start_head,
        )
        # A committed task head is recoverable after a crash: validate and
        # continue the publish state machine rather than asking Codex to redo it.
        if head_before == start_head:
            result = self._run_model_once(
                key, action, issue, task, worktree, "author_result.schema.json",
                start_head, "{}-{}".format(action, issue["number"]),
            )
            if result["verdict"] != "SUCCESS":
                raise DispatchError("Codex returned " + result["verdict"])
            self._ensure_clean_allowed(worktree, task, action)
            self._run_validations(worktree, task)
            if current_head(worktree) != head_before:
                raise DispatchError("validation-created commit or HEAD change is forbidden")
            self._ensure_clean_allowed(worktree, task, action)
            stage_and_validate(worktree, lambda path: task.permits(path, action))
            head = commit_all(worktree, str(result["commit_message"]))
            # Re-fetch after the model and validations, before accepting the
            # complete local delta.  This also catches a changed origin URL.
            fetch_and_verify(self.config.clone_path, self.config.repository)
            ensure_safe_delta(worktree, start_head, head, lambda path: task.permits(path, action))
            self.ledger.mark_mutation(key, "commit:" + head)
        else:
            # Accept a post-commit restart only when the exact model decision
            # was durably bound to this task and its pre-edit HEAD.  This keeps
            # an arbitrary pre-existing branch commit from becoming progress.
            if result is None:
                raise DispatchError("author worktree advanced without a matching durable model checkpoint")
            head = head_before
            fetch_and_verify(self.config.clone_path, self.config.repository)
            ensure_safe_delta(worktree, start_head, head, lambda path: task.permits(path, action))
        # The model and validations may be long-running.  Re-read the complete
        # authority envelope before the first external publication, not only
        # after a branch and PR already exist.
        self._reread_and_verify_task(issue, task, action)
        if action == "B-repair":
            live_repair_pr = self.github.pull(task.pr_number or 0)
            if (live_repair_pr.get("state") != "OPEN" or
                    live_repair_pr.get("headRefOid") not in {task.pr_head, head} or
                    live_repair_pr.get("headRefName") != task.target_branch or
                    live_repair_pr.get("baseRefName") != "main" or
                    self._pr_author(live_repair_pr) != task.expected_pr_author or
                    not self._same_repository(live_repair_pr)):
                raise DispatchError("repair authority changed before publishing its new head")
        push(worktree, task.target_branch)
        self.ledger.mark_mutation(key, "push:" + head)
        fetch_and_verify(self.config.clone_path, self.config.repository)
        verify_remote_branch(self.config.clone_path, task.target_branch, head)
        pr = self.github.pull_by_branch(task.target_branch)
        if pr is None:
            role = "autopilot infrastructure implementer" if task.task_kind == "INFRASTRUCTURE" else "autopilot mathematical author"
            body = self._pr_metadata(task, role) + "\n" + (str(result["pr_body"]) if result else "Recovered committed author task; contract is hash-bound in the audit handoff.")
            title = str(result["pr_title"]) if result else "AUTOPILOT: " + task.task_id
            pr = self.github.create_pull(title, body, task.target_branch, draft=True)
            self.ledger.mark_mutation(key, "pr:" + str(pr["number"]))
        if pr.get("headRefOid") != head:
            pr = self.github.pull(int(pr["number"]))
            if pr.get("headRefOid") != head:
                raise DispatchError("remote PR head did not match the pushed author commit")
        if self._pr_author(pr) != task.expected_pr_author or pr.get("baseRefName") != "main" or not self._same_repository(pr):
            raise DispatchError("PR provenance did not match the task contract")
        self.github.request_review(int(pr["number"]), OWNER_A)
        required_checks = self.config.checks_for(task)
        # The exact pushed SHA is checked before, and again after, the
        # draft-to-ready transition.  A repair cannot widen this class set.
        self.github.require_named_checks(head, required_checks)
        pr = self.github.pull(int(pr["number"]))
        if pr.get("headRefOid") != head:
            raise DispatchError("PR head changed before moving ready-for-review")
        if pr.get("isDraft", True):
            self.github.ready_pull(int(pr["number"]))
        pr = self.github.pull(int(pr["number"]))
        if pr.get("headRefOid") != head:
            raise DispatchError("PR head changed while moving ready-for-review")
        self.github.require_named_checks(head, required_checks)
        live_issue, live_task = self._reread_and_verify_task(issue, task, action)
        self._create_audit_issue(live_task, pr, live_issue)
        self._comment_once(int(issue["number"]), _completion_marker("author-complete", int(issue["number"]), task, head), "PR #{} is ready for independent Device A audit at {}.".format(pr["number"], head))
        record = self.ledger.get(key)
        record.state = transition(record.state, "review")
        record.head = head
        self.ledger.update(key, record)
        self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:review",), remove=("autopilot:running", "autopilot:repair"))

    def _audit(self, issue: Mapping[str, Any], task: Task) -> None:
        key = self._claim(issue, task, "A-audit")
        original, contract = self._read_root_contract(task)
        self._verify_root_chain(task, original, contract, require_repair=False)
        source_issue = self.github.issue(int(contract["source_issue"]))
        source_task = parse_task(str(source_issue.get("body", "")))
        self._verify_contract_source_authority(source_issue, source_task, contract)
        if source_task.raw != original.raw:
            raise DispatchError("audit author contract no longer matches its source issue")
        fetch_and_verify(self.config.clone_path, self.config.repository)
        verify_base(self.config.clone_path, original.base_commit)
        pr = self.github.pull(task.pr_number or 0)
        self._require_exact_root_pr(pr, original, task.pr_head or "", "audit")
        required_checks = self.config.checks_for(original)
        self.github.require_named_checks(task.pr_head or "", required_checks)
        worktree = audit_worktree(self.config.clone_path, self.config.worktree_root, key, task.pr_head or "")
        fetch_and_verify(self.config.clone_path, self.config.repository)
        self._require_worktree_head(worktree, task.pr_head or "", "pre-audit validation")
        ensure_safe_delta(worktree, original.base_commit, task.pr_head or "", lambda path: original.permits(path, "B-author"))
        result = self._run_model_once(
            key, "A-audit", issue, task, worktree, "audit_result.schema.json",
            task.pr_head or "", "A-audit-{}".format(issue["number"]),
        )
        if changed_paths(worktree):
            raise DispatchError("audit worktree was modified; refusing to submit an audit")
        self._require_worktree_head(worktree, task.pr_head or "", "post-audit decision")
        if result["rethlas_required"]:
            raise DispatchError("CHECKPOINT: audit requires Rethlas; v1 never runs a Rethlas command in a writable clone")
        if result["verdict"] == "APPROVE" and result["findings"]:
            raise DispatchError("APPROVE must not carry findings")
        if result["verdict"] == "REQUEST_CHANGES" and not result["findings"]:
            raise DispatchError("REQUEST_CHANGES requires at least one precise finding")
        live_issue, live_task = self._reread_and_verify_task(issue, task, "A-audit")
        if live_task.raw != task.raw:
            raise DispatchError("audit task changed before formal review")
        fresh = self.github.pull(task.pr_number or 0)
        self._require_exact_root_pr(fresh, original, task.pr_head or "", "post-audit")
        self.github.require_named_checks(task.pr_head or "", required_checks)
        review_marker = _completion_marker("audit-review", int(issue["number"]), task, task.pr_head or "")
        review_body = self._audit_review_body(review_marker, result)
        self._require_worktree_head(worktree, task.pr_head or "", "pre-formal-review")
        self._ensure_formal_review(
            task.pr_number or 0, str(result["verdict"]), review_body,
            task.pr_head or "", review_marker, worktree,
        )
        reviewed = self.github.pull(task.pr_number or 0)
        self._require_exact_root_pr(reviewed, original, task.pr_head or "", "post-review")
        self.github.require_named_checks(task.pr_head or "", required_checks)
        # A review event is immutable, but repair creation and merge-ready
        # labels are separate effects.  Revalidate the live Issue before either.
        live_issue, live_task = self._reread_and_verify_task(issue, task, "A-audit")
        if result["verdict"] == "REQUEST_CHANGES":
            self._require_worktree_head(worktree, task.pr_head or "", "pre-repair-publication")
            if self._create_repair_issue(live_issue, live_task, reviewed, result, worktree):
                target_state, labels = "repair", ("autopilot:repair",)
            else:
                target_state, labels = "blocked", ("autopilot:blocked",)
        elif result["verdict"] == "APPROVE":
            self._require_worktree_head(worktree, task.pr_head or "", "pre-merge-gate-publication")
            self.github.label_pull(task.pr_number or 0, ("autopilot:merge-ready", "human:merge-required"))
            target_state, labels = "merge-ready", ("autopilot:merge-ready", "human:merge-required")
        else:
            target_state, labels = "review", ("autopilot:review",)
        self._require_worktree_head(worktree, task.pr_head or "", "pre-audit-completion")
        self._comment_once(int(issue["number"]), _completion_marker("audit-complete", int(issue["number"]), task, task.pr_head or ""), "Audit submitted: {}. No merge was performed.".format(result["verdict"]))
        record = self.ledger.get(key)
        record.state = transition(record.state, target_state)
        self.ledger.update(key, record)
        self._require_worktree_head(worktree, task.pr_head or "", "pre-audit-label")
        self.github.edit_issue_labels(int(issue["number"]), add=labels, remove=("autopilot:running",))

    def _create_repair_issue(self, audit_issue: Mapping[str, Any], audit_task: Task,
                             pr: Mapping[str, Any], result: Mapping[str, Any],
                             inspected_worktree: Path | None = None) -> bool:
        original, payload = self._read_root_contract(audit_task)
        self._verify_root_chain(audit_task, original, payload, require_repair=False)
        source_issue = self.github.issue(int(payload["source_issue"]))
        self._verify_contract_source_authority(source_issue, original, payload)
        chain_id = self._chain_id(int(pr["number"]), original)
        chain_key = self.ledger.key(self.config.repository, int(pr["number"]), original.task_id, "repair-chain")
        review, findings, findings_sha, review_sha = self._source_change_request(
            audit_issue, audit_task, int(pr["number"]), str(pr["headRefOid"]),
        )
        # The model result is not an independent instruction channel: it must
        # be byte-semantically identical to the findings embedded in the exact
        # immutable review that GitHub just read back.
        normalized_result, result_sha, _ = _canonical_findings(result.get("findings"))
        if normalized_result != findings or result_sha != findings_sha:
            raise DispatchError("repair findings differ from the exact published owner review")
        marker = self._repair_marker(
            int(audit_issue["number"]), int(pr["number"]), str(pr["headRefOid"]),
            int(review["id"]), findings_sha,
        )
        try:
            cycle = self.ledger.reserve_counter(
                chain_key, "repair_cycles", marker, self.config.max_repairs,
            )
        except StateError:
            checkpoint = _completion_marker("repair-limit", int(audit_issue["number"]), audit_task, str(pr["headRefOid"]))
            self._comment_once(int(audit_issue["number"]), checkpoint, "CHECKPOINT: immutable root author repair limit reached; a human/root decision is required. No third repair issue was created.")
            return False
        repair = self._repair_fields(
            original, audit_task, audit_issue, int(pr["number"]), str(pr["headRefOid"]),
            str(pr["headRefName"]), cycle, review, findings_sha, review_sha, payload,
        )
        if repair.get("CHAIN_ID") != chain_id:
            raise DispatchError("repair renderer changed the bounded chain identity")
        body = self._repair_issue_body(marker, repair, findings)
        title = "AUTOPILOT repair: PR #{}".format(pr["number"])
        allowed = set(_GENERATED_HANDOFF_ACTIVE_STATES)
        allowed.update(_ACTION_FINAL_STATES["B-repair"])
        self._ensure_marker_issue(
            marker,
            lambda: (
                self._require_worktree_head(
                    inspected_worktree, audit_task.pr_head or "", "pre-repair-Issue-create",
                ) if inspected_worktree is not None else None,
                self.github.create_issue(
                    title, body, DEVICE_B,
                    (LABELS["B_REPAIR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
                ),
            )[1],
            lambda found: self._require_canonical_created_issue(
                found, title, body, OWNER_A, DEVICE_B, LABELS["B_REPAIR"], allowed,
            ),
        )
        self.ledger.commit_counter(chain_key, "repair_cycles", marker)
        return True

    def _approved_root_for_merged_pr(self, pr: Mapping[str, Any]) -> Task | None:
        """Resolve the latest exact-head controlling owner review to its root."""
        final_head = str(pr.get("headRefOid", ""))
        body = str(pr.get("body", ""))
        if (pr.get("baseRefName") != "main" or not git_sha(final_head) or
                self._pr_author(pr) != DEVICE_B or not self._same_repository(pr) or
                "NEW_MATHEMATICS = CANDIDATE_ONLY" not in body or
                "CANONICAL_CONTROL_WRITE = FORBIDDEN" not in body or
                "AUTO_MERGE_MATH = FALSE" not in body):
            return None
        review = self._latest_owner_decision_at_head(int(pr["number"]), final_head)
        if review is None or review.get("state") != "APPROVED":
            return None
        # A final approval is trustworthy only when it carries the canonical
        # audit marker.  Any later owner change request at the same SHA wins.
        matches = re.findall(r"<!-- sff-autopilot:audit-review:(\d+):([A-Z][A-Z0-9-]{2,80}):([0-9a-f]{40}) -->", str(review.get("body", "")))
        for audit_number, audit_task_id, marker_head in matches:
            if marker_head != final_head:
                continue
            try:
                audit_issue = self.github.issue(int(audit_number))
                audit = parse_task(str(audit_issue.get("body", "")))
                root, payload = self._read_root_contract(audit)
                self._verify_root_chain(audit, root, payload, require_repair=False)
                expected_task_marker = "<!-- sff-autopilot:audit-task:{}:{}:{} -->".format(payload["source_issue"], root.task_id, final_head)
                expected_review_marker = _completion_marker("audit-review", int(audit_number), audit, final_head)
                source = self.github.issue(int(payload["source_issue"]))
                source_task = parse_task(str(source.get("body", "")))
                self._verify_root_owner_authorization(source, root)
                if (audit.task_id != audit_task_id or expected_review_marker not in str(review.get("body", "")) or
                        expected_task_marker not in str(audit_issue.get("body", "")) or
                        audit.pr_number != int(pr["number"]) or audit.pr_head != final_head or
                        source_task.raw != root.raw or self._author_login(source) != OWNER_A or
                        self._canonical_contract(source, source_task) != (audit.raw.get("ROOT_AUTHOR_CONTRACT_B64"), audit.raw.get("ROOT_AUTHOR_CONTRACT_SHA256")) or
                        root.task_kind != "MATHEMATICAL" or root.target_branch != pr.get("headRefName") or
                        root.expected_pr_author != self._pr_author(pr) or
                        root.raw.get("NEW_MATHEMATICS") != "CANDIDATE_ONLY" or
                        root.canonical_control_write != "FORBIDDEN" or root.rethlas_required != "FALSE"):
                    continue
                return root
            except (DispatchError, GitHubError, TaskParseError, ValueError):
                continue
        return None

    def _post_merge_planner_trigger(self) -> None:
        """Queue one bounded planner trigger only after cryptographic audit proof."""
        if self.config.role != "B" or not self.config.planner_enabled:
            return
        for summary in self.github.merged_pull_requests():
            number = summary.get("number") if isinstance(summary, Mapping) else None
            if not isinstance(number, int) or isinstance(number, bool) or number < 1:
                continue
            try:
                pr = self.github.pull(number)
                root, pr_head, merge_sha = self._require_current_approved_merged_root(pr)
            except (DispatchError, GitHubError, TaskParseError, ValueError):
                continue
            marker = self._post_merge_planner_marker(number, pr_head, merge_sha, root.task_id)
            chain_key = self.ledger.key(self.config.repository, number, root.task_id, "B-planner")
            self.ledger.reserve_counter(
                chain_key, "chain_count", marker, self.config.max_chain,
            )
            trigger = self._post_merge_planner_trigger_body(number, pr_head, merge_sha, root)
            title = "AUTOPILOT planner trigger: merged PR #{}".format(number)
            allowed = {"queued", "claimed", "running", "completed", "blocked"}
            self._ensure_marker_issue(
                marker,
                lambda: self.github.create_issue(
                    title, trigger, DEVICE_B,
                    (LABELS["B_PLANNER"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
                ),
                lambda found: self._require_canonical_created_issue(
                    found, title, trigger, DEVICE_B, DEVICE_B,
                    LABELS["B_PLANNER"], allowed,
                ),
            )
            self.ledger.commit_counter(chain_key, "chain_count", marker)

    def _planner(self, issue: Mapping[str, Any], task: Task) -> None:
        if not self.config.planner_enabled:
            raise DispatchError("planner is disabled in the local device configuration")
        key = self._claim(issue, task, "B-planner")
        fetch_and_verify(self.config.clone_path, self.config.repository)
        verify_base(self.config.clone_path, task.base_commit)
        worktree = audit_worktree(self.config.clone_path, self.config.worktree_root, key + "-planner", task.base_commit)
        self._require_worktree_head(worktree, task.base_commit, "pre-planner")
        result = self._run_model_once(
            key, "B-planner", issue, task, worktree, "planner_result.schema.json",
            task.base_commit, "B-planner-{}".format(issue["number"]),
        )
        if changed_paths(worktree):
            raise DispatchError("planner worktree was modified")
        self._require_worktree_head(worktree, task.base_commit, "post-planner decision")
        if result["verdict"] != "PROPOSE" or len(result["proposals"]) != 3:
            raise DispatchError("planner must return exactly three bounded proposals")
        live_issue, live_task = self._reread_and_verify_task(issue, task, "B-planner")
        self._validated_planner_proposals(result["proposals"], live_task)
        marker = _completion_marker("root-gate-task", int(issue["number"]), task)
        body = self._root_gate_handoff_body(
            int(live_issue["number"]), live_task, result["proposals"],
        )
        title = "AUTOPILOT root gate: {}".format(task.task_id)
        allowed = set(_GENERATED_HANDOFF_ACTIVE_STATES)
        allowed.update(_ACTION_FINAL_STATES["A-root-gate"])

        def create_root_gate() -> Mapping[str, Any]:
            self._require_worktree_head(worktree, task.base_commit, "pre-root-gate-handoff")
            return self.github.create_issue(
                title, body, OWNER_A,
                (LABELS["A_ROOT_GATE"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
            )

        self._ensure_marker_issue(
            marker, create_root_gate,
            lambda found: self._require_canonical_created_issue(
                found, title, body, GENERATED_HANDOFF_AUTHOR, OWNER_A,
                LABELS["A_ROOT_GATE"], allowed,
            ),
        )
        self._require_worktree_head(worktree, task.base_commit, "pre-planner-completion")
        record = self.ledger.get(key)
        record.state = transition(record.state, "completed")
        self.ledger.update(key, record)
        self._require_worktree_head(worktree, task.base_commit, "pre-planner-label")
        self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:completed",), remove=("autopilot:running",))

    def _root_gate(self, issue: Mapping[str, Any], task: Task) -> None:
        key = self._claim(issue, task, "A-root-gate")
        fetch_and_verify(self.config.clone_path, self.config.repository)
        verify_base(self.config.clone_path, task.base_commit)
        worktree = audit_worktree(self.config.clone_path, self.config.worktree_root, key + "-root", task.base_commit)
        self._require_worktree_head(worktree, task.base_commit, "pre-root-gate")
        result = self._run_model_once(
            key, "A-root-gate", issue, task, worktree, "planner_result.schema.json",
            task.base_commit, "A-root-gate-{}".format(issue["number"]),
        )
        if changed_paths(worktree):
            raise DispatchError("root-gate worktree was modified")
        self._require_worktree_head(worktree, task.base_commit, "post-root-gate decision")
        live_issue, live_task = self._reread_and_verify_task(issue, task, "A-root-gate")
        if live_task.raw != task.raw:
            raise DispatchError("root-gate task changed before owner authorization")
        issued_proposals = self._root_gate_proposals(live_issue)
        if result["verdict"] == "AUTHORIZE" and len(result["proposals"]) == 1:
            proposal = result["proposals"][0]
            if proposal not in issued_proposals:
                raise DispatchError("root gate attempted to authorize a task outside its exact issued proposals")
            candidate = parse_task(proposal)
            if (candidate.device != "B" or candidate.account != DEVICE_B or
                    candidate.canonical_control_write != "FORBIDDEN" or
                    candidate.rethlas_required != "FALSE"):
                raise DispatchError("root-gate output did not produce a safe Device B task")
            fields = dict(candidate.raw)
            marker = self._root_authorization_marker(int(issue["number"]), candidate.task_id)
            if candidate.task_kind == "MATHEMATICAL":
                fields["ROOT_GATE_ISSUE"] = str(issue["number"])
                fields["ROOT_GATE_MARKER"] = marker
            authorized_body = self._task_body(fields)
            authorized = parse_task(authorized_body)
            task_marker = _completion_marker("author-task", int(issue["number"]), authorized)
            author_issue_body = task_marker + "\n" + authorized_body
            if authorized.task_kind == "MATHEMATICAL":
                payload_b64, digest = self._root_authorization_payload(int(issue["number"]), author_issue_body, authorized)
                expected_comment = self._root_authorization_comment(
                    marker, int(issue["number"]), authorized, payload_b64, digest,
                )
                self._require_worktree_head(worktree, task.base_commit, "pre-root-authorization")
                self._ensure_exact_comment(int(issue["number"]), marker, expected_comment)
            else:
                self._require_worktree_head(worktree, task.base_commit, "pre-root-authorization")
                self._comment_once(int(issue["number"]), marker, "Root authorized exactly one Device B task: {}.".format(authorized.task_id))
            title = "AUTOPILOT author: {}".format(authorized.task_id)
            allowed = set(_GENERATED_HANDOFF_ACTIVE_STATES)
            allowed.update(_ACTION_FINAL_STATES["B-author"])

            def create_author_task() -> Mapping[str, Any]:
                self._require_worktree_head(worktree, task.base_commit, "pre-author-handoff")
                return self.github.create_issue(
                    title, author_issue_body, DEVICE_B,
                    (LABELS["B_AUTHOR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"]),
                )

            self._ensure_marker_issue(
                task_marker, create_author_task,
                lambda found: self._require_canonical_created_issue(
                    found, title, author_issue_body, OWNER_A, DEVICE_B,
                    LABELS["B_AUTHOR"], allowed,
                ),
            )
            final = "completed"
        elif result["verdict"] in {"REVISE", "CHECKPOINT"}:
            final = "blocked"
        else:
            raise DispatchError("root gate produced an invalid structured decision")
        self._require_worktree_head(worktree, task.base_commit, "pre-root-gate-completion")
        record = self.ledger.get(key)
        record.state = transition(record.state, final)
        self.ledger.update(key, record)
        self._require_worktree_head(worktree, task.base_commit, "pre-root-gate-label")
        self.github.edit_issue_labels(int(issue["number"]), add=("autopilot:" + final,), remove=("autopilot:running",))

    def _rethlas(self, issue: Mapping[str, Any], task: Task) -> None:
        raise DispatchError("CHECKPOINT: v1 never executes Rethlas; create an isolated guarded rethlas/* handoff outside this dispatcher")

    def _dispatch_one(self, action: str, issue: Mapping[str, Any]) -> None:
        issue = self.github.issue(int(issue["number"]))
        task = parse_task(str(issue.get("body", "")))
        # Refresh before provenance checks too: smoke authorization binds the
        # issue to the current fetched main head, not a stale local ref.
        fetch_and_verify(self.config.clone_path, self.config.repository)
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

    def _set_issue_state(self, number: int, state: str) -> None:
        if state not in _LEDGER_TO_STATE_LABEL:
            raise DispatchError("cannot publish an unknown autopilot state")
        desired = _LEDGER_TO_STATE_LABEL[state]
        add = [desired]
        if state == "merge-ready":
            add.append(LABELS["HUMAN_MERGE_REQUIRED"])
        remove = [label for label in _STATE_LABEL_TO_LEDGER if label != desired]
        if state != "merge-ready":
            remove.append(LABELS["HUMAN_MERGE_REQUIRED"])
        self.github.edit_issue_labels(number, add=tuple(add), remove=tuple(remove))

    def _verify_readonly_recovery_head(self, action: str, issue: Mapping[str, Any],
                                       task: Task, key: str) -> None:
        if action not in {"A-audit", "B-planner", "A-root-gate"}:
            return
        if action == "A-audit":
            expected = task.pr_head or ""
            suffix = key
            schema_name = "audit_result.schema.json"
        elif action == "B-planner":
            expected = task.base_commit
            suffix = key + "-planner"
            schema_name = "planner_result.schema.json"
        else:
            expected = task.base_commit
            suffix = key + "-root"
            schema_name = "planner_result.schema.json"
        worktree = audit_worktree(
            self.config.clone_path, self.config.worktree_root, suffix, expected,
        )
        self._require_worktree_head(worktree, expected, "terminal recovery")
        if changed_paths(worktree):
            raise DispatchError("terminal recovery worktree is not read-only clean")
        prompt = self._prompt(action, issue, task, worktree)
        profile = self._profile(action, task)
        if self._load_model_checkpoint(
                key, action, prompt, schema_name, profile, expected) is None:
            raise DispatchError("terminal read-only recovery lacks its exact durable model decision")

    def _recover_issue_pair(self, action: str, summary: Mapping[str, Any], task: Task,
                            record: JobRecord, record_exists: bool = True) -> str:
        """Return dispatch, recovered, or skip for one exact GitHub/ledger pair."""
        github_state = self._issue_state(summary)
        active_legal = {
            "queued": {"queued"},
            "claimed": {"queued", "claimed"},
            "running": {"claimed", "running"},
        }
        if github_state in active_legal and record.state in active_legal[github_state]:
            return "dispatch"
        if github_state not in active_legal and not record_exists:
            # This local host never owned the historical terminal job.
            return "skip"
        final_states = _ACTION_FINAL_STATES[action]
        number = int(summary["number"])
        if github_state in final_states:
            expected_labels = {
                ACTION_LABELS[action], LABELS["CANONICAL_FORBIDDEN"],
                _LEDGER_TO_STATE_LABEL[github_state],
            }
            if github_state == "merge-ready":
                expected_labels.add(LABELS["HUMAN_MERGE_REQUIRED"])
            if _issue_labels(summary) != expected_labels:
                raise DispatchError("terminal Issue labels are not the canonical action envelope")
            if not record_exists:
                # Historical terminal objects predate this local ledger and do
                # not constitute a resumable job on this host.
                return "skip"
        if github_state == "running" and record.state in final_states:
            live = self.github.issue(number)
            self._validate_task_identity(live, parse_task(str(live.get("body", ""))), action)
            key = self._task_key(live, task, action, task.pr_head or "")
            self._verify_readonly_recovery_head(action, live, task, key)
            self._set_issue_state(number, record.state)
            return "recovered"
        if github_state in final_states and record.state == github_state:
            return "skip"
        if github_state in final_states and record.state == "running":
            # Compatibility with the earlier publication ordering: put the
            # Issue back into the one resumable envelope, then revalidate every
            # idempotent effect from its durable model decision.
            self._set_issue_state(number, "running")
            return "dispatch"
        raise DispatchError(
            "illegal GitHub/ledger recovery pair: {}/{}".format(github_state, record.state),
        )

    def run_once(self) -> int:
        with process_lock(self.config.state_dir / ("dispatcher-{}.lock".format(self.config.role))):
            return self._run_once_locked()

    def _run_once_locked(self) -> int:
        self.verify_environment()
        self._post_merge_planner_trigger()
        for label in ROLE_ACTIONS[self.config.role]:
            action = label.removeprefix("agent:")
            # Poll the action envelope itself so both sides of every state-label
            # / ledger commit boundary are visible after a cold process restart.
            issues = self.github.list_issues(self.config.github_login, (label,))
            seen: set[int] = set()
            for issue in issues:
                number = int(issue["number"])
                if number in seen:
                    continue
                seen.add(number)
                try:
                    try:
                        parsed = parse_task(str(issue.get("body", "")))
                    except TaskParseError:
                        if self._issue_state(issue) not in {"queued", "claimed", "running"}:
                            # A terminal historical object cannot be resumed
                            # without a valid task identity and is not a queue.
                            continue
                        raise
                    task_key = self._task_key(issue, parsed, action, parsed.pr_head or "")
                    record_exists = self.ledger.contains(task_key)
                    existing = self.ledger.get(task_key)
                    disposition = self._recover_issue_pair(
                        action, issue, parsed, existing, record_exists,
                    )
                    if disposition == "skip":
                        continue
                    if disposition == "recovered":
                        return 0
                    self._dispatch_one(action, issue)
                    return 0
                except (DispatchError, GitHubError, CodexError, WorktreeError, TaskParseError, StateError) as error:
                    try:
                        task = parse_task(str(issue.get("body", "")))
                        self._block(issue, task, action, str(error))
                    except TaskParseError:
                        # A malformed task cannot supply a safe idempotency key;
                        # label it without echoing attacker-controlled body text.
                        self._set_issue_state(number, "blocked")
                    return 1
        return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--once", action="store_true", help="run one bounded polling cycle")
    parser.add_argument("--probe", action="store_true", help="initialize GitHub labels and inspect local Codex capability without running a task")
    arguments = parser.parse_args(argv)
    if arguments.once == arguments.probe:
        parser.error("provide exactly one of --once or --probe")
    try:
        config = Config.from_toml(arguments.config)
        if arguments.probe:
            # Staged installation must authenticate and bootstrap all labels
            # before the profile dry runs.  This branch never polls, claims,
            # creates a task, branch, commit, PR, review, or merge.
            dispatcher = Dispatcher(config)
            dispatcher.verify_environment()
            for name in config.active_profiles():
                dispatcher.codex.validate_profile(name)
                print("profile {}: local capability accepted".format(name))
            return 0
        return Dispatcher(config).run_once()
    except (DispatchError, GitHubError, CodexError, StateError) as error:
        print("CHECKPOINT: " + redact(str(error)), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
