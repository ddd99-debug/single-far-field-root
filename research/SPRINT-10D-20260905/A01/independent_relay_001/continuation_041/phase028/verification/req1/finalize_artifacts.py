"""Export this run's memory, validate saved output, and checksum fixed artifacts."""
from pathlib import Path
import hashlib
import json

base = Path(__file__).resolve().parent
run_id = base.name
workspace = base.parent.parent
memory = workspace / "memory" / run_id
channels = (
    "statement_checks", "reference_checks", "verification_reports",
    "failed_checks", "events",
)
for channel in channels:
    source = memory / (channel + ".jsonl")
    (base / source.name).write_bytes(source.read_bytes())
(base / "memory_meta.json").write_bytes((memory / "meta.json").read_bytes())

def read_records(name):
    return [
        json.loads(line)["record"]
        for line in (base / (name + ".jsonl")).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]

payload = json.loads((base / "verification.json").read_text(encoding="utf-8"))
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
report = payload["verification_report"]
assert set(report) == {"summary", "critical_errors", "gaps"}
assert payload["verdict"] == "correct"
assert payload["repair_hints"] == ""
assert report["critical_errors"] == [] and report["gaps"] == []
reports = read_records("verification_reports")
assert [record for record in reports if "verification_report" in record][-1] == payload
assert reports[-1]["event_type"] == "final_report_written"
assert reports[-1]["verdict"] == payload["verdict"]
checks = read_records("statement_checks") + read_records("reference_checks")
assert all(not item.get("critical_errors") and not item.get("gaps") for item in checks)
assert read_records("failed_checks") == []
state = json.loads((base / "STATE_DELTA.json").read_text(encoding="utf-8"))
assert state["terminal_verdict"] == "PROVED" and not state["original_problem_solved"]
assert (base / "prompt.md").is_file()

files = sorted(
    path for path in base.iterdir()
    if path.is_file() and path.name not in {"CHECKSUMS.sha256", "log.md"}
)
manifest = "".join(
    hashlib.sha256(path.read_bytes()).hexdigest() + "  " + path.name + "\n"
    for path in files
)
(base / "CHECKSUMS.sha256").write_text(manifest, encoding="utf-8", newline="\n")
for line in manifest.splitlines():
    digest, name = line.split("  ", 1)
    assert hashlib.sha256((base / name).read_bytes()).hexdigest() == digest
print(json.dumps({
    "saved_output_readback": "PASS",
    "memory_snapshot_consistency": "PASS",
    "checksum_readback": "PASS",
    "checksummed_file_count": len(files),
    "statement_check_count": len(read_records("statement_checks")),
    "reference_check_count": len(read_records("reference_checks")),
    "failed_check_count": len(read_records("failed_checks")),
    "live_native_log_excluded": "log.md",
}, indent=2))
