"""Strict, data-only parsing for GitHub task issues.

Issue bodies are untrusted input.  This module deliberately recognizes only a
small ``KEY = VALUE`` grammar and never turns task text into shell syntax.
"""
from __future__ import annotations

from dataclasses import dataclass
from fnmatch import fnmatchcase
import re
from typing import Iterable, Mapping


class TaskParseError(ValueError):
    """The issue is not an executable autopilot task."""


_LINE = re.compile(r"^([A-Z][A-Z0-9_]*)\s*=\s*([^\r\n]+?)\s*$")
_TASK_ID = re.compile(r"^[A-Z][A-Z0-9-]{2,80}$")
_SHA = re.compile(r"^[0-9a-f]{40}$")
_BRANCH = re.compile(r"^(author|infra|audit|blind|rethlas|root)/[A-Za-z0-9][A-Za-z0-9._/-]{0,120}$")
_LOGIN = re.compile(r"^[A-Za-z0-9-]{1,39}$")
_PATH_PART = re.compile(r"^[A-Za-z0-9._*?/-]+$")
_PROTECTED = ("control/", "rounds/", "evidence/", "inbox/")


def _scalar(value: str, name: str) -> str:
    value = value.strip()
    if not value or any(ord(character) < 32 for character in value):
        raise TaskParseError("{} must be a non-empty single-line scalar".format(name))
    maximum = 200_000 if name in {"AUTHOR_CONTRACT_B64", "ROOT_AUTHOR_CONTRACT_B64"} else 500
    if len(value) > maximum:
        raise TaskParseError("{} is too long".format(name))
    return value


def metadata_from_body(body: str) -> dict[str, str]:
    """Return every metadata-looking line, rejecting duplicate values.

    The grammar works inside fenced blocks as well as plain text, so callers
    do not need to interpret Markdown.  A value is data, never a command.
    """
    if not isinstance(body, str) or len(body) > 200_000:
        raise TaskParseError("issue body is missing or too large")
    result: dict[str, str] = {}
    for line in body.splitlines():
        match = _LINE.fullmatch(line)
        if not match:
            continue
        key, value = match.groups()
        if key in result:
            raise TaskParseError("duplicate metadata field: " + key)
        result[key] = _scalar(value, key)
    return result


def _patterns(raw: str, field: str) -> tuple[str, ...]:
    patterns = tuple(part.strip() for part in raw.split(",") if part.strip())
    if not patterns:
        raise TaskParseError(field + " must contain at least one path pattern")
    for pattern in patterns:
        if pattern.startswith("/") or "\\" in pattern or ".." in pattern.split("/"):
            raise TaskParseError(field + " contains an unsafe path pattern")
        if not _PATH_PART.fullmatch(pattern):
            raise TaskParseError(field + " contains unsupported pattern syntax")
    return patterns


def _optional_int(data: Mapping[str, str], field: str) -> int | None:
    raw = data.get(field)
    if raw is None:
        return None
    if not raw.isdigit():
        raise TaskParseError(field + " must be a non-negative decimal integer")
    return int(raw)


@dataclass(frozen=True)
class Task:
    task_id: str
    device: str
    account: str
    base_branch: str
    base_commit: str
    target_branch: str
    canonical_control_write: str
    rethlas_required: str
    allowed_paths: tuple[str, ...]
    forbidden_paths: tuple[str, ...]
    validation_names: tuple[str, ...]
    pr_number: int | None
    pr_head: str | None
    task_kind: str
    research_root: str | None
    root_gate_issue: int | None
    root_gate_marker: str | None
    expected_pr_author: str
    raw: Mapping[str, str]

    @property
    def branch_class(self) -> str:
        return self.target_branch.split("/", 1)[0]

    def permits(self, path: str, action: str = "B-author") -> bool:
        """Whether a repository-relative changed path is within this task."""
        if path.startswith(_PROTECTED):
            return False
        if path.startswith("research/"):
            if self.task_kind != "MATHEMATICAL" or not self.research_root:
                return False
            if action not in {"B-author", "B-repair"}:
                return False
            if not (path == self.research_root or path.startswith(self.research_root + "/")):
                return False
        if any(fnmatchcase(path, pattern) for pattern in self.forbidden_paths):
            return False
        return any(fnmatchcase(path, pattern) for pattern in self.allowed_paths)


_REQUIRED = (
    "TASK_ID", "DEVICE", "ACCOUNT", "BASE_BRANCH", "BASE_COMMIT",
    "TARGET_BRANCH", "CANONICAL_CONTROL_WRITE", "RETHLAS_REQUIRED",
    "ALLOWED_PATHS",
)


