#!/usr/bin/env python3
"""Create one harmless, idempotent post-merge smoke-test issue."""
from __future__ import annotations

import argparse
from pathlib import Path
import subprocess

from automation.dispatcher import Config, DispatchError
from automation.github_cli import GitHubCLI, GitHubError
from automation.labels import SMOKE_ISSUE_LABELS, require_labels
from automation.smoke_contract import issue_body, marker, fields_with_digest
from automation.worktrees import WorktreeError, current_head, fetch_and_verify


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
        if github.issue_with_marker(exact_marker):
            print("existing smoke-test issue retained")
            return 0
        github.create_issue("AUTOPILOT smoke test: protected-path handoff", issue_body(base), "yuezidd-eng", SMOKE_ISSUE_LABELS)
        print("queued one harmless Device B smoke-test issue")
        return 0
    except (DispatchError, GitHubError, WorktreeError, subprocess.SubprocessError, ValueError) as error:
        print("CHECKPOINT: " + str(error))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
