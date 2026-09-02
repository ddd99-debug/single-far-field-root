#!/usr/bin/env python3
"""Create one harmless, idempotent post-merge smoke-test issue."""
from __future__ import annotations

import argparse
from pathlib import Path
import subprocess

from automation.dispatcher import (
    Config, DispatchError, ensure_canonical_issue_publication,
)
from automation.github_cli import GitHubCLI, GitHubError
from automation.labels import LABELS, SMOKE_ISSUE_LABELS, require_labels
from automation.smoke_contract import issue_body, marker, fields_with_digest
from automation.worktrees import WorktreeError, current_head, fetch_and_verify


SMOKE_TITLE = "AUTOPILOT smoke test: protected-path handoff"


def _require_canonical_smoke(issue: object, body: str) -> None:
    if not isinstance(issue, dict):
        raise DispatchError("smoke marker readback was not an Issue")
    author = issue.get("author")
    labels = {
        str(label.get("name")) for label in issue.get("labels", [])
        if isinstance(label, dict)
    }
    assignees = {
        str(user.get("login")) for user in issue.get("assignees", [])
        if isinstance(user, dict)
    }
    if (issue.get("state") != "OPEN" or issue.get("title") != SMOKE_TITLE or
            issue.get("body") != body or not isinstance(author, dict) or
            author.get("login") != "yuezidd-eng" or assignees != {"yuezidd-eng"} or
            labels != {
                LABELS["B_AUTHOR"], LABELS["QUEUED"], LABELS["CANONICAL_FORBIDDEN"],
            }):
        raise DispatchError("smoke marker object was not the complete canonical source")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        config = Config.from_toml(args.config)
        if config.role != "B" or config.github_login != "yuezidd-eng":
            raise DispatchError("smoke issue creation is permitted only on configured Device B")
        fetch_and_verify(config.clone_path, config.repository)
        base = current_head(config.clone_path, "origin/main")
        github = GitHubCLI(config.gh_binary, config.repository)
        github.verify_identity(config.github_login)
        require_labels(github, SMOKE_ISSUE_LABELS)
        contract = fields_with_digest(base)
        exact_marker = marker(base, contract["SMOKE_CONTRACT_SHA256"])
        body = issue_body(base)
        existing = [
            candidate for candidate in github.issues_with_marker(exact_marker)
            if isinstance(candidate, dict)
        ]
        had_canonical = False
        for candidate in existing:
            try:
                _require_canonical_smoke(candidate, body)
            except DispatchError:
                continue
            had_canonical = True
        ensure_canonical_issue_publication(
            github, exact_marker,
            lambda: github.create_issue(
                SMOKE_TITLE, body, "yuezidd-eng", SMOKE_ISSUE_LABELS,
            ),
            lambda found: _require_canonical_smoke(dict(found), body),
            strict_candidates=False,
        )
        print("existing smoke-test issue retained" if had_canonical else
              "queued one harmless Device B smoke-test issue")
        return 0
    except (DispatchError, GitHubError, WorktreeError, subprocess.SubprocessError, ValueError) as error:
        print("CHECKPOINT: " + str(error))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
