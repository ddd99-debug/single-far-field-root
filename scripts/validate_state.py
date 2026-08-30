#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

REQUIRED_WORKFLOW = {
    "schema_version",
    "project_name",
    "canonical_round",
    "terminal_status",
    "first_open_arrow",
    "active_route",
    "promoted_claim_ids",
    "refuted_claim_ids",
    "revoked_claim_ids",
    "next_allowed_actions",
}
REQUIRED_LEDGER = [
    "claim_id",
    "round_id",
    "statement",
    "hypotheses",
    "status",
    "dependency_ids",
    "evidence_paths",
    "audit_status",
    "commit_hash",
    "notes",
]


def main() -> int:
    workflow_path = Path("control/workflow.json")
    ledger_path = Path("control/CLAIM_LEDGER.csv")
    errors: list[str] = []

    try:
        workflow = json.loads(workflow_path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"workflow.json invalid: {exc}")
        workflow = {}

    missing = REQUIRED_WORKFLOW - set(workflow)
    if missing:
        errors.append(f"workflow.json missing keys: {sorted(missing)}")

    try:
        with ledger_path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != REQUIRED_LEDGER:
                errors.append(
                    f"CLAIM_LEDGER.csv header mismatch: expected {REQUIRED_LEDGER}, got {reader.fieldnames}"
                )
            ids: set[str] = set()
            for line_no, row in enumerate(reader, start=2):
                cid = (row.get("claim_id") or "").strip()
                if not cid:
                    errors.append(f"ledger line {line_no}: empty claim_id")
                elif cid in ids:
                    errors.append(f"ledger line {line_no}: duplicate claim_id {cid}")
                ids.add(cid)
    except Exception as exc:
        errors.append(f"CLAIM_LEDGER.csv invalid: {exc}")

    if errors:
        print("STATE VALIDATION FAILED", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print("STATE VALIDATED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
