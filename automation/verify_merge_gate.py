#!/usr/bin/env python3
"""Verify one exact-head owner merge gate without merging the pull request."""
from __future__ import annotations

import argparse
from pathlib import Path

from automation.dispatcher import AuthorityViolation, Config, DispatchError, Dispatcher, OWNER_A
from automation.github_cli import GitHubError
from automation.state_machine import StateError
from automation.worktrees import WorktreeError, fetch_and_verify


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--pr", required=True, type=int)
    arguments = parser.parse_args(argv)
    try:
        if arguments.pr < 1:
            raise AuthorityViolation("PR number must be positive")
        config = Config.from_toml(arguments.config)
        if config.role != "A" or config.github_login != OWNER_A:
            raise AuthorityViolation("human merge verification requires the Device-A owner profile")
        fetch_and_verify(config.clone_path, config.repository)
        dispatcher = Dispatcher(config)
        dispatcher.github.verify_identity(OWNER_A)
        payload = dispatcher.verify_human_merge_gate(arguments.pr)
        print("HUMAN_MERGE_GATE = VALID")
        print("PR_HEAD = " + str(payload["pr_head"]))
        print("OWNER_REVIEW_ID = " + str(payload["owner_review_id"]))
        print("GATE_VERSION = " + str(payload["gate_version"]))
        print("MERGED = FALSE")
        return 0
    except (DispatchError, GitHubError, StateError, WorktreeError, ValueError) as error:
        print("HUMAN_MERGE_GATE = INVALID")
        print("REASON = " + str(error))
        print("MERGED = FALSE")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
