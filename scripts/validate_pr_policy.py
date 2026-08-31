#!/usr/bin/env python3
"""Fail-closed policy validation for research pull requests.

BASE_COMMIT is the exact ``git merge-base <base> <head>`` SHA.  GitHub
metadata is passed by the workflow rather than inferred from branch names.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import PurePosixPath

REQUIRED = ("TASK_ID", "DEVICE", "ACCOUNT", "MODEL", "REASONING_LEVEL", "ROLE", "BASE_COMMIT", "BRANCH_CLASS", "RETHLAS_REQUIRED", "CANONICAL_CONTROL_WRITE", "NEW_MATHEMATICS")
PREFIXES = ("author", "audit", "blind", "rethlas", "root", "infra")
OWNER = "ddd99-debug"
BLIND_ARCHIVE = "blind-packets/"
ROOT_ARCHIVE = "archives/final/"
MAX_SIZE = 1_000_000
CERT_SUFFIXES = (".certificate", ".cert", ".proof", ".olean")

class PolicyError(Exception):
    pass

def git(*args, binary=False):
    result = subprocess.run(["git", *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if result.returncode:
        raise PolicyError("git {} failed: {}".format(" ".join(args), result.stderr.decode("utf-8", "replace").strip()))
    return result.stdout if binary else result.stdout.decode("utf-8", "strict")

def resolve(ref, remote=True):
    candidates = [ref]
    if remote and "/" not in ref and not re.fullmatch(r"[0-9a-fA-F]{7,64}", ref):
        candidates.append("refs/remotes/origin/" + ref)
    for candidate in candidates:
        try:
            return git("rev-parse", "--verify", candidate + "^{commit}").strip()
        except PolicyError:
            pass
    raise PolicyError("cannot resolve git ref {!r}".format(ref))

def changed(base, head):
    raw = git("diff", "--name-status", "-z", "{}...{}".format(base, head), binary=True)
    parts, index, result = raw.split(b"\0"), 0, []
    while index < len(parts) - 1:
        status = parts[index].decode("utf-8", "strict")
        index += 1
        if not status:
            continue
        count = 2 if status[0] in "RC" else 1
        if index + count > len(parts):
            raise PolicyError("malformed git diff output")
        paths = tuple(parts[index + offset].decode("utf-8", "strict") for offset in range(count))
        index += count
        result.append((status, paths))
    return result

def show(ref, path):
    return git("show", "{}:{}".format(ref, path), binary=True)

def exists(ref, path):
    return subprocess.run(["git", "cat-file", "-e", "{}:{}".format(ref, path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False).returncode == 0

def fields_from(body, errors):
    fields = {}
    for line in body.splitlines():
        if not line.strip():
            break
        match = re.fullmatch(r"([A-Z][A-Z0-9_]*)\s*=\s*(.*?)\s*", line)
        if not match:
            errors.append("PR metadata must start with KEY = VALUE fields")
            break
        key, value = match.groups()
        if key in fields:
            errors.append("duplicate PR metadata field: " + key)
        elif not value:
            errors.append("empty PR metadata field: " + key)
        else:
            fields[key] = value
    for key in REQUIRED:
        if key not in fields:
            errors.append("missing a non-empty required field: " + key)
    return fields

def archive_note_exists(head, path):
    parent = str(PurePosixPath(path).parent)
    return any(exists(head, ("" if parent == "." else parent + "/") + name) for name in ("MANIFEST.md", "REPRODUCE.md"))

def valid_checksum_entry(head, manifest_path, target_path, content):
    """Require well-formed SHA-256 text and an exact target-path binding."""
    if not exists(head, manifest_path):
        return False
    try:
        lines = show(head, manifest_path).decode("utf-8").splitlines()
    except UnicodeDecodeError:
        return False
    entries = []
    for line in lines:
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64})[ \t]+\*?([^\r\n]+)", line)
        if not match:
            return False
        entries.append((match.group(1).lower(), match.group(2)))
    expected = hashlib.sha256(content).hexdigest()
    exact_names = {target_path, PurePosixPath(target_path).name}
    return bool(entries) and any(digest == expected and name in exact_names for digest, name in entries)

def valid_sha256_companion(head, path, content):
    return valid_checksum_entry(head, path + ".sha256", path, content)

def certificate(path):
    lower = path.lower()
    return "certificate" in PurePosixPath(lower).name or lower.endswith(CERT_SUFFIXES)

def validate_csv(path, content, errors):
    try:
        rows = list(csv.reader(content.decode("utf-8").splitlines(), strict=True))
    except (UnicodeDecodeError, csv.Error) as error:
        errors.append("invalid CSV in {}: {}".format(path, error)); return
    if not rows:
        return
    header = rows[0]
    if len(header) != len(set(header)):
        errors.append("CSV header has duplicate columns in " + path); return
    for number, row in enumerate(rows[1:], 2):
        if row and len(row) != len(header):
            errors.append("CSV row {} has wrong column count in {}".format(number, path))
    if "claim_id" not in header:
        return
    seen, column = set(), header.index("claim_id")
    for number, row in enumerate(rows[1:], 2):
        if not row or len(row) != len(header):
            continue
        claim_id = row[column].strip()
        if not claim_id:
            errors.append("empty claim_id on CSV row {} in {}".format(number, path))
        elif claim_id in seen:
            errors.append("duplicate claim_id {!r} in {}".format(claim_id, path))
        else:
            seen.add(claim_id)

def validate(args):
    errors = []
    try:
        base, head = resolve(args.base), resolve(args.head, False)
        changes = changed(base, head)
        if args.pr_body_file:
            with open(args.pr_body_file, encoding="utf-8") as source:
                body = source.read()
        else:
            body = os.environ[args.pr_body_env]
    except (OSError, PolicyError) as error:
        return [str(error)]
    fields = fields_from(body, errors)
    metadata = {"PR author": args.pr_author, "repository owner": args.repository_owner, "base repository": args.base_repository, "head repository": args.head_repository}
    for label, value in metadata.items():
        if not value:
            errors.append("required GitHub metadata unavailable: " + label)
    if args.base_repository and "/" in args.base_repository and args.base_repository.split("/", 1)[0] != args.repository_owner:
        errors.append("base repository does not belong to the actual repository owner")
    branch_class = args.branch.split("/", 1)[0] if "/" in args.branch else ""
    if branch_class not in PREFIXES:
        errors.append("branch {!r} does not use an allowed prefix".format(args.branch))
    if fields.get("ACCOUNT") and fields["ACCOUNT"] != args.pr_author:
        errors.append("ACCOUNT does not match actual PR author")
    if fields.get("BRANCH_CLASS") and fields["BRANCH_CLASS"] != branch_class:
        errors.append("BRANCH_CLASS does not match actual branch prefix")
    try:
        merge_base = git("merge-base", base, head).strip()
        if fields.get("BASE_COMMIT") != merge_base:
            errors.append("BASE_COMMIT must equal the merge base {}".format(merge_base))
    except PolicyError as error:
        errors.append(str(error))
    owner_a = args.pr_author == args.repository_owner == OWNER and fields.get("DEVICE") == "A" and fields.get("ACCOUNT") == OWNER and args.head_repository == args.base_repository
    root_control = owner_a and branch_class == "root" and fields.get("CANONICAL_CONTROL_WRITE") == "ALLOWED"
    rethlas_allowed = owner_a and branch_class == "rethlas" and fields.get("RETHLAS_REQUIRED") == "TRUE"
    relevant = [path for _, paths in changes for path in paths]
    if any(path.startswith("control/") for path in relevant) and not root_control:
        errors.append("control/** requires an owner-authored root/* PR on Device A with CANONICAL_CONTROL_WRITE=ALLOWED")
    if branch_class == "rethlas" and not rethlas_allowed:
        errors.append("rethlas/* requires repository owner ddd99-debug on Device A with RETHLAS_REQUIRED=TRUE")
    if branch_class == "audit":
        for path in relevant:
            allowed = path.startswith(("audit/", "evidence/audits/")) or re.match(r"rounds/[^/]+/audit/", path)
            if not allowed:
                errors.append("audit branch may modify only audit paths, not " + path)
    added_certs = [paths[-1] for status, paths in changes if status[0] == "A" and certificate(paths[-1])]
    if branch_class == "rethlas":
        for path in added_certs:
            parent = str(PurePosixPath(path).parent)
            prefix = "" if parent == "." else parent + "/"
            if not valid_checksum_entry(head, prefix + "CHECKSUMS.sha256", path, show(head, path)):
                errors.append("new Rethlas certificate {} lacks a valid CHECKSUMS.sha256 entry".format(path))
            if not any(exists(head, prefix + note) for note in ("REPRODUCE.md", "REPLAY.md")):
                errors.append("new Rethlas certificate {} lacks reproduction evidence".format(path))
    for status, paths in changes:
        if status[0] not in "AMRCT":
            continue
        path = paths[-1]
        try:
            content = show(head, path)
            size = len(content)
        except PolicyError as error:
            errors.append("cannot inspect {}: {}".format(path, error)); continue
        lower = path.lower()
        try:
            content.decode("utf-8")
            binary = b"\0" in content
        except UnicodeDecodeError:
            binary = True
        payload = lower.endswith(".zip") or binary or size > MAX_SIZE
        blind_allowed = branch_class == "blind" and path.startswith(BLIND_ARCHIVE)
        root_allowed = branch_class == "root" and owner_a and path.startswith(ROOT_ARCHIVE)
        if payload and not (blind_allowed or root_allowed):
            errors.append("branch {} may not add archive/binary payload {}".format(branch_class or "unknown", path))
        if payload and (blind_allowed or root_allowed):
            if not valid_sha256_companion(head, path, content):
                errors.append("permitted archive {} lacks a valid companion .sha256".format(path))
            if not archive_note_exists(head, path):
                errors.append("permitted archive {} lacks MANIFEST.md or REPRODUCE.md".format(path))
        if lower.endswith(".json"):
            try:
                json.loads(content.decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError) as error:
                errors.append("invalid JSON in {}: {}".format(path, error))
        if lower.endswith(".csv"):
            validate_csv(path, content, errors)
    return errors

def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True); parser.add_argument("--head", required=True); parser.add_argument("--branch", required=True)
    parser.add_argument("--pr-body-file"); parser.add_argument("--pr-body-env"); parser.add_argument("--pr-author", default=os.getenv("PR_AUTHOR_LOGIN"))
    parser.add_argument("--repository-owner", default=os.getenv("REPOSITORY_OWNER_LOGIN")); parser.add_argument("--base-repository", default=os.getenv("BASE_REPOSITORY")); parser.add_argument("--head-repository", default=os.getenv("HEAD_REPOSITORY"))
    args = parser.parse_args()
    if bool(args.pr_body_file) == bool(args.pr_body_env):
        parser.error("provide exactly one of --pr-body-file or --pr-body-env")
    return args

if __name__ == "__main__":
    problems = validate(parse_args())
    if problems:
        print("FAIL: research PR policy violations:"); [print("- " + problem) for problem in problems]; sys.exit(1)
    print("PASS: research PR policy validation succeeded")
