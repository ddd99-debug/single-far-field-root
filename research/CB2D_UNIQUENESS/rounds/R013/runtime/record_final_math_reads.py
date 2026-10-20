"""Bind the coordinator's final full reads and exact, limited adjudication."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "runtime"
paths = [
    "results/frozen/C_003/CROSS_CHALLENGE_003.md",
    "results/frozen/C_003/FIRST_REPORT_003.md",
    "results/frozen/C_003/READ_LEDGER_003.md",
    "results/frozen/C_003/RESULT_003.md",
    "results/frozen/MAIN_003/READ_LEDGER_003.md",
    "results/frozen/MAIN_004/ADJUDICATION_004.md",
    "results/frozen/MAIN_004/RESULT_004.md",
    "results/frozen/MAIN_004/REVIEW_SCOPE_004.md",
    "results/frozen/MAIN_004/READ_LEDGER_004.md",
    "results/frozen/MAIN_004/STATE_DELTA_004.json",
    "results/COORDINATOR_ORIGINAL_COLUMN_LOOP_TEST_007.md",
]
entries = []
for rel in paths:
    data = (ROOT / rel).read_bytes()
    entries.append({
        "path": rel, "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "read_scope": "FULL_BODY; immutable C first report was read before freeze "
                      "and the frozen hash matches those exact read bytes"
                      if rel.endswith("C_003/FIRST_REPORT_003.md") else "FULL_FROZEN_BODY",
    })
state = json.loads(
    (ROOT / "results/frozen/MAIN_004/STATE_DELTA_004.json").read_text(encoding="utf-8")
)
assert state["finite_fiber"]["evidence_level"] == "AUDIT_FINDING_ONLY"
assert state["finite_fiber"]["mathematical_status"] == "SCOPED_ACCEPTED_BY_ORIGINAL_MAIN"
assert not state["reviewed_object"]["repair_required"]
assert all(state["branch_statuses"][key] == "UNPROVED"
           for key in ["M", "X0", "N2", "X2", "CB2D"])
report = {
    "at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "reader": "outer coordinator",
    "files": entries,
    "earlier_fresh_review_reads": "COORDINATOR_FRESH_REVIEW_READ_RECEIPT.json",
    "C003_complete_untruncated_display": "zero-based lines 0..240, "
                                         "241..500, and 501..EOF",
    "MAIN004_full_display_untruncated": True,
    "coordinator_checked": [
        "Boundary finite order, smooth normal division before angular remainder, "
        "finite actual nodal branches including tangent circle contacts",
        "Common-germ open/closed propagation only on actual connected local fluid",
        "Whole oriented edge injection and touching containment",
        "Full annular kernel, genuine independent total-area upper bound, "
        "finite descent without a nonsmooth limit",
        "Original disk-loop signs and actual q, all-mode source, no monotone "
        "or distinct-pair counterexample claim",
        "Finite ambiguity does not eliminate the nonzero actual annular source",
    ],
    "coordinator_decision": "Accept the precise partial theorem at "
                            "AUDIT_FINDING_ONLY and retain all stated exclusions; "
                            "BOUNDED_CHECKPOINT after fixed delivery.",
    "new_reviewer_repair_inherited": False,
    "whole_original_problem_proved": False,
    "metadata_correction": "results/COORDINATOR_METADATA_ERRATUM_008.md",
    "unrelated_late_tool_limits": [
        "One functions.exec orchestration had a JavaScript SyntaxError before "
        "any nested call; the corrected invocation was then used.",
        "A guessed input/FIXED_SOURCE_INDEX.md read returned file-not-found. "
        "No dependency or full-reading claim relies on that nonexistent path.",
    ],
    "these_notes_are_current_observations_not_reconstructed_missing_history": True,
}
with (R / "COORDINATOR_FINAL_MATH_READ_RECEIPT.json").open(
    "x", encoding="utf-8"
) as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
    stream.write("\n")
print(json.dumps({"full_reads": len(entries), "evidence": "AUDIT_FINDING_ONLY",
                  "first_gap": "second actual member remains unexcluded"}))
