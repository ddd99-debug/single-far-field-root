"""Read-only integrity check for M87 audit artifacts; not a proof assistant."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parent
payload = json.loads((ROOT / "verification.json").read_text(encoding="utf-8-sig"))
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
report = payload["verification_report"]
assert set(report) == {"summary", "critical_errors", "gaps"}
assert isinstance(report["summary"], str) and report["summary"]
issues = []
for channel in ("statement_checks", "reference_checks", "failed_checks"):
    for line in (ROOT / "audit_memory" / (channel + ".jsonl")).read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        record = json.loads(line)["record"]
        issues.extend(record.get("critical_errors", []))
        issues.extend(record.get("gaps", []))
        if record.get("critical_error"):
            issues.append(record["critical_error"])
assert not issues
assert payload["verdict"] == "correct"
assert report["critical_errors"] == report["gaps"] == []
assert payload["repair_hints"] == ""
count = 0
for line in (ROOT / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
    digest, relative = line.split("  ", 1)
    target = (ROOT / relative).resolve()
    assert target.is_relative_to(ROOT), relative
    assert hashlib.sha256(target.read_bytes()).hexdigest() == digest, relative
    count += 1
print(json.dumps({"artifact_integrity": "ok", "hashed_files": count, "native_verdict": payload["verdict"], "mathematical_formalization": False}))

