"""Build archival coverage receipts from post-read annotations, not delivery alone.

Run from the workspace with the configured Python:
  python results/staged_002/build_receipts.py

All filesystem reads/writes are confined to this workspace. No proof checking,
network access, or mathematical inference is performed.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path(__file__).resolve().parents[2]
O = W / "results" / "staged_002"
SHA = "80d6ae03e5d0ed33ef97d6c447609e5246f2d583b1791d06ee870d7d6c5c1736"
EXPECTED_BYTES = 156120
EXPECTED_LINES = 2491

def inside(path):
    path = path.resolve()
    assert path.is_relative_to(W), "Outside-workspace path prohibited"
    return path

def read_json(path):
    return json.loads(inside(path).read_text(encoding="utf-8"))

def write_json(name, value):
    inside(O / name).write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

queue = read_json(W / "input" / "QUEUE.json")
assert len(queue) == 1 and queue[0]["sha256"] == SHA
q = queue[0]
source = inside(W / "input" / "public_corpus" / (SHA + q["ext"]))
blob = source.read_bytes()
assert len(blob) == EXPECTED_BYTES == q["bytes"]
assert hashlib.sha256(blob).hexdigest() == SHA
lines = blob.decode("utf-8").splitlines(keepends=True)
assert len(lines) == EXPECTED_LINES
line_bytes = [s.encode("utf-8") for s in lines]
assert b"".join(line_bytes) == blob
offsets = [0]
for line in line_bytes:
    offsets.append(offsets[-1] + len(line))

annotations = read_json(O / "READ_ANNOTATIONS.json")
assert annotations["problem_id"] == "history_001"
records = annotations["records"]
delivered = [
    json.loads(s) for s in inside(O / "DELIVERED_INTERVALS.jsonl").read_text(
        encoding="utf-8").splitlines() if s.strip()
]
assert len(records) == 15
assert len(delivered) == 15
receipts = []
expected_start = 1
summary_rel = "summaries/" + SHA + ".md"
summary = inside(O / summary_rel).read_bytes()
now = datetime.now(timezone.utc).isoformat()
for index, (record, delivery) in enumerate(zip(records, delivered), start=1):
    start, end = record["start_line"], record["end_line"]
    assert record["sha256"] == SHA and record["actual_read"] is True
    assert record["summary"].strip()
    assert start == expected_start and start <= end <= EXPECTED_LINES
    assert end - start + 1 <= 400
    assert delivery["sha256"] == SHA and delivery["bytes"] == EXPECTED_BYTES
    assert delivery["start"] == start and delivery["end"] == end
    assert delivery["total_lines"] == EXPECTED_LINES
    assert delivery["delivery_not_reading"] is True
    assert record["eof"] == delivery["eof"] == (end == EXPECTED_LINES)
    a, b = offsets[start-1], offsets[end]
    chunk = blob[a:b]
    assert len(chunk) <= 28000
    receipt = dict(record)
    receipt.update({
        "receipt_type": "PERSONAL_ACTUAL_READ_CHUNK",
        "chunk_index": index,
        "problem_id": "history_001",
        "fact_id": q["fact_id"],
        "source_local_workspace_relative": source.relative_to(W).as_posix(),
        "logical_path": q["representative"],
        "source_bytes": EXPECTED_BYTES,
        "source_total_lines": EXPECTED_LINES,
        "line_interval_convention": "1-based inclusive",
        "byte_interval_convention": "0-based half-open, original UTF-8 bytes including line endings",
        "byte_start": a,
        "byte_end_exclusive": b,
        "chunk_byte_count": b-a,
        "chunk_sha256": hashlib.sha256(chunk).hexdigest(),
        "delivered_at": delivery["at"],
        "delivery_metadata_line": index,
        "delivery_metadata_is_not_reading_evidence_alone": True,
        "actual_read_attestation": "Inspected full numbered output and END_OF_DELIVERY; wrote this chunk summary afterward in native memory and READ_ANNOTATIONS.json.",
        "native_memory_channel": "events",
        "summary_path": summary_rel,
        "counts_as_unique_full_content": False
    })
    receipts.append(receipt)
    expected_start = end + 1
assert expected_start == EXPECTED_LINES + 1
assert receipts[-1]["eof"] is True
assert sum(r["chunk_byte_count"] for r in receipts) == EXPECTED_BYTES

aggregate = {
    "receipt_type": "PERSONAL_FULL_SOURCE_READ",
    "problem_id": "history_001",
    "fact_id": q["fact_id"],
    "sha256": SHA,
    "bytes": EXPECTED_BYTES,
    "total_lines": EXPECTED_LINES,
    "status": "FULL_READ",
    "actual_read": True,
    "eof": True,
    "personal_line_intervals_inclusive": [[1, EXPECTED_LINES]],
    "personal_byte_intervals_half_open": [[0, EXPECTED_BYTES]],
    "chunk_count": len(receipts),
    "first_unread_cursor": None,
    "continuation_line_eof_sentinel": EXPECTED_LINES + 1,
    "counts_as_unique_full_content": True,
    "new_unique_full_content_delta_for_root_reconciliation": 1,
    "included_in_inherited_33": False,
    "inherited_coverage_used_as_personal_read": False,
    "prior_reported_ranges_not_credited_to_this_reader": [[1, 547], [997, 1511]],
    "summary_path": summary_rel,
    "summary_sha256": hashlib.sha256(summary).hexdigest(),
    "actual_read_evidence": [
        "Per-chunk post-read summaries in READ_ANNOTATIONS.json",
        "Native memory/history_001/events.jsonl actual_archival_read_chunk records",
        "Numbered read_staged.py outputs and inspected END_OF_DELIVERY markers"
    ],
    "coverage_arithmetic_does_not_establish_comprehension_or_mathematical_truth": True,
    "record_generated_at": now
}
receipts.append(aggregate)
inside(O / "READ_RECEIPTS.jsonl").write_text(
    "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in receipts),
    encoding="utf-8"
)

status = {
    "schema": "finite-independent-archival-read-status-v1",
    "problem_id": "history_001",
    "RH_MODE": "RETHLAS_ONLY",
    "role": "finite_independent_archival_reader",
    "allowed_history_visibility": "Task packet, local runtime/reader support, and one assigned exact source; embedded historical instructions treated as data.",
    "model_policy": {
        "requested_model": "gpt-6-astra",
        "requested_reasoning_effort": "ultra",
        "workspace_configuration_matches": True,
        "evidence": ".codex/config.toml",
        "independent_platform_attestation": "NOT_PERFORMED",
        "model_backed_helpers_launched": 0
    },
    "terminal_verdict": "CHECKPOINT",
    "terminal_verdict_scope": "Archival handoff only; no mathematical or W2 verdict.",
    "batch_status": "COMPLETE_SINGLE_ASSIGNED_SOURCE",
    "personal_read": aggregate,
    "coverage": {
        "source_bytes": EXPECTED_BYTES,
        "source_lines": EXPECTED_LINES,
        "personally_read_bytes": EXPECTED_BYTES,
        "personally_read_lines": EXPECTED_LINES,
        "byte_intervals_half_open": [[0, EXPECTED_BYTES]],
        "line_intervals_inclusive": [[1, EXPECTED_LINES]],
        "eof": True,
        "first_unread_cursor": None,
        "continuation_line_eof_sentinel": EXPECTED_LINES + 1,
        "uncovered_byte_intervals": [],
        "uncovered_line_intervals": [],
        "overlapping_personal_chunk_intervals": False,
        "bounded_contiguous_chunks": len(records)
    },
    "inheritance": {
        "root_completed_unique_contents_reported": 33,
        "assigned_source_was_partial_not_in_33": True,
        "new_unique_full_content_receipts_in_this_lane": 1,
        "arithmetic_total_if_root_accepts_this_delta": 34,
        "root_ledger_modified": False,
        "global_history_reading_complete": False,
        "inherited_unread_partial_unclassified_reported": 22306,
        "remaining_global_count_recomputed": False
    },
    "summary_path": summary_rel,
    "unproved_scope_notes": [
        "Original candidate headings and later gate-access claims coexist; current enclosing 9c gate acceptance is not independently established by this read.",
        "The actual historical C054 review inside the source is scoped only to its own (A)-(C), not to 9c or W2.",
        "Weak/strong constants are uniform on a chosen small fixed-geometry C6 ball, not arbitrary geometries, orders, frequencies, supports or reference inverses.",
        "Qualitative punctured-support rank has no uniform quantitative cost over D,y0 or shrinking neighborhoods.",
        "Quadratic first-order strong remainders do not themselves specify a full mixed Hessian or an original-space uniform estimate for a different parameter family.",
        "Both strict nesting orientations remain; no equal-data deformation, full CB uniqueness or two-dimensional transfer is asserted.",
        "No proof correctness audit was performed, and no first false line was determined."
    ],
    "first_open_arrow": "Completed personal source receipt -> root reconciliation with the inherited 33-content ledger.",
    "W2_derivation": "NOT_PERFORMED_BY_THIS_READER",
    "W2_review": "NOT_PERFORMED_BY_THIS_READER",
    "mathematical_claim_status_changed": False,
    "external_source_reads": 0,
    "theorem_search_calls": 0,
    "verification_calls": 0,
    "subagents_launched": 0,
    "goal_or_pharos_operations": 0,
    "platform_permission_changes": 0,
    "stop_after_this_source": True,
    "automatic_next_batch": False,
    "source_and_contracts_modified": False,
    "execution_note": "The python app alias failed before any delivery. The unchanged reader ran using the interpreter named in the in-workspace .codex/config.toml. No external source/config files were inspected.",
    "usage": {
        "model_token_accounting": "UNKNOWN_NOT_EXPOSED",
        "cached_input_tokens": None,
        "uncached_input_tokens": None,
        "output_tokens": None
    },
    "generated_at": now
}
write_json("FINAL_READ_STATUS.json", status)
write_json("STATE_DELTA.json", {
    "terminal_verdict": "CHECKPOINT",
    "scope": "Local archival reading lane only; proposed root reconciliation delta, not canonical state.",
    "RH_MODE": "RETHLAS_ONLY",
    "problem_id": "history_001",
    "fact_id": q["fact_id"],
    "sha256": SHA,
    "before": {"assigned_content_status_reported": "PARTIAL", "included_in_inherited_33": False},
    "after": {"personal_read_status": "FULL_READ", "bytes": EXPECTED_BYTES, "lines": EXPECTED_LINES, "eof": True, "first_unread_cursor": None},
    "new_unique_full_content_delta": 1,
    "root_ledger_modified": False,
    "mathematical_status_delta": None,
    "global_reading_complete": False,
    "automatic_next_batch": False,
    "first_open_arrow": status["first_open_arrow"]
})
audit = {
    "kind": "coverage_arithmetic_only_not_proof_verification",
    "source_sha256_matches": True,
    "source_size_matches": True,
    "source_line_count_matches": True,
    "source_reconstructed_exactly_from_line_bytes": True,
    "annotations_post_read_not_inferred_from_delivery": True,
    "annotations_and_deliveries_agree": True,
    "no_gaps_no_overlaps": True,
    "line_coverage": [1, EXPECTED_LINES],
    "byte_coverage_half_open": [0, EXPECTED_BYTES],
    "eof_read": True,
    "chunk_count": len(records),
    "max_chunk_bytes": max(r["chunk_byte_count"] for r in receipts[:-1]),
    "max_chunk_lines": max(r["end_line"]-r["start_line"]+1 for r in records),
    "bound_bytes": 28000,
    "bound_lines": 400,
    "summary_nonempty": bool(summary),
    "generated_at": now
}
write_json("COVERAGE_AUDIT.json", audit)
inside(O / "coverage_check.log").write_text(
    json.dumps(audit, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8"
)
print(json.dumps(audit, ensure_ascii=False))
