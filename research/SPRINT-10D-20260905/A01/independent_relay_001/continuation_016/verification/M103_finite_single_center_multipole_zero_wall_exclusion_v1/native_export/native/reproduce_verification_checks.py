"""Read-only reproducibility checks for this scoped proof audit; no mathematical solver."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
sha = lambda data: hashlib.sha256(data).hexdigest()
audit = json.loads((root / "source_binding_audit.json").read_bytes())
raw = (root / "prompt.md").read_bytes()
assert len(raw) == audit["input"]["bytes"]
assert sha(raw) == audit["input"]["sha256"]
normalized = raw.replace(b"\r\n", b"\n")
assert sha(normalized) == audit["normalized_input"]["sha256"]
bindings = json.loads((root / "source_binding_recovered_lf/SOURCE_BINDINGS.json").read_bytes())
rows = {r["id"]: r for r in audit["source_rows"]}
for item in bindings["files"]:
    path = root / "source_binding_recovered_lf" / Path(item["snapshot_relative"]).name
    data = path.read_bytes()
    assert len(data) == item["bytes"] and sha(data) == item["sha256"], item["id"]
    start, end = rows[item["id"]]["normalized_packet_span"]
    assert normalized[start:end] == data, item["id"]
assert not audit["consistency_failures"]
assembly = json.loads((root / "source_assembly_audit.json").read_bytes())
raw_end = normalized_end = 0
for span in assembly["assembly_spans"]:
    a, b = span["raw_span"]
    c, d = span["normalized_span"]
    assert a == raw_end and c == normalized_end
    assert sha(raw[a:b]) == span["raw_sha256"]
    assert sha(normalized[c:d]) == span["normalized_sha256"]
    raw_end, normalized_end = b, d
assert raw_end == len(raw) and normalized_end == len(normalized)
assert assembly["all_path_and_structural_checks_pass"]
assert assembly["every_parsed_json_field_and_array_item_classified"]
assert len(assembly["json_field_classifications"]) == assembly["json_field_occurrence_count"]
payload = json.loads((root / "verification.json").read_bytes())
assert set(payload) == {"verification_report", "verdict", "repair_hints"}
report = payload["verification_report"]
assert set(report) == {"summary", "critical_errors", "gaps"}
assert isinstance(report["summary"], str) and report["summary"]
errors = []
gaps = []
for channel in ("statement_checks", "reference_checks"):
    for line in (root / "memory_snapshot" / (channel + ".jsonl")).read_text(encoding="utf8").splitlines():
        entry = json.loads(line)
        record = entry["record"]
        errors.extend(record.get("critical_errors", []))
        gaps.extend(record.get("gaps", []))
assert report["critical_errors"] == errors
assert report["gaps"] == gaps
assert payload["verdict"] == ("correct" if not errors and not gaps else "wrong")
assert (payload["repair_hints"] == "") == (payload["verdict"] == "correct")
checked = 0
for line in (root / "CHECKSUMS.sha256").read_text(encoding="utf8").splitlines():
    digest, rel = line.split("  ", 1)
    path = (root / rel).resolve()
    assert path.is_relative_to(root)
    assert sha(path.read_bytes()) == digest, rel
    checked += 1
print(json.dumps({"status": "all_read_only_checks_pass", "sources": len(bindings["files"]),
                  "artifacts_hashed": checked, "mathematical_errors": len(errors),
                  "mathematical_gaps": len(gaps), "verdict": payload["verdict"]}, indent=2))