def parse_task(body: str) -> Task:
    data = metadata_from_body(body)
    missing = [key for key in _REQUIRED if key not in data]
    if missing:
        raise TaskParseError("missing required metadata: " + ", ".join(missing))
    if not _TASK_ID.fullmatch(data["TASK_ID"]):
        raise TaskParseError("TASK_ID has an invalid format")
    if data["DEVICE"] not in {"A", "B"}:
        raise TaskParseError("DEVICE must be A or B")
    if not _LOGIN.fullmatch(data["ACCOUNT"]):
        raise TaskParseError("ACCOUNT has an invalid format")
    if data["BASE_BRANCH"] != "main":
        raise TaskParseError("BASE_BRANCH must be main")
    if not _SHA.fullmatch(data["BASE_COMMIT"]):
        raise TaskParseError("BASE_COMMIT must be a full lowercase SHA-1")
    if not _BRANCH.fullmatch(data["TARGET_BRANCH"]):
        raise TaskParseError("TARGET_BRANCH has an invalid or unapproved prefix")
    if data["TARGET_BRANCH"] == "main" or data["TARGET_BRANCH"].startswith("main/"):
        raise TaskParseError("direct main work is forbidden")
    if data["CANONICAL_CONTROL_WRITE"] not in {"ALLOWED", "FORBIDDEN"}:
        raise TaskParseError("CANONICAL_CONTROL_WRITE must be ALLOWED or FORBIDDEN")
    if data["RETHLAS_REQUIRED"] not in {"TRUE", "FALSE"}:
        raise TaskParseError("RETHLAS_REQUIRED must be TRUE or FALSE")
    allowed = _patterns(data["ALLOWED_PATHS"], "ALLOWED_PATHS")
    forbidden = _patterns(data.get("FORBIDDEN_PATHS", ""), "FORBIDDEN_PATHS") if data.get("FORBIDDEN_PATHS") else ()
    validation_names = tuple(part.strip() for part in data.get("VALIDATIONS", "").split(",") if part.strip())
    if any(not re.fullmatch(r"[a-z][a-z0-9_-]{0,63}", name) for name in validation_names):
        raise TaskParseError("VALIDATIONS must name configured validation profiles")
    pr_number = _optional_int(data, "PR_NUMBER")
    pr_head = data.get("PR_HEAD")
    if pr_head is not None and not _SHA.fullmatch(pr_head):
        raise TaskParseError("PR_HEAD must be a full lowercase SHA-1")
    if (pr_number is None) != (pr_head is None):
        raise TaskParseError("PR_NUMBER and PR_HEAD must be supplied together")
    task_kind = data.get("TASK_KIND", "INFRASTRUCTURE")
    if task_kind not in {"MATHEMATICAL", "INFRASTRUCTURE"}:
        raise TaskParseError("TASK_KIND must be MATHEMATICAL or INFRASTRUCTURE")
    research_root = data.get("RESEARCH_ROOT")
    if research_root is not None:
        if not re.fullmatch(r"research/[A-Za-z0-9][A-Za-z0-9._-]{0,120}", research_root):
            raise TaskParseError("RESEARCH_ROOT must name one exact research/<task> directory")
    if task_kind == "MATHEMATICAL":
        if research_root is None:
            raise TaskParseError("MATHEMATICAL tasks require an exact RESEARCH_ROOT")
        if allowed != (research_root + "/**",):
            raise TaskParseError("MATHEMATICAL ALLOWED_PATHS must be exactly RESEARCH_ROOT/**")
        if not data["TARGET_BRANCH"].startswith("author/"):
            raise TaskParseError("MATHEMATICAL tasks require an author/* target branch")
    elif research_root is not None:
        raise TaskParseError("INFRASTRUCTURE tasks may not declare RESEARCH_ROOT")
    root_gate_issue = _optional_int(data, "ROOT_GATE_ISSUE")
    root_gate_marker = data.get("ROOT_GATE_MARKER")
    if task_kind == "MATHEMATICAL" and (root_gate_issue is None or root_gate_marker is None) and data.get("PROPOSAL") != "TRUE":
        raise TaskParseError("MATHEMATICAL tasks require root-gate provenance")
    if root_gate_marker is not None and (len(root_gate_marker) > 240 or "<!-- sff-autopilot:root-authorize:" not in root_gate_marker):
        raise TaskParseError("ROOT_GATE_MARKER is not an autopilot authorization marker")
    expected_pr_author = data.get("EXPECTED_PR_AUTHOR", "yuezidd-eng")
    if not _LOGIN.fullmatch(expected_pr_author):
        raise TaskParseError("EXPECTED_PR_AUTHOR has an invalid format")
    return Task(
        task_id=data["TASK_ID"], device=data["DEVICE"], account=data["ACCOUNT"],
        base_branch=data["BASE_BRANCH"], base_commit=data["BASE_COMMIT"],
        target_branch=data["TARGET_BRANCH"],
        canonical_control_write=data["CANONICAL_CONTROL_WRITE"],
        rethlas_required=data["RETHLAS_REQUIRED"], allowed_paths=allowed,
        forbidden_paths=forbidden, validation_names=validation_names,
        pr_number=pr_number, pr_head=pr_head, raw=data,
        task_kind=task_kind, research_root=research_root,
        root_gate_issue=root_gate_issue, root_gate_marker=root_gate_marker,
        expected_pr_author=expected_pr_author,
    )


def ensure_changed_paths(paths: Iterable[str], task: Task, action: str = "B-author") -> None:
    rejected = [path for path in paths if not task.permits(path, action)]
    if rejected:
        raise TaskParseError("task path allowlist rejected: " + ", ".join(sorted(rejected)))
