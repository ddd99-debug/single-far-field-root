"""Recheck saved verification JSON and artifact hashes; no mathematical computation."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
payload = json.loads((root / "verification.json").read_text(encoding="utf-8"))
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
report = payload["verification_report"]
assert set(report) == {"summary", "critical_errors", "gaps"}
assert isinstance(report["summary"], str) and report["summary"]
for name in ("critical_errors", "gaps"):
    assert isinstance(report[name], list)
    for finding in report[name]:
        assert set(finding) == {"location", "issue"}
        assert all(isinstance(v, str) and v for v in finding.values())
has_findings = bool(report["critical_errors"] or report["gaps"])
assert payload["verdict"] == ("wrong" if has_findings else "correct")
assert isinstance(payload["repair_hints"], str)
assert bool(payload["repair_hints"].strip()) == has_findings

count = 0
for line in (root / "CHECKSUMS.sha256").read_text(encoding="utf-8-sig").splitlines():
    if not line.strip():
        continue
    digest, relative = line.split("  ", 1)
    artifact = (root / relative).resolve()
    assert artifact.is_relative_to(root), f"Path outside run: {relative}"
    assert artifact.is_file(), f"Missing file: {relative}"
    actual = hashlib.sha256(artifact.read_bytes()).hexdigest()
    assert actual == digest.lower(), f"Checksum mismatch: {relative}"
    count += 1

print(json.dumps({"status": "ok", "run_id": root.name,
                  "native_verdict": payload["verdict"],
                  "critical_errors": len(report["critical_errors"]),
                  "gaps": len(report["gaps"]), "checksums_verified": count},
                 ensure_ascii=False))

