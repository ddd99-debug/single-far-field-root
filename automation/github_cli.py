"""Narrow, shell-free wrapper around an already-authenticated GitHub CLI."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
from typing import Any, Iterable


class GitHubError(RuntimeError):
    pass


def _safe_text(value: str, label: str) -> str:
    if not isinstance(value, str) or "\x00" in value or len(value) > 200_000:
        raise GitHubError("unsafe " + label)
    return value


class GitHubCLI:
    def __init__(self, binary: str, repository: str):
        self.binary = binary
        self.repository = repository
        if "/" not in repository or repository.startswith("/"):
            raise GitHubError("repository must be owner/name")

    def run(self, *arguments: str, stdin: str | None = None, timeout: int = 60) -> str:
        command = [self.binary, *arguments]
        try:
            result = subprocess.run(
                command, input=stdin, text=True, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, timeout=timeout, check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as error:
            raise GitHubError("GitHub CLI invocation failed") from error
        if result.returncode:
            # Do not include command input or any credential-bearing environment.
            message = result.stderr.strip().splitlines()[-1:] or ["unknown gh failure"]
            raise GitHubError("gh failed: " + message[0][:500])
        return result.stdout

    def json(self, *arguments: str, **kwargs: Any) -> Any:
        output = self.run(*arguments, **kwargs)
        try:
            return json.loads(output)
        except json.JSONDecodeError as error:
            raise GitHubError("gh returned malformed JSON") from error

    def verify_identity(self, expected_login: str) -> None:
        login = self.run("api", "user", "--jq", ".login").strip()
        if login != expected_login:
            raise GitHubError("authenticated GitHub login does not match configured role")
        name = self.run("api", "repos/{}".format(self.repository), "--jq", ".full_name").strip()
        if name != self.repository:
            raise GitHubError("configured repository identity did not match GitHub")

    def ensure_label(self, name: str, color: str = "1d76db") -> None:
        _safe_text(name, "label")
        # Label creation is idempotent; an existing label makes gh return a
        # nonzero status, so first inspect the server state.
        labels = self.json("label", "list", "--repo", self.repository, "--limit", "200", "--json", "name")
        if any(item.get("name") == name for item in labels):
            return
        self.run("label", "create", name, "--repo", self.repository, "--color", color, "--description", "sff autopilot state")

    def list_issues(self, assignee: str, labels: Iterable[str]) -> list[dict[str, Any]]:
        arguments = ["issue", "list", "--repo", self.repository, "--state", "open", "--assignee", assignee]
        for label in labels:
            arguments.extend(("--label", label))
        arguments.extend(("--limit", "100", "--json", "number,title,body,labels,assignees,url"))
        value = self.json(*arguments)
        if not isinstance(value, list):
            raise GitHubError("issue list was not an array")
        return value

    def issue(self, number: int) -> dict[str, Any]:
        value = self.json("issue", "view", str(number), "--repo", self.repository, "--json", "number,title,body,labels,assignees,state,url")
        if not isinstance(value, dict):
            raise GitHubError("issue response was not an object")
        return value

    def edit_issue_labels(self, number: int, add: Iterable[str] = (), remove: Iterable[str] = ()) -> None:
        arguments = ["issue", "edit", str(number), "--repo", self.repository]
        for label in add:
            arguments.extend(("--add-label", label))
        for label in remove:
            arguments.extend(("--remove-label", label))
        self.run(*arguments)

    def comment_issue(self, number: int, body: str) -> None:
        self.run("issue", "comment", str(number), "--repo", self.repository, "--body", _safe_text(body, "comment"))

    def create_issue(self, title: str, body: str, assignee: str, labels: Iterable[str]) -> dict[str, Any]:
        arguments = ["issue", "create", "--repo", self.repository, "--title", _safe_text(title, "issue title"), "--body", _safe_text(body, "issue body"), "--assignee", assignee]
        for label in labels:
            arguments.extend(("--label", label))
        url = self.run(*arguments).strip()
        if not url.startswith("https://"):
            raise GitHubError("gh did not return a GitHub issue URL")
        return {"url": url}

    def pull_by_branch(self, branch: str) -> dict[str, Any] | None:
        value = self.json("pr", "list", "--repo", self.repository, "--head", branch, "--state", "open", "--limit", "10", "--json", "number,url,isDraft,headRefOid,headRefName,baseRefName,author")
        if not value:
            return None
        if len(value) != 1:
            raise GitHubError("branch has more than one open pull request")
        return value[0]

    def pull(self, number: int) -> dict[str, Any]:
        value = self.json("pr", "view", str(number), "--repo", self.repository, "--json", "number,url,isDraft,headRefOid,headRefName,baseRefName,author,mergeStateStatus,state")
        if not isinstance(value, dict):
            raise GitHubError("pull request response was not an object")
        return value

    def create_pull(self, title: str, body: str, branch: str, draft: bool = True) -> dict[str, Any]:
        arguments = ["pr", "create", "--repo", self.repository, "--base", "main", "--head", branch, "--title", _safe_text(title, "PR title"), "--body", _safe_text(body, "PR body")]
        if draft:
            arguments.append("--draft")
        url = self.run(*arguments).strip()
        if not url.startswith("https://"):
            raise GitHubError("gh did not return a PR URL")
        found = self.pull_by_branch(branch)
        if found is None:
            raise GitHubError("created PR could not be read back")
        return found

    def ready_pull(self, number: int) -> None:
        self.run("pr", "ready", str(number), "--repo", self.repository)

    def request_review(self, number: int, reviewer: str) -> None:
        self.run("pr", "edit", str(number), "--repo", self.repository, "--add-reviewer", reviewer)

    def label_pull(self, number: int, labels: Iterable[str]) -> None:
        arguments = ["pr", "edit", str(number), "--repo", self.repository]
        for label in labels:
            arguments.extend(("--add-label", label))
        self.run(*arguments)

    def checks_pass(self, number: int) -> bool:
        try:
            self.run("pr", "checks", str(number), "--repo", self.repository, "--required", "--watch", "--interval", "10", timeout=900)
        except GitHubError:
            return False
        return True

    def review_pull(self, number: int, event: str, body: str) -> None:
        if event not in {"APPROVE", "REQUEST_CHANGES", "COMMENT"}:
            raise GitHubError("unsupported review event")
        flag = {"APPROVE": "--approve", "REQUEST_CHANGES": "--request-changes", "COMMENT": "--comment"}[event]
        self.run("pr", "review", str(number), "--repo", self.repository, flag, "--body", _safe_text(body, "review body"))

    def pull_review_with_marker(self, number: int, marker: str) -> bool:
        _safe_text(marker, "marker")
        value = self.json("pr", "view", str(number), "--repo", self.repository, "--json", "reviews")
        return any(marker in str(review.get("body", "")) for review in value.get("reviews", []) if isinstance(review, dict))

    def issue_with_marker(self, marker: str) -> bool:
        """Search open/closed issues for an idempotency marker without shell text."""
        _safe_text(marker, "marker")
        value = self.json("search", "issues", marker, "--repo", self.repository, "--limit", "10", "--json", "body")
        return any(marker in str(item.get("body", "")) for item in value)

    def issue_comment_with_marker(self, number: int, marker: str) -> bool:
        """Read issue comments through gh so comment posting survives a crash."""
        _safe_text(marker, "marker")
        value = self.json("api", "--paginate", "--slurp", "repos/{}/issues/{}/comments?per_page=100".format(self.repository, number))
        pages = value if isinstance(value, list) else []
        return any(marker in str(comment.get("body", "")) for page in pages if isinstance(page, list) for comment in page if isinstance(comment, dict))
