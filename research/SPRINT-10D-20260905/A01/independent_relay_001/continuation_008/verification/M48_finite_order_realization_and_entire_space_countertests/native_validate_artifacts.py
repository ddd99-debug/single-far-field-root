from pathlib import Path
import hashlib
import json
import shutil

base = Path(__file__).resolve().parent
payload = json.loads((base / "verification.json").read_text(encoding="utf-8"))
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
report = payload["verification_report"]
assert set(report) == {"summary", "critical_errors", "gaps"}
assert isinstance(report["summary"], str) and report["summary"]
assert report["critical_errors"] == [] and report["gaps"] == []
assert payload["verdict"] == "correct" and payload["repair_hints"] == ""
checks = json.loads((base / "statement_checks.json").read_text(encoding="utf-8"))
assert checks["count"] == len(checks["items"]) == 64
assert sum(len(item["record"].get("steps", [])) for item in checks["items"]) == 344
references = json.loads((base / "reference_checks.json").read_text(encoding="utf-8"))
assert len(references) == 6
assert all(not item["critical_errors"] and not item["gaps"] for item in references)
state = json.loads((base / "STATE_DELTA.json").read_text(encoding="utf-8"))
assert all(value is True for value in state["done_when"].values())
assert state["proposed_control_changes"] == []
for required in ("RESULT.md", "STATE_DELTA.json", "DEPENDENCY_GRAPH.mmd"):
    assert (base / required).is_file()
certificate = json.loads((base / "seed_audit/replayed_certificate.json").read_text(encoding="utf-8"))
assert certificate["status"] == "PASS"
assert certificate["precision_bits"] == 768
assert [block["dimension"] for block in certificate["blocks"]] == [64, 64]
assert sum(len(block["inverse_row_sum_enclosures"]) for block in certificate["blocks"]) == 128
counterchecks = json.loads((base / "seed_audit/exact_counterchecks.json").read_text(encoding="utf-8"))
assert counterchecks["result"] == "PASS"
assert len(counterchecks["checks"]) == 3366
assert all(item["passed"] for item in counterchecks["checks"])
assert hashlib.sha256((base / "seed_audit/exact_counterchecks.py").read_bytes()).hexdigest() == "58560a51834cb38b714211a31dde9c77202cd99ecb909e135caabdf98e5c3511"
snapshot = base / "raw_runtime_log_snapshot.md"
if not snapshot.exists():
    shutil.copyfile(base / "log.md", snapshot)
result = {
    "status": "PASS",
    "verification_payload": "correct, zero critical errors, zero gaps",
    "statement_records": 64,
    "analytic_deduction_steps": 344,
    "reference_records": 6,
    "finite_arb_replay": "PASS",
    "finite_fraction_checks": 3366,
    "all_required_outputs_present": True,
    "hash_scope": "All files under the run directory except active log.md, CHECKSUMS.sha256 itself, and this validator's active stdout log",
    "active_stdout_excluded": "artifact_validation.log",
}
(base / "artifact_validation.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
files = sorted(path for path in base.rglob("*") if path.is_file()
    and path != base / "CHECKSUMS.sha256"
    and path != base / "log.md"
    and path != base / "artifact_validation.log")
lines = []
for path in files:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    lines.append(digest + "  " + path.relative_to(base).as_posix())
(base / "CHECKSUMS.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
for line in lines:
    digest, relative = line.split("  ", 1)
    assert hashlib.sha256((base / relative).read_bytes()).hexdigest() == digest
print(json.dumps({**result, "checksummed_files": len(lines)}, indent=2))
