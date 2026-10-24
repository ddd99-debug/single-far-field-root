"""Read back the finished archival artifacts and create/check their manifest."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path(__file__).resolve().parents[2]
O = W / "results" / "staged_002"
SHA = "80d6ae03e5d0ed33ef97d6c447609e5246f2d583b1791d06ee870d7d6c5c1736"

def safe(path):
    path = path.resolve()
    assert path.is_relative_to(W)
    return path

def jread(path):
    return json.loads(safe(path).read_text(encoding="utf-8"))

status = jread(O / "FINAL_READ_STATUS.json")
receipts = [json.loads(s) for s in safe(O / "READ_RECEIPTS.jsonl").read_text(encoding="utf-8").splitlines()]
chunks, full = receipts[:-1], receipts[-1]
assert len(chunks) == 15 and len(receipts) == 16
assert sum(bool(r["counts_as_unique_full_content"]) for r in receipts) == 1
assert full["sha256"] == SHA and full["bytes"] == 156120 and full["total_lines"] == 2491
assert full["eof"] and full["first_unread_cursor"] is None
assert full["actual_read"] and full["status"] == "FULL_READ"
assert status["personal_read"] == full
assert status["coverage"]["first_unread_cursor"] is None
assert status["coverage"]["uncovered_byte_intervals"] == []
assert status["coverage"]["uncovered_line_intervals"] == []
assert status["stop_after_this_source"] and not status["automatic_next_batch"]
assert not status["inheritance"]["global_history_reading_complete"]
assert not status["inheritance"]["root_ledger_modified"]
assert status["terminal_verdict"] == "CHECKPOINT"
summary = safe(O / full["summary_path"]).read_bytes()
assert hashlib.sha256(summary).hexdigest() == full["summary_sha256"]
assert summary.decode("utf-8").endswith("\n")
delta = jread(O / "STATE_DELTA.json")
assert delta["new_unique_full_content_delta"] == 1 and delta["after"]["eof"]
assert delta["first_open_arrow"] == status["first_open_arrow"]
events = [json.loads(s) for s in safe(W / "memory" / "history_001" / "events.jsonl").read_text(encoding="utf-8").splitlines() if s.strip()]
matched = []
for c in chunks:
    matches = [e for e in events if e.get("record", {}).get("type") == "actual_archival_read_chunk"
               and e["record"].get("sha256") == SHA
               and e["record"].get("start_line") == c["start_line"]
               and e["record"].get("end_line") == c["end_line"]
               and e["record"].get("summary") == c["summary"]
               and e["record"].get("actual_read") is True]
    assert matches, "Missing native post-read event"
    matched.append(matches[-1]["timestamp_utc"])
report = {
    "kind": "final_archival_artifact_readback_not_mathematical_audit",
    "receipt_rows": len(receipts),
    "personal_chunk_receipts": len(chunks),
    "unique_full_source_receipts": 1,
    "all_chunk_summaries_found_in_native_memory": True,
    "first_matching_post_read_event": matched[0],
    "last_matching_post_read_event": matched[-1],
    "source_sha256": SHA,
    "coverage_bytes_half_open": [0, 156120],
    "coverage_lines_inclusive": [1, 2491],
    "eof": True,
    "first_unread_cursor": None,
    "summary_sha256_matches": True,
    "status_receipt_delta_consistent": True,
    "root_ledger_unchanged_by_this_lane": True,
    "generated_at": datetime.now(timezone.utc).isoformat()
}
safe(O / "FINAL_ARTIFACT_CHECK.json").write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
bindings = [
    W / "input" / "EVIDENCE_AND_READING.md",
    W / "input" / "EXECUTION_CONTRACT.md",
    W / "input" / "QUEUE.json",
    W / "input" / "SOURCE_LOCK.json",
    W / "input" / "public_corpus" / (SHA + ".md"),
    W / "read_staged.py",
    W / ".codex" / "config.toml"
]
files = [safe(p) for p in O.rglob("*") if p.is_file() and p.name != "CHECKSUMS.sha256"]
files += [safe(p) for p in bindings]
files = sorted(set(files), key=lambda p: p.relative_to(W).as_posix())
manifest = [
    hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.relative_to(W).as_posix()
    for p in files
]
safe(O / "CHECKSUMS.sha256").write_text("\n".join(manifest)+"\n", encoding="utf-8")
for line in safe(O / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines():
    digest, rel = line.split("  ", 1)
    assert hashlib.sha256(safe(W / rel).read_bytes()).hexdigest() == digest
print(json.dumps({"artifacts_checked": report, "checksum_entries_verified": len(manifest)}, ensure_ascii=False))
print("Chunk coverage: line_start line_end byte_start byte_end_exclusive bytes eof")
for c in chunks:
    print(c["start_line"], c["end_line"], c["byte_start"], c["byte_end_exclusive"], c["chunk_byte_count"], c["eof"])
