from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))
def inside(path):
    resolved = path.resolve()
    assert resolved.is_relative_to(root), str(resolved)
    return resolved

snapshot = read_json(root / "AUDIT_SNAPSHOT.json")
raw = (root / "verification.json").read_bytes()
payload = json.loads(raw)
assert payload == snapshot["verification"]
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
report = payload["verification_report"]
assert set(report) == {"summary", "critical_errors", "gaps"}
assert isinstance(report["summary"], str) and report["summary"]
assert report["critical_errors"] == [] and report["gaps"] == []
assert payload["verdict"] == "correct" and payload["repair_hints"] == ""
assert snapshot["statement_checks"]["count"] == 116
assert snapshot["reference_checks"]["count"] == 13
assert snapshot["failed_checks"]["count"] == 0
for channel in ("statement_checks", "reference_checks"):
    for item in snapshot[channel]["items"]:
        record = item["record"]
        assert record.get("critical_errors", []) == []
        assert record.get("gaps", []) == []
        assert record.get("errors", []) == []

transport = read_json(root / "transport/execution.json")
assert transport["exit_code"] == 0
assert sha((root / "prompt.md").read_bytes()) == transport["input_prompt_sha256"]
restoration = read_json(root / "restored/RESTORATION_RECEIPT.json")
assert restoration["status"] == "EXACT_BYTE_AND_COMPLETE_JSON_READBACK"
rows = restoration["restored_files"]
assert len(rows) == 83
byid = {row["id"]: row for row in rows}
assert len(byid) == 83
for row in rows:
    data = inside(root / "restored" / row["path"]).read_bytes()
    assert len(data) == row["bytes"], row["id"]
    assert sha(data) == row["sha256"], row["id"]

def differences(a, b, prefix=""):
    if type(a) != type(b):
        return [{"path": prefix, "original": a, "replayed": b}]
    if isinstance(a, dict):
        assert a.keys() == b.keys(), prefix
        return [d for k in a for d in differences(a[k], b[k], prefix + "/" + k)]
    if isinstance(a, list):
        assert len(a) == len(b), prefix
        return [d for i, (x, y) in enumerate(zip(a, b)) for d in differences(x, y, prefix + "/" + str(i))]
    return [] if a == b else [{"path": prefix, "original": a, "replayed": b}]

replay = read_json(root / "reproduction/REPRODUCTION_RECEIPT.json")
assert len(replay) == 7
successful = 0
actual_diff_paths = []
for item in replay:
    assert item["exit_code"] == item["expected_exit"]
    row = byid[item["id"]]
    src = inside(root / "reproduction" / row["path"]).read_bytes()
    assert sha(src) == row["sha256"] == item["source_sha256"]
    if item["exit_code"] == 0:
        successful += 1
        report_row = byid[item["report_id"]]
        original = inside(root / "restored" / report_row["path"]).read_bytes()
        current = inside(root / "reproduction" / report_row["path"]).read_bytes()
        assert sha(original) == item["raw_original_sha256"]
        assert sha(current) == item["raw_replayed_sha256"]
        diff = differences(json.loads(original), json.loads(current))
        assert diff == item["all_value_differences"]
        assert item["all_mathematical_values_equal"] is True
        actual_diff_paths.extend(d["path"] for d in diff)
    else:
        assert item["id"] == "NATIVE_CODE_new_exact_tests" and item["exit_code"] == 1
        stderr = (root / "reproduction/NATIVE_CODE_new_exact_tests.stderr.log").read_text(encoding="utf-8")
        assert "TypeError" in stderr
assert successful == 6
assert actual_diff_paths == ["/timestamp_utc", "/at_utc"]
library = byid["NATIVE_CODE_quadratic_base"]
assert sha(inside(root / "reproduction" / library["path"]).read_bytes()) == library["sha256"]
required = ["RESULT.md", "STATE_DELTA.json", "DEPENDENCY_GRAPH.mmd"]
assert all((root / p).is_file() for p in required)
receipt = {
    "status": "VERIFICATION_JSON_AND_AUDIT_ARTIFACTS_READBACK_PASSED",
    "run_id": snapshot["run_id"],
    "verification_json_bytes": len(raw),
    "verification_json_sha256": sha(raw),
    "exact_payload_equal": True,
    "statement_checks": 116,
    "reference_checks": 13,
    "critical_errors": 0,
    "gaps": 0,
    "restored_original_files_rechecked": 83,
    "successful_diagnostic_reports_recompared": 6,
    "reproduced_archived_v1_failure": True,
    "all_report_value_differences": actual_diff_paths,
    "unchanged_code_files_rechecked": 8,
    "canonical_state_modified": False,
    "checksum_exclusions": ["CHECKSUMS.sha256", "log.md (live runtime log)"]
}
(root / "FINAL_READBACK.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")
files = sorted((p for p in root.rglob("*") if p.is_file() and p.relative_to(root).as_posix() not in ("CHECKSUMS.sha256", "log.md")), key=lambda p: p.relative_to(root).as_posix())
manifest = "".join(sha(inside(p).read_bytes()) + "  " + p.relative_to(root).as_posix() + "\n" for p in files)
checksum_path = root / "CHECKSUMS.sha256"
checksum_path.write_text(manifest, encoding="utf-8", newline="\n")
for line in checksum_path.read_text(encoding="utf-8").splitlines():
    digest, rel = line.split("  ", 1)
    assert sha(inside(root / rel).read_bytes()) == digest, rel
print(json.dumps({"status": receipt["status"], "verification_sha256": sha(raw), "checksum_files": len(files), "verdict": payload["verdict"]}))

