"""Narrow, shell-free wrapper around an already-authenticated GitHub CLI."""
from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import time
from typing import Any, Iterable


class GitHubError(RuntimeError):
    pass


MAX_PAGINATED_JSON_BYTES = 5_000_000
_REPOSITORY_COMPONENT = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9_.-]{0,99})\Z")
_LOGIN = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})\Z")
_LABEL = re.compile(r"[^\x00\r\n]{1,50}\Z")


def _safe_text(value: str, label: str) -> str:
    if not isinstance(value, str) or "\x00" in value or len(value) > 200_000:
        raise GitHubError("unsafe " + label)
    return value


def _positive_number(value: int, label: str) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise GitHubError(label + " must be a positive integer")
    return value


def _reviewer_login(value: str) -> str:
    if not isinstance(value, str) or not _LOGIN.fullmatch(value):
        raise GitHubError("unsafe reviewer login")
    return value


def _label_name(value: str) -> str:
    if (not isinstance(value, str) or not _LABEL.fullmatch(value) or
            value != value.strip()):
        raise GitHubError("unsafe label")
    return value


class GitHubCLI:
    def __init__(self, binary: str, repository: str):
        self.binary = binary
        self.repository = repository
        parts = repository.split("/") if isinstance(repository, str) else []
        if len(parts) != 2 or not all(_REPOSITORY_COMPONENT.fullmatch(part) for part in parts):
            raise GitHubError("repository must be owner/name")

    def _endpoint(self, suffix: str) -> str:
        """Build an API path only below this configured repository."""
        if not isinstance(suffix, str) or not suffix.startswith("/") or "\x00" in suffix:
            raise GitHubError("unsafe GitHub API endpoint")
        return "repos/{}{}".format(self.repository, suffix)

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

    def _post_json(self, endpoint: str, payload: dict[str, Any]) -> Any:
        """POST one bounded, local JSON payload through gh stdin without a shell."""
        if not endpoint.startswith("repos/{}/".format(self.repository)):
            raise GitHubError("GitHub API endpoint escaped configured repository")
        try:
            encoded = json.dumps(payload, separators=(",", ":"), ensure_ascii=True)
        except (TypeError, ValueError) as error:
            raise GitHubError("GitHub API payload could not be serialized") from error
        if "\x00" in encoded or len(encoded.encode("utf-8")) > 20_000:
            raise GitHubError("unsafe GitHub API payload")
        return self.json("api", endpoint, "--method", "POST", "--input", "-", stdin=encoded)

    @staticmethod
    def _logins(value: Any, key: str, context: str) -> set[str]:
        if not isinstance(value, dict) or not isinstance(value.get(key), list):
            raise GitHubError(context + " was malformed")
        logins: set[str] = set()
        for user in value[key]:
            if not isinstance(user, dict) or not isinstance(user.get("login"), str):
                raise GitHubError(context + " contained a malformed user")
            logins.add(user["login"])
        return logins

    @staticmethod
    def _label_set(value: Any, context: str) -> set[str]:
        if not isinstance(value, list):
            raise GitHubError(context + " was not an array")
        names: set[str] = set()
        for label in value:
            if not isinstance(label, dict) or not isinstance(label.get("name"), str):
                raise GitHubError(context + " contained a malformed label")
            names.add(_label_name(label["name"]))
        return names

    def _requested_reviewers(self, number: int) -> set[str]:
        endpoint = self._endpoint("/pulls/{}/requested_reviewers".format(number))
        return self._logins(self.json("api", endpoint), "users", "requested reviewer readback")

    def _pull_labels(self, number: int) -> set[str]:
        endpoint = self._endpoint("/issues/{}/labels?per_page=100".format(number))
        return self._label_set(self.json("api", endpoint), "pull-request label readback")

    def paginated_api_arrays(self, endpoint: str) -> list[Any]:
        """Read concatenated array pages emitted by ``gh api --paginate``.

        GitHub CLI 2.45 writes one JSON document per REST page but does not
        support ``--slurp``.  JSON documents need not be line-delimited (a
        page may be pretty-printed), so decode them from one bounded stream.
        """
        _safe_text(endpoint, "GitHub API endpoint")
        output = self.run("api", endpoint, "--paginate")
        if len(output.encode("utf-8")) > MAX_PAGINATED_JSON_BYTES:
            raise GitHubError("paginated GitHub API output exceeded the safe limit")
        decoder = json.JSONDecoder()
        pages: list[Any] = []
        position = 0
        while position < len(output):
            while position < len(output) and output[position].isspace():
                position += 1
            if position == len(output):
                break
            try:
                page, position = decoder.raw_decode(output, position)
            except json.JSONDecodeError as error:
                raise GitHubError("gh returned malformed paginated JSON") from error
            if not isinstance(page, list):
                raise GitHubError("gh paginated API page was not an array")
            pages.extend(page)
        return pages

    def verify_identity(self, expected_login: str) -> None:
        login = self.run("api", "user", "--jq", ".login").strip()
        if login != expected_login:
            raise GitHubError("authenticated GitHub login does not match configured role")
        name = self.run("api", "repos/{}".format(self.repository), "--jq", ".full_name").strip()
        if name != self.repository:
            raise GitHubError("configured repository identity did not match GitHub")

    def label_names(self) -> set[str]:
        """Return the current server label names without trusting malformed rows."""
        labels = self.json("label", "list", "--repo", self.repository, "--limit", "200", "--json", "name")
        if not isinstance(labels, list):
            raise GitHubError("label list was not an array")
        names: set[str] = set()
        for label in labels:
            if not isinstance(label, dict) or not isinstance(label.get("name"), str):
                raise GitHubError("label list contained malformed data")
            names.add(label["name"])
        return names

    def ensure_labels(self, names: Iterable[str], color: str = "1d76db") -> None:
        """Idempotently create a complete named set and reread it exactly once."""
        required = tuple(names)
        if not required or len(set(required)) != len(required):
            raise GitHubError("required labels must be a non-empty unique set")
        for name in required:
            _safe_text(name, "label")
        existing = self.label_names()
        for name in required:
            if name not in existing:
                self.run("label", "create", name, "--repo", self.repository, "--color", color, "--description", "sff autopilot state")
        missing = tuple(name for name in required if name not in self.label_names())
        if missing:
            raise GitHubError("LABEL_BOOTSTRAP_INCOMPLETE: required labels absent after initialization: " + ", ".join(missing))

    def ensure_label(self, name: str, color: str = "1d76db") -> None:
        """Compatibility wrapper for callers that provision one label."""
        self.ensure_labels((name,), color)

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
        value = self.json("issue", "view", str(number), "--repo", self.repository, "--json", "number,title,body,labels,assignees,state,url,author")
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
        """Create as the authenticated ``gh`` actor and assign independently.

        GitHub derives the immutable Issue author from the current CLI session;
        the ``assignee`` flag names only the recipient and is never author
        provenance.
        """
        arguments = ["issue", "create", "--repo", self.repository, "--title", _safe_text(title, "issue title"), "--body", _safe_text(body, "issue body"), "--assignee", assignee]
        for label in labels:
            arguments.extend(("--label", label))
        url = self.run(*arguments).strip()
        if not url.startswith("https://"):
            raise GitHubError("gh did not return a GitHub issue URL")
        match = re.search(r"/issues/([1-9][0-9]*)/?\Z", url)
        if match is None:
            raise GitHubError("gh returned an Issue URL without a positive number")
        return {"url": url, "number": int(match.group(1))}

    def pull_by_branch(self, branch: str) -> dict[str, Any] | None:
        value = self.json("pr", "list", "--repo", self.repository, "--head", branch, "--state", "open", "--limit", "10", "--json", "number,url,isDraft,headRefOid,headRefName,baseRefName,author,headRepository,headRepositoryOwner")
        if not value:
            return None
        if len(value) != 1:
            raise GitHubError("branch has more than one open pull request")
        return value[0]

    def pull(self, number: int) -> dict[str, Any]:
        value = self.json("pr", "view", str(number), "--repo", self.repository, "--json", "number,url,isDraft,headRefOid,headRefName,baseRefName,author,headRepository,headRepositoryOwner,mergeStateStatus,state,body,labels,mergedAt,mergeCommit")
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
        number = _positive_number(number, "pull request number")
        reviewer = _reviewer_login(reviewer)
        if reviewer in self._requested_reviewers(number):
            return
        endpoint = self._endpoint("/pulls/{}/requested_reviewers".format(number))
        response = self._post_json(endpoint, {"reviewers": [reviewer]})
        if reviewer not in self._logins(response, "requested_reviewers", "requested reviewer response"):
            raise GitHubError("requested reviewer was absent from mutation response")
        if reviewer not in self._requested_reviewers(number):
            raise GitHubError("requested reviewer was absent from REST readback")

    def label_pull(self, number: int, labels: Iterable[str]) -> None:
        number = _positive_number(number, "pull request number")
        requested = tuple(_label_name(label) for label in labels)
        if not requested or len(set(requested)) != len(requested):
            raise GitHubError("pull-request labels must be a non-empty unique sequence")
        existing = self._pull_labels(number)
        if set(requested).issubset(existing):
            return
        desired = tuple(sorted(existing | set(requested)))
        endpoint = self._endpoint("/issues/{}/labels".format(number))
        returned = self._label_set(
            self._post_json(endpoint, {"labels": list(desired)}),
            "pull-request label mutation response",
        )
        if not set(desired).issubset(returned):
            raise GitHubError("pull-request labels were absent from mutation response")
        readback = self._pull_labels(number)
        if not set(desired).issubset(readback):
            raise GitHubError("pull-request labels were absent from REST readback")

    def named_checks(self, head: str) -> dict[str, dict[str, Any]]:
        value = self.json("api", "repos/{}/commits/{}/check-runs?per_page=100".format(self.repository, head))
        checks = value.get("check_runs", []) if isinstance(value, dict) else []
        return {str(check.get("name")): check for check in checks if isinstance(check, dict) and check.get("name")}

    def require_named_checks(self, head: str, required: Iterable[str], wait_seconds: int = 900) -> None:
        if not isinstance(head, str) or len(head) != 40 or any(character not in "0123456789abcdef" for character in head):
            raise GitHubError("named checks require a full exact commit head")
        names = tuple(required)
        if not names:
            raise GitHubError("no named GitHub checks are configured")
        deadline = time.monotonic() + wait_seconds
        while True:
            checks = self.named_checks(head)
            missing = [name for name in names if name not in checks]
            pending = [name for name in names if name in checks and checks[name].get("status") != "completed"]
            failed = [name for name in names if name in checks and checks[name].get("status") == "completed" and checks[name].get("conclusion") != "success"]
            if failed:
                raise GitHubError("named GitHub checks failed at exact head: " + ", ".join(failed))
            if not missing and not pending:
                return
            if time.monotonic() >= deadline:
                raise GitHubError("named GitHub checks are missing or pending at exact head: " + ", ".join(missing + pending))
            time.sleep(10)

    def review_pull(self, number: int, event: str, body: str, commit_id: str) -> None:
        """Submit a formal review bound to one exact immutable PR head."""
        number = _positive_number(number, "pull request number")
        if event not in {"APPROVE", "REQUEST_CHANGES", "COMMENT"}:
            raise GitHubError("unsupported review event")
        if not isinstance(commit_id, str) or len(commit_id) != 40 or any(character not in "0123456789abcdef" for character in commit_id):
            raise GitHubError("review requires a full exact commit head")
        endpoint = self._endpoint("/pulls/{}/reviews".format(number))
        response = self._post_json(endpoint, {
            "body": _safe_text(body, "review body"), "event": event, "commit_id": commit_id,
        })
        expected_state = {
            "APPROVE": "APPROVED", "REQUEST_CHANGES": "CHANGES_REQUESTED", "COMMENT": "COMMENTED",
        }[event]
        if not isinstance(response, dict) or response.get("commit_id") != commit_id or response.get("state") != expected_state:
            raise GitHubError("formal review response was not bound to the exact requested head")

    def pull_review_with_marker(self, number: int, marker: str) -> bool:
        _safe_text(marker, "marker")
        value = self.json("pr", "view", str(number), "--repo", self.repository, "--json", "reviews")
        return any(marker in str(review.get("body", "")) for review in value.get("reviews", []) if isinstance(review, dict))

    def merged_pull_requests(self, limit: int = 100) -> list[dict[str, Any]]:
        value = self.json("pr", "list", "--repo", self.repository, "--state", "merged", "--limit", str(limit), "--json", "number,mergedAt,mergeCommit,headRefOid,headRefName,baseRefName,author,headRepository,headRepositoryOwner,labels,body")
        if not isinstance(value, list):
            raise GitHubError("merged pull request listing was not an array")
        return value

    def pull_reviews(self, number: int) -> list[dict[str, Any]]:
        """Return immutable review event data, including its exact commit."""
        rows = self.paginated_api_arrays("repos/{}/pulls/{}/reviews?per_page=100".format(self.repository, number))
        if any(not isinstance(review, dict) for review in rows):
            raise GitHubError("pull review page contained malformed data")
        return rows

    def issue_with_marker(self, marker: str) -> bool:
        """Search open/closed issues for an idempotency marker without shell text."""
        return bool(self.issues_with_marker(marker))

    def issues_with_marker(self, marker: str) -> list[dict[str, Any]]:
        """Return every Issue containing an exact marker, then refresh each one.

        This deliberately uses the repository Issues REST collection instead
        of search indexing.  Publication recovery must observe a just-created
        Issue after an ambiguous client failure and must detect duplicates,
        including closed or malformed marker-bearing objects.
        """
        _safe_text(marker, "marker")
        rows = self.paginated_api_arrays(
            "repos/{}/issues?state=all&per_page=100".format(self.repository),
        )
        numbers: list[int] = []
        for item in rows:
            if not isinstance(item, dict):
                raise GitHubError("repository Issue page contained malformed data")
            # The REST Issues collection also contains pull requests.
            if "pull_request" in item or marker not in str(item.get("body", "")):
                continue
            number = _positive_number(item.get("number"), "marker-bearing Issue number")
            if number in numbers:
                raise GitHubError("marker-bearing Issue listing contained a duplicate number")
            numbers.append(number)
        return [self.issue(number) for number in numbers]

    def issue_comment_with_marker(self, number: int, marker: str) -> bool:
        """Read issue comments through gh so comment posting survives a crash."""
        _safe_text(marker, "marker")
        return any(marker in str(comment.get("body", "")) for comment in self.issue_comments(number))

    def issue_comments(self, number: int) -> list[dict[str, Any]]:
        """Return issue-comment bodies with immutable author metadata."""
        rows = self.paginated_api_arrays("repos/{}/issues/{}/comments?per_page=100".format(self.repository, number))
        if any(not isinstance(comment, dict) for comment in rows):
            raise GitHubError("issue comment page contained malformed data")
        return rows
