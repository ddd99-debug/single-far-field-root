"""Canonical label vocabulary and narrowly scoped label-set checks."""
from __future__ import annotations

from typing import Iterable

from automation.github_cli import GitHubCLI, GitHubError


# Keep every GitHub label literal in this one mapping.  Callers select from the
# named values below rather than retyping labels in bootstrap, dispatch, or the
# smoke helper.
LABELS = {
    "B_AUTHOR": "agent:B-author",
    "B_REPAIR": "agent:B-repair",
    "B_PLANNER": "agent:B-planner",
    "A_AUDIT": "agent:A-audit",
    "A_ROOT_GATE": "agent:A-root-gate",
    "A_RETHLAS": "agent:A-rethlas",
    "QUEUED": "autopilot:queued",
    "CLAIMED": "autopilot:claimed",
    "RUNNING": "autopilot:running",
    "REVIEW": "autopilot:review",
    "REPAIR": "autopilot:repair",
    "MERGE_READY": "autopilot:merge-ready",
    "BLOCKED": "autopilot:blocked",
    "COMPLETED": "autopilot:completed",
    "HUMAN_MERGE_REQUIRED": "human:merge-required",
    "CANONICAL_FORBIDDEN": "canonical:forbidden",
}

ALL_LABELS = tuple(LABELS.values())
SMOKE_ISSUE_LABELS = (
    LABELS["B_AUTHOR"],
    LABELS["QUEUED"],
    LABELS["CANONICAL_FORBIDDEN"],
)


def _required_names(labels: Iterable[str]) -> tuple[str, ...]:
    values = tuple(labels)
    if not values or len(set(values)) != len(values) or any(value not in ALL_LABELS for value in values):
        raise GitHubError("invalid required autopilot label set")
    return values


def provision_all_labels(github: GitHubCLI) -> None:
    """Create missing canonical labels, then reread and require all sixteen."""
    github.ensure_labels(ALL_LABELS)


def require_labels(github: GitHubCLI, labels: Iterable[str]) -> None:
    """Fail closed when a caller's canonical label set was not bootstrapped."""
    required = _required_names(labels)
    missing = tuple(name for name in required if name not in github.label_names())
    if missing:
        raise GitHubError("LABEL_BOOTSTRAP_INCOMPLETE: missing required labels: " + ", ".join(missing))
