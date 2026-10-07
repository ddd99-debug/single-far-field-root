"""Assemble current-run audit records and SHA-256 checksums; no mathematics is inferred."""
from pathlib import Path
import hashlib
import json
root = Path(__file__).resolve().parent
run_id = root.name
workspace = root.parent.parent
memory = workspace / "memory" / run_id
records = []
for line in (memory / "statement_checks.jsonl").read_text(encoding="utf-8").splitlines():
    if line.strip():
        item = json.loads(line)
        records.append(item.get("record", item))
parts = ["# Sequential verification checks", "", "Run: " + run_id, ""]
for record in records:
    parts.extend(["## " + record.get("location", "Check"), "", "Status: " + record.get("status", "recorded"), ""])
    for step in record.get("steps", []):
        parts.append("- " + step)
    parts.extend(["", "Critical errors: " + json.dumps(record.get("critical_errors", []), ensure_ascii=False),
                  "Gaps: " + json.dumps(record.get("gaps", []), ensure_ascii=False), ""])
(root / "SEQUENTIAL_CHECKS.md").write_text("\n".join(parts), encoding="utf-8")
payload = json.loads((root / "verification.json").read_text(encoding="utf-8"))
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
assert payload["verdict"] == "correct"
assert payload["verification_report"]["critical_errors"] == []
assert payload["verification_report"]["gaps"] == []
assert payload["repair_hints"] == ""
for sub, filename, indices in [
    ("paired_audit", "outer_m13_certificate_replay.json", [(3,129),(4,130)]),
    ("first_order_audit", "complex_dipole_certificate.replay.json", [(2,128),(3,129)]),
]:
    cert = json.loads((root / sub / filename).read_text(encoding="utf-8"))
    assert cert["status"] == "PASS" and cert["precision_bits"] == 768
    assert [(b["first_index"],b["last_index"]) for b in cert["blocks"]] == indices
    assert all(b["dimension"] == 64 and len(b["inverse_row_sum_enclosures"]) == 64 for b in cert["blocks"])
manifest = root / "CHECKSUMS.sha256"
lines = []
for path in sorted(root.rglob("*")):
    if path.is_file() and path != manifest:
        lines.append(hashlib.sha256(path.read_bytes()).hexdigest() + "  " + path.relative_to(root).as_posix())
manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")
for line in lines:
    digest, relative = line.split("  ", 1)
    assert hashlib.sha256((root / relative).read_bytes()).hexdigest() == digest
print(json.dumps({"verification_json_valid": True, "statement_records": len(records),
                  "both_certificates_checked": True, "checksummed_files": len(lines)}, indent=2))
