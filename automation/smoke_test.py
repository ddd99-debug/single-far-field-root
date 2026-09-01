#!/usr/bin/env python3
"""Create one harmless, idempotent post-merge smoke-test issue."""
from __future__ import annotations

import argparse
from pathlib import Path
import subprocess

from automation.dispatcher import Config, DispatchError
from automation.github_cli import GitHubCLI, GitHubError


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        config = Config.from_toml(args.config)
        if config.role != "B" or config.github_login != "yuezidd-eng":
            raise DispatchError("smoke issue creation is permitted only on configured Device B")
        base = subprocess.run(["git", "-C", str(config.clone_path), "rev-parse", "origin/main"], check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout.strip()
        github = GitHubCLI(config.gh_binary, config.repository)
        github.verify_identity(config.github_login)
        marker = "<!-- sff-autopilot:smoke-test-v1:{} -->".format(base)
        if github.issue_with_marker(marker):
            print("existing smoke-test issue retained")
            return 0
        body = """{marker}
TASK_ID = AUTOPILOT-SMOKE-001
DEVICE = B
ACCOUNT = yuezidd-eng
BASE_BRANCH = main
BASE_COMMIT = {base}
TARGET_BRANCH = infra/autopilot-smoke-output
CANONICAL_CONTROL_WRITE = FORBIDDEN
RETHLAS_REQUIRED = FALSE
ALLOWED_PATHS = automation/smoke-output/**
VALIDATIONS = autopilot_tests

Create only a harmless smoke-output artifact and its focused test. This task
must stop at human:merge-required and must never be merged automatically.
""".format(marker=marker, base=base)
        github.create_issue("AUTOPILOT smoke test: protected-path handoff", body, "yuezidd-eng", ("agent:B-author", "autopilot:queued", "canonical:forbidden"))
        print("queued one harmless Device B smoke-test issue")
        return 0
    except (DispatchError, GitHubError, subprocess.SubprocessError) as error:
        print("CHECKPOINT: " + str(error))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
