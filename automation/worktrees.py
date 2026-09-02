"""Constrained Git worktree lifecycle helpers."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import re
import subprocess
from typing import Callable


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


def fetch_and_verify(repository: Path, remote_repository: str) -> None:
    """Refresh origin before every Git decision and bind it to the repository."""
    actual = _run(repository, "remote", "get-url", "origin")
    accepted = {
        "https://github.com/{}.git".format(remote_repository),
        "git@github.com:{}.git".format(remote_repository),
    }
    if actual not in accepted:
        raise WorktreeError("origin URL does not bind to the configured GitHub repository")
    _run(repository, "fetch", "--prune", "origin")


def verify_remote_branch(repository: Path, branch: str, expected_head: str) -> None:
    """Bind a just-pushed author branch to the fetched remote ref."""
    if not re.fullmatch(r"(?:author|infra)/[A-Za-z0-9][A-Za-z0-9._/-]{0,120}", branch):
        raise WorktreeError("remote branch is not an approved author branch")
    if not re.fullmatch(r"[0-9a-f]{40}", expected_head):
        raise WorktreeError("expected remote head is invalid")
    if current_head(repository, "origin/" + branch) != expected_head:
        raise WorktreeError("fetched remote branch did not match the expected author head")


def current_head(repository: Path, ref: str = "HEAD") -> str:
    return _run(repository, "rev-parse", "--verify", ref + "^{commit}")


def changed_paths(repository: Path, base: str = "HEAD") -> list[str]:
    tracked = _run(repository, "diff", "--name-only", base).splitlines()
    untracked = _run(repository, "ls-files", "--others", "--exclude-standard").splitlines()
    return sorted({line for line in [*tracked, *untracked] if line})


def changed_between(repository: Path, start: str, end: str) -> list[str]:
    text = _run(repository, "diff", "--name-only", "--no-renames", "{}...{}".format(start, end))
    return [line for line in text.splitlines() if line]


def ensure_fresh_research_root(repository: Path, base: str, research_root: str) -> None:
    exists = subprocess.run(["git", "-C", str(repository), "cat-file", "-e", "{}:{}".format(base, research_root)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    if exists.returncode == 0:
        raise WorktreeError("mathematical task research root already exists at declared base")


_CREDENTIAL = re.compile(r"(?i)(api[_-]?key|token|password|authorization|bearer)\s*([=:])\s*\S+|\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{16,})\b")


def _unsafe_modes(repository: Path, start: str, end: str, cached: bool = False) -> list[str]:
    command = ["diff", "--raw", "--no-renames"]
    if cached:
        command.append("--cached")
    else:
        command.append("{}...{}".format(start, end))
    output = _run(repository, *command)
    rejected: list[str] = []
    for line in output.splitlines():
        header, _, path = line.partition("\t")
        fields = header.split()
        if len(fields) >= 2 and (fields[0][1:] in {"120000", "160000"} or fields[1] in {"120000", "160000"}):
            rejected.append(path or header)
    return rejected


def _content(repository: Path, ref: str, path: str) -> bytes | None:
    spec = ":" + path if ref == ":" else "{}:{}".format(ref, path)
    result = subprocess.run(["git", "-C", str(repository), "show", spec], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=False)
    return result.stdout if result.returncode == 0 else None


def ensure_safe_delta(repository: Path, start: str, end: str, permits: Callable[[str], bool]) -> list[str]:
    try:
        _run(repository, "merge-base", "--is-ancestor", start, end)
    except WorktreeError as error:
        raise WorktreeError("task head is not descended from its exact authorized start") from error
    paths = changed_between(repository, start, end)
    rejected = [path for path in paths if not permits(path)]
    if rejected:
        raise WorktreeError("complete commit/PR delta escaped task allowlist: " + ", ".join(sorted(rejected)))
    modes = _unsafe_modes(repository, start, end)
    if modes:
        raise WorktreeError("symlinks and gitlinks are forbidden in task delta: " + ", ".join(modes))
    for path in paths:
        content = _content(repository, end, path)
        if content is not None and _CREDENTIAL.search(content.decode("utf-8", "replace")):
            raise WorktreeError("credential-like content is forbidden in task delta: " + path)
    return paths


def stage_and_validate(repository: Path, permits: Callable[[str], bool]) -> list[str]:
    _run(repository, "add", "--all")
    paths = [line for line in _run(repository, "diff", "--cached", "--name-only").splitlines() if line]
    if not paths:
        raise WorktreeError("author task made no changes")
    rejected = [path for path in paths if not permits(path)]
    if rejected:
        raise WorktreeError("staged paths escaped task allowlist: " + ", ".join(sorted(rejected)))
    modes = _unsafe_modes(repository, "", "", cached=True)
    if modes:
        raise WorktreeError("symlinks and gitlinks are forbidden in staged changes: " + ", ".join(modes))
    for path in paths:
        content = _content(repository, ":", path)
        if content is not None and _CREDENTIAL.search(content.decode("utf-8", "replace")):
            raise WorktreeError("credential-like content is forbidden in staged file: " + path)
    return paths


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
    lines = _run(repository, "worktree", "list", "--porcelain").splitlines()
    existing_path: Path | None = None
    current_path: Path | None = None
    for line in [*lines, ""]:
        if line.startswith("worktree "):
            current_path = Path(line.split(" ", 1)[1])
        elif line == "":
            current_path = None
        elif line == "branch refs/heads/" + branch and current_path is not None:
            existing_path = current_path
            break
    if existing_path is not None:
        if not existing_path.exists() or current_head(existing_path) is None:
            raise WorktreeError("registered author worktree is unavailable")
        return existing_path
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
        _make_read_only(destination)
        return destination
    _run(repository, "worktree", "add", "--detach", str(destination), head)
    _make_read_only(destination)
    return destination


def _make_read_only(directory: Path) -> None:
    """Best-effort filesystem guard in addition to the read-only profile contract."""
    try:
        for path in sorted(directory.rglob("*"), key=lambda item: len(item.parts), reverse=True):
            if path.is_symlink():
                continue
            os.chmod(path, 0o555 if path.is_dir() else 0o444)
        os.chmod(directory, 0o555)
    except OSError as error:
        raise WorktreeError("could not make detached audit worktree read-only") from error


def commit_all(repository: Path, message: str) -> str:
    if not message or "\n" in message or len(message) > 180:
        raise WorktreeError("commit message must be one short line")
    _run(repository, "commit", "-m", message)
    return current_head(repository)


def push(repository: Path, branch: str) -> None:
    if branch == "main" or not branch.startswith(("author/", "infra/")):
        raise WorktreeError("refusing to push an unapproved branch")
    _run(repository, "push", "--set-upstream", "origin", branch)
