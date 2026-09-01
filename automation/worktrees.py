"""Constrained Git worktree lifecycle helpers."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess


class WorktreeError(RuntimeError):
    pass


def _run(repository: Path, *arguments: str, timeout: int = 120) -> str:
    try:
        result = subprocess.run(["git", "-C", str(repository), *arguments], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout, check=False)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise WorktreeError("git invocation failed") from error
    if result.returncode:
        raise WorktreeError("git failed: " + (result.stderr.strip().splitlines()[-1:] or ["unknown error"])[0][:500])
    return result.stdout.strip()


def verify_base(repository: Path, base: str) -> None:
    _run(repository, "rev-parse", "--verify", base + "^{commit}")
    try:
        _run(repository, "merge-base", "--is-ancestor", base, "origin/main")
    except WorktreeError as error:
        raise WorktreeError("declared BASE_COMMIT is not reachable from origin/main") from error


def current_head(repository: Path, ref: str = "HEAD") -> str:
    return _run(repository, "rev-parse", "--verify", ref + "^{commit}")


def changed_paths(repository: Path, base: str = "HEAD") -> list[str]:
    tracked = _run(repository, "diff", "--name-only", base).splitlines()
    untracked = _run(repository, "ls-files", "--others", "--exclude-standard").splitlines()
    return sorted({line for line in [*tracked, *untracked] if line})


def _path(root: Path, key: str) -> Path:
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()[:20]
    candidate = (root / digest).resolve()
    root_resolved = root.resolve()
    if candidate.parent != root_resolved:
        raise WorktreeError("unsafe worktree path")
    return candidate


def author_worktree(repository: Path, root: Path, key: str, branch: str, base: str) -> Path:
    """Create or reuse a task branch worktree, always from the declared base."""
    verify_base(repository, base)
    if not branch.startswith(("author/", "infra/")):
        raise WorktreeError("author worktree branch is not permitted")
    destination = _path(root, key)
    root.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        actual = _run(destination, "branch", "--show-current")
        if actual != branch:
            raise WorktreeError("existing worktree belongs to a different branch")
        return destination
    branches = _run(repository, "branch", "--format=%(refname:short)").splitlines()
    if branch in branches:
        _run(repository, "worktree", "add", str(destination), branch)
    else:
        remote = subprocess.run(["git", "-C", str(repository), "show-ref", "--verify", "--quiet", "refs/remotes/origin/" + branch], check=False)
        if remote.returncode == 0:
            _run(repository, "worktree", "add", "-b", branch, str(destination), "origin/" + branch)
        else:
            _run(repository, "worktree", "add", "-b", branch, str(destination), base)
    return destination


def audit_worktree(repository: Path, root: Path, key: str, head: str) -> Path:
    """Make a detached worktree for an audit; callers must not write to it."""
    _run(repository, "rev-parse", "--verify", head + "^{commit}")
    destination = _path(root, "audit-" + key)
    root.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        if current_head(destination) != head:
            raise WorktreeError("existing audit worktree has a stale head")
        return destination
    _run(repository, "worktree", "add", "--detach", str(destination), head)
    return destination


def commit_all(repository: Path, message: str) -> str:
    if not message or "\n" in message or len(message) > 180:
        raise WorktreeError("commit message must be one short line")
    _run(repository, "add", "--all")
    if not _run(repository, "status", "--porcelain"):
        raise WorktreeError("author task made no changes")
    _run(repository, "commit", "-m", message)
    return current_head(repository)


def push(repository: Path, branch: str) -> None:
    if branch == "main" or not branch.startswith(("author/", "infra/")):
        raise WorktreeError("refusing to push an unapproved branch")
    _run(repository, "push", "--set-upstream", "origin", branch)
