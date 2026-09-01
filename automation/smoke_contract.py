"""The narrowly scoped, hash-bound post-merge smoke-task exception."""
from __future__ import annotations

import hashlib
import json
from typing import Mapping


SMOKE_TASK_ID = "AUTOPILOT-SMOKE-001"
SMOKE_BRANCH = "infra/autopilot-smoke-output"
SMOKE_ALLOWLIST = "automation/smoke-output/**"
SMOKE_VALIDATIONS = "autopilot_tests"
SMOKE_EXPECTED_AUTHOR = "yuezidd-eng"
_HASH_FIELD = "SMOKE_CONTRACT_SHA256"


def metadata(base_commit: str) -> dict[str, str]:
    """Return the complete canonical smoke metadata, excluding its digest."""
    return {
        "TASK_ID": SMOKE_TASK_ID,
        "DEVICE": "B",
        "ACCOUNT": SMOKE_EXPECTED_AUTHOR,
        "BASE_BRANCH": "main",
        "BASE_COMMIT": base_commit,
        "TARGET_BRANCH": SMOKE_BRANCH,
        "CANONICAL_CONTROL_WRITE": "FORBIDDEN",
        "RETHLAS_REQUIRED": "FALSE",
        "ALLOWED_PATHS": SMOKE_ALLOWLIST,
        "VALIDATIONS": SMOKE_VALIDATIONS,
        "TASK_KIND": "INFRASTRUCTURE",
        "EXPECTED_PR_AUTHOR": SMOKE_EXPECTED_AUTHOR,
    }


def digest(fields: Mapping[str, str]) -> str:
    """Hash exactly the complete canonical metadata, in a stable encoding."""
    canonical = json.dumps(dict(fields), sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def marker(base_commit: str, contract_digest: str) -> str:
    return "<!-- sff-autopilot:smoke-test-v2:{}:{} -->".format(base_commit, contract_digest)


def fields_with_digest(base_commit: str) -> dict[str, str]:
    fields = metadata(base_commit)
    fields[_HASH_FIELD] = digest(fields)
    return fields


def issue_body(base_commit: str) -> str:
    fields = fields_with_digest(base_commit)
    return "{}\n{}\n\nCreate only a harmless smoke-output artifact and its focused test. This task\nmust stop at human:merge-required and must never be merged automatically.\n".format(
        marker(base_commit, fields[_HASH_FIELD]),
        "\n".join("{} = {}".format(name, value) for name, value in fields.items()),
    )


def verifies(body: str, parsed_raw: Mapping[str, str], fetched_main: str) -> bool:
    """Accept only the generated contract at the current fetched main head."""
    expected = fields_with_digest(fetched_main)
    if dict(parsed_raw) != expected:
        return False
    contract_digest = expected[_HASH_FIELD]
    if digest({name: value for name, value in expected.items() if name != _HASH_FIELD}) != contract_digest:
        return False
    exact_marker = marker(fetched_main, contract_digest)
    return body.count(exact_marker) == 1
