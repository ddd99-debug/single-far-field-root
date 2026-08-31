#!/usr/bin/env python3
"""Validate collaboration policy for research pull requests.

The validator deliberately uses only the Python standard library so that it can
run both in GitHub Actions and in an ordinary local checkout.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import subprocess
import sys
from pathlib import PurePosixPath
from typing import Iterable


REQUIRED_PR_FIELDS = (
    "TASK_ID",
    "DEVICE",
    "ACCOUNT",
    "MODEL",
    "REASONING_LEVEL",
    "ROLE",
    "BASE_COMMIT",
    "BRANCH_CLASS",
    "RETHLAS_REQUIRED",
    "CANONICAL_CONTROL_WRITE",
    "NEW_MATHEMATICS",
)
ALLOWED_BRANCH_PREFIXES = (
    "author/",
    "audit/",
    "blind/",
    "rethlas/",
    "root/",
    "infra/",
)
AUDIT_ALLOWED_PATHS = (
    "audit/",
    "evidence/audits/",
)
ALLOWED_ARCHIVE_PATHS = (
    "archive/",
    "archives/",
    "artifacts/archive/",
)
MAX_ORDINARY_FILE_BYTES = 1_000_000
CERTIFICATE_SUFFIXES = (".certificate", ".cert", ".proof", ".olean")


class PolicyError(Exception):
    """A git or input error that must make the policy fail closed."""


def run_git(*args: str, text: bool = True) -> str | bytes:
    completed = subprocess.run(
        ["git", *args],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if completed.returncode:
        detail = completed.stderr.decode("utf-8", "replace").strip()
        raise PolicyError("git {} failed: {}".format(" ".join(args), detail))
    if text:
        return completed.stdout.decode("utf-8", "strict")
    return completed.stdout


def resolve_ref(ref: str, fallback_remote: bool = True) -> str:
    candidates = [ref]
    if fallback_remote and "/" not in ref and not re.fullmatch(r"[0-9a-fA-F]{7,64}", ref):
        candidates.append("refs/remotes/origin/{}".format(ref))
    for candidate in candidates:
        try:
            return str(run_git("rev-parse", "--verify", candidate + "^{commit}")).strip()
        except PolicyError:
            continue
    raise PolicyError("cannot resolve git ref {!r}".format(ref))


def current_branch() -> str:
    try:
        return str(run_git("symbolic-ref", "--quiet", "--short", "HEAD")).strip()
    except PolicyError:
        return ""


def changed_files(base: str, head: str) -> list[tuple[str, tuple[str, ...]]]:
    raw = run_git("diff", "--name-status", "-z", "{}...{}".format(base, head), text=False)
    assert isinstance(raw, bytes)
    pieces = raw.split(b"\0")
    changes: list[tuple[str, tuple[str, ...]]] = []
    index = 0
    while index < len(pieces) - 1:
        status = pieces[index].decode("utf-8", "strict")
        index += 1
        if not status:
            continue
        path_count = 2 if status[0] in {"R", "C"} else 1
        if index + path_count > len(pieces):
            raise PolicyError("malformed git --name-status output")
        paths = tuple(pieces[index + offset].decode("utf-8", "strict") for offset in range(path_count))
        index += path_count
        changes.append((status, paths))
    return changes


def is_added_or_modified(status: str) -> bool:
    return status[0] in {"A", "M", "R", "C", "T"}


def path_is_allowed_archive(path: str) -> bool:
    return path.startswith(ALLOWED_ARCHIVE_PATHS)


def path_is_audit_allowed(path: str) -> bool:
    if path.startswith(AUDIT_ALLOWED_PATHS):
        return True
    parts = PurePosixPath(path).parts
    return len(parts) >= 3 and parts[0] == "rounds" and parts[2] == "audit"


def is_certificate(path: str) -> bool:
    lower = path.lower()
    return "certificate" in PurePosixPath(lower).name or lower.endswith(CERTIFICATE_SUFFIXES)


def read_file_at(ref: str, path: str) -> bytes:
    output = run_git("show", "{}:{}".format(ref, path), text=False)
    assert isinstance(output, bytes)
    return output


def path_exists_at(ref: str, path: str) -> bool:
    result = subprocess.run(
        ["git", "cat-file", "-e", "{}:{}".format(ref, path)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    return result.returncode == 0


def read_pr_body(args: argparse.Namespace) -> str:
    if args.pr_body_file:
        try:
            with open(args.pr_body_file, "r", encoding="utf-8") as handle:
                return handle.read()
        except OSError as error:
            raise PolicyError("cannot read PR body file: {}".format(error)) from error
    if args.pr_body_env:
        value = os.getenv(args.pr_body_env)
        if value is None:
            raise PolicyError("PR body environment variable {!r} is unset".format(args.pr_body_env))
        return value
    value = os.getenv("PR_BODY")
    if value is not None:
        return value
    raise PolicyError("provide --pr-body-file, --pr-body-env, or PR_BODY")


def validate_pr_body(body: str, errors: list[str]) -> None:
    for field in REQUIRED_PR_FIELDS:
        expression = re.compile(r"^\s*{}\s*=\s*(\S(?:.*\S)?)\s*$".format(re.escape(field)), re.MULTILINE)
        if not expression.search(body):
            errors.append("PR description is missing a non-empty required field: {}".format(field))


def validate_json(path: str, content: bytes, errors: list[str]) -> None:
    try:
        json.loads(content.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        errors.append("invalid JSON in {}: {}".format(path, error))


def validate_csv(path: str, content: bytes, errors: list[str]) -> None:
    try:
        text = content.decode("utf-8")
        rows = list(csv.reader(text.splitlines(), strict=True))
    except (UnicodeDecodeError, csv.Error) as error:
        errors.append("invalid CSV in {}: {}".format(path, error))
        return
    if not rows:
        return
    header = rows[0]
    if len(header) != len(set(header)):
        errors.append("CSV header has duplicate columns in {}".format(path))
        return
    for number, row in enumerate(rows[1:], start=2):
        if not row:
            continue
        if len(row) != len(header):
            errors.append("CSV row {} has {} columns; expected {} in {}".format(number, len(row), len(header), path))
    if "claim_id" not in header:
        return
    claim_column = header.index("claim_id")
    seen: set[str] = set()
    for number, row in enumerate(rows[1:], start=2):
        if not row:
            continue
        if len(row) != len(header):
            continue
        claim_id = row[claim_column].strip()
        if not claim_id:
            errors.append("empty claim_id on CSV row {} in {}".format(number, path))
        elif claim_id in seen:
            errors.append("duplicate claim_id {!r} in {}".format(claim_id, path))
        else:
            seen.add(claim_id)


def validate_rethlas_certificate(head: str, changed: Iterable[tuple[str, tuple[str, ...]]], errors: list[str]) -> None:
    added_certificates = [
        paths[-1]
        for status, paths in changed
        if status[0] == "A" and is_certificate(paths[-1])
    ]
    for certificate in added_certificates:
        parent = str(PurePosixPath(certificate).parent)
        if parent == ".":
            parent = ""
        candidates = [
            "{}{}".format(parent + "/" if parent else "", name)
            for name in ("CHECKSUMS.sha256", "REPRODUCE.md", "REPLAY.md")
        ]
        if not any(path_exists_at(head, candidate) for candidate in candidates):
            errors.append(
                "new Rethlas certificate {} lacks CHECKSUMS.sha256, REPRODUCE.md, or REPLAY.md in its directory".format(certificate)
            )


def validate(args: argparse.Namespace) -> list[str]:
    errors: list[str] = []
    try:
        base = resolve_ref(args.base)
        head = resolve_ref(args.head, fallback_remote=False)
        changed = changed_files(base, head)
        body = read_pr_body(args)
    except PolicyError as error:
        return [str(error)]

    branch = args.branch or os.getenv("HEAD_REF") or os.getenv("GITHUB_HEAD_REF") or current_branch()
    if not branch:
        errors.append("cannot determine the pull request branch; pass --branch or HEAD_REF")
    elif not branch.startswith(ALLOWED_BRANCH_PREFIXES):
        errors.append("branch {!r} does not use an allowed prefix: {}".format(branch, ", ".join(ALLOWED_BRANCH_PREFIXES)))

    validate_pr_body(body, errors)
    relevant_paths: list[str] = []
    for status, paths in changed:
        relevant_paths.extend(paths if status[0] in {"R", "C"} else (paths[-1],))
    if branch and not branch.startswith("root/"):
        for path in relevant_paths:
            if path.startswith("control/"):
                errors.append("non-root branch {!r} may not modify {}".format(branch, path))
    if branch and branch.startswith("audit/"):
        for path in relevant_paths:
            if not path_is_audit_allowed(path):
                errors.append("audit branch may modify only audit paths, not {}".format(path))
    if branch and branch.startswith("rethlas/"):
        for path in relevant_paths:
            if path.startswith("control/"):
                errors.append("rethlas branch may not modify {}".format(path))
        validate_rethlas_certificate(head, changed, errors)

    for status, paths in changed:
        if not is_added_or_modified(status):
            continue
        path = paths[-1]
        try:
            size = int(str(run_git("cat-file", "-s", "{}:{}".format(head, path))).strip())
            content = read_file_at(head, path)
        except (PolicyError, ValueError) as error:
            errors.append("cannot inspect changed file {}: {}".format(path, error))
            continue
        archived = path_is_allowed_archive(path)
        lower = path.lower()
        if lower.endswith(".zip") and not archived:
            errors.append("ordinary PR may not add ZIP file {}".format(path))
        if size > MAX_ORDINARY_FILE_BYTES and not archived:
            errors.append("ordinary PR file {} is larger than {} bytes".format(path, MAX_ORDINARY_FILE_BYTES))
        if (b"\0" in content or not _is_utf8(content)) and not archived:
            errors.append("ordinary PR may not add raw binary file {}".format(path))
        if lower.endswith(".json"):
            validate_json(path, content, errors)
        if lower.endswith(".csv"):
            validate_csv(path, content, errors)
    return errors


def _is_utf8(content: bytes) -> bool:
    try:
        content.decode("utf-8")
    except UnicodeDecodeError:
        return False
    return True


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default=os.getenv("BASE_REF") or os.getenv("GITHUB_BASE_REF"))
    parser.add_argument("--head", default=os.getenv("HEAD_REF_FOR_POLICY") or os.getenv("GITHUB_SHA") or "HEAD")
    parser.add_argument("--branch", default=None, help="PR head branch; required when HEAD is detached")
    parser.add_argument("--pr-body-file", default=None)
    parser.add_argument("--pr-body-env", default=None)
    args = parser.parse_args()
    if not args.base:
        parser.error("--base or BASE_REF/GITHUB_BASE_REF is required")
    return args


def main() -> int:
    errors = validate(parse_args())
    if errors:
        print("FAIL: research PR policy violations:")
        for error in errors:
            print("- {}".format(error))
        return 1
    print("PASS: research PR policy validation succeeded")
    return 0


if __name__ == "__main__":
    sys.exit(main())
