"""Bind the reader's completed deliveries to one archival receipt; no proof checking."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
SHA = "fac08cec3c2c0035590088790985290ab39dba983382fea487634aebde2918b0"
FACT = "4137c40c3effdb9e"
SOURCE = ROOT / "input" / "public_corpus" / (SHA + ".md")
SUMMARY = OUT / "summaries" / (SHA + ".md")
INTERVALS = [(1, 180), (181, 480), (481, 780), (781, 1080),
             (1081, 1380), (1381, 1680), (1681, 2002)]
EXCERPTS = [
    ("complete_original_statement", 10, 478),
    ("external_factorial_estimate_and_in_file_application", 538, 643),
    ("linked_passive_quotient_and_complete_symmetric_target", 833, 869),
    ("one_path_transfer_inputs_and_exact_initial_binding", 989, 1047),
    ("complete_source_geometry_error_and_cost_conditions", 1172, 1329),
    ("optional_inner_motion_positive_tolerances", 1888, 1919),
    ("source_first_unpaid_arrow_and_scope", 1988, 1999),
]
OPEN_ARROW = (
    "Finite handoff and first ordinary return -> useful relative gain/cost "
    "control of the whole evolving finite-h physical residual by actual real "
    "full-wall responses along the trajectory, with summable full geometry "
    "and positive channels (source lines 1988-1993)."
)


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def rel(path):
    resolved = path.resolve()
    assert resolved.is_relative_to(ROOT.resolve()), str(path)
    return resolved.relative_to(ROOT.resolve()).as_posix()


def dump(path, value):
    rel(path)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8", newline="\n")


def jsonlines(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()]


def load_evidence():
    queue = json.loads((ROOT / "input" / "QUEUE.json").read_text(encoding="utf-8"))
    assert len(queue) == 1 and queue[0]["sha256"] == SHA
    assert queue[0]["fact_id"] == FACT
    data = SOURCE.read_bytes()
    assert len(data) == queue[0]["bytes"] == 106188 and digest(data) == SHA
    lines = data.decode("utf-8").splitlines(keepends=True)
    assert len(lines) == 2002
    assert b"".join(line.encode("utf-8") for line in lines) == data
    delivered = jsonlines(OUT / "DELIVERED_INTERVALS.jsonl")
    assert [(r["start"], r["end"]) for r in delivered] == INTERVALS
    assert all(r["sha256"] == SHA and r["bytes"] == len(data)
               and r["total_lines"] == len(lines)
               and r["delivery_not_reading"] is True for r in delivered)
    assert all(r["eof"] is (i == len(delivered) - 1)
               for i, r in enumerate(delivered))
    events = jsonlines(ROOT / "memory" / "history_001" / "events.jsonl")
    read_records = [e for e in events if e.get("record", {}).get("event") == "source_read_interval"
                    and e["record"].get("batch") == "staged_002"
                    and e["record"].get("fact_id") == FACT]
    assert [tuple(e["record"]["lines"]) for e in read_records] == INTERVALS
    assert all(e["record"]["reader_understood"] is True for e in read_records)
    assert read_records[-1]["record"]["eof"] is True
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line.encode("utf-8")))
    chunks = []
    cursor = 1
    for record in delivered:
        start, end = record["start"], record["end"]
        assert start == cursor
        first, last = offsets[start - 1], offsets[end]
        chunks.append({
            "start_line": start, "end_line": end,
            "byte_start_inclusive": first, "byte_end_exclusive": last,
            "bytes": last - first, "chunk_sha256": digest(data[first:last]),
            "delivered_at": record["at"], "eof": record["eof"],
            "personally_read_and_understood": True,
        })
        cursor = end + 1
    assert cursor == 2003 and offsets[-1] == len(data)
    assert sum(c["bytes"] for c in chunks) == len(data)
    excerpts = []
    for name, start, end in EXCERPTS:
        raw = data[offsets[start - 1]:offsets[end]]
        excerpts.append({"name": name, "start_line": start, "end_line": end,
                         "byte_start_inclusive": offsets[start - 1],
                         "byte_end_exclusive": offsets[end],
                         "sha256": digest(raw), "text": raw.decode("utf-8")})
    return queue[0], data, chunks, read_records, excerpts


def quote(excerpt):
    return ("```text\n" + excerpt["text"]
            + ("" if excerpt["text"].endswith("\n") else "\n") + "```\n")


def validate():
    item, data, chunks, records, excerpts = load_evidence()
    summary = SUMMARY.read_text(encoding="utf-8")
    assert "<!-- EXACT_" not in summary
    assert all(quote(e) in summary for e in excerpts)
    index = json.loads((OUT / "EXCERPT_INDEX.json").read_text(encoding="utf-8"))
    assert index["excerpts"] == [{k: v for k, v in e.items() if k != "text"}
                                for e in excerpts]
    assert json.loads((OUT / "READ_CHUNKS.json").read_text(encoding="utf-8"))["chunks"] == chunks
    assert json.loads((OUT / "NATIVE_MEMORY_READ_EVIDENCE.json").read_text(encoding="utf-8"))["records"] == records
    receipts = jsonlines(OUT / "READ_RECEIPTS.jsonl")
    assert len(receipts) == 1
    receipt = receipts[0]
    assert receipt["sha256"] == SHA and receipt["bytes"] == len(data)
    assert receipt["chunks"] == chunks and receipt["coverage"] == [[1, 2002]]
    assert receipt["summary_sha256"] == digest(SUMMARY.read_bytes())
    assert receipt["eof"] is True and receipt["first_unread_line"] is None
    status = json.loads((OUT / "FINAL_READ_STATUS.json").read_text(encoding="utf-8"))
    assert status["batch_status"] == "BATCH_DONE"
    assert status["terminal_verdict"] == "CHECKPOINT"
    assert status["HISTORY_READ_COVERAGE"] == "IN_PROGRESS"
    assert status["first_unread_line"] is None and status["next_cursor"]["line"] == 2003
    assert status["receipt_sha256"] == digest((OUT / "READ_RECEIPTS.jsonl").read_bytes())
    assert status["summary_sha256"] == digest(SUMMARY.read_bytes())
    assert status["new_native_acceptance"] is False
    assert all((OUT / p).is_file() and (OUT / p).stat().st_size > 0
               for p in ["RESULT.md", "STATE_DELTA.json", "DEPENDENCY_GRAPH.mmd"])
    return {
        "artifact_check": "PASS", "scope": "byte/coverage/artifact consistency only; no proof verification",
        "sha256": SHA, "bytes": len(data), "lines": 2002, "chunks": len(chunks),
        "contiguous_coverage": True, "eof": True, "first_unread_line": None,
        "receipt_count": 1, "verbatim_excerpts_checked": len(excerpts),
        "batch_status": "BATCH_DONE", "terminal_verdict": "CHECKPOINT",
        "HISTORY_READ_COVERAGE": "IN_PROGRESS", "new_native_acceptance": False,
    }


def main():
    if sys.argv[1:] == ["--check"]:
        report = validate()
        entries = (OUT / "CHECKSUMS.sha256").read_text(encoding="utf-8").splitlines()
        for entry in entries:
            expected, filename = entry.split("  ", 1)
            target = ROOT / filename
            rel(target)
            assert digest(target.read_bytes()) == expected, filename
        report["checksum_entries_verified"] = len(entries)
        print(json.dumps(report, ensure_ascii=False))
        return
    assert not sys.argv[1:]
    assert not (OUT / "READ_RECEIPTS.jsonl").exists(), "Receipt already exists; use --check"
    item, data, chunks, records, excerpts = load_evidence()
    summary = SUMMARY.read_text(encoding="utf-8")
    assert summary.count("<!-- EXACT_STATEMENT -->") == 1
    assert summary.count("<!-- EXACT_INTERFACES -->") == 1
    summary = summary.replace("<!-- EXACT_STATEMENT -->", quote(excerpts[0]))
    interfaces = "\n".join(
        f"### {e['name']} — source lines {e['start_line']}–{e['end_line']}\n\n" + quote(e)
        for e in excerpts[1:])
    summary = summary.replace("<!-- EXACT_INTERFACES -->", interfaces)
    SUMMARY.write_text(summary, encoding="utf-8", newline="\n")
    dump(OUT / "EXCERPT_INDEX.json", {"source_sha256": SHA,
         "excerpts": [{k: v for k, v in e.items() if k != "text"} for e in excerpts]})
    dump(OUT / "READ_CHUNKS.json", {"source_sha256": SHA,
         "line_convention": "1-based inclusive", "byte_convention": "0-based half-open UTF-8",
         "chunks": chunks, "total_bytes": len(data), "total_lines": 2002})
    dump(OUT / "NATIVE_MEMORY_READ_EVIDENCE.json", {"problem_id": "history_001",
         "source_channel": "memory/history_001/events.jsonl", "records": records})
    timestamp = datetime.now(timezone.utc).isoformat()
    receipt = {
        "record_type": "PERSONAL_FULL_READ", "at": timestamp,
        "problem_id": "history_001", "batch": "staged_002", "fact_id": FACT,
        "sha256": SHA, "bytes": len(data), "logical_path": item["representative"],
        "staged_path": rel(SOURCE), "classification": "MATH_STATEMENT_PROOF_AND_COST_LEDGER",
        "reader_role": "finite_archive_only_native_rethlas_reader", "RH_MODE": "RETHLAS_ONLY",
        "coverage": [[1, 2002]], "total_lines": 2002, "chunks": chunks,
        "byte_coverage": [[0, len(data)]], "eof": True, "first_unread_line": None,
        "next_line": 2003, "personally_read_and_understood": True,
        "delivery_only": False, "summary_path": rel(SUMMARY),
        "summary_sha256": digest(SUMMARY.read_bytes()),
        "native_memory_evidence": rel(OUT / "NATIVE_MEMORY_READ_EVIDENCE.json"),
        "historical_status_in_file": {
            "fact_graph_identity": True, "body_describes_candidate": True,
            "actual_verifier_return_present": False,
            "N56_N57": "author components internally argued, not accepted predecessor premises",
            "original_N58": "author record",
            "accepted_predecessors_as_named": ["ac6edaca56e3ddfa", "affc6ad13adab66d",
                "be009316fe50f7a8", "9c6765dbbdd8695f", "428d11a65fe08077"],
        },
        "state_identity_scope": {
            "R35": "new joint initial affc member and literal same-root finite handoff",
            "literal_ac6": "profile/outer forward interfaces only; no frozen-state identity",
            "literal_a29": "NOT_ESTABLISHED_IN_THIS_FILE",
            "current_newjoint": "NOT_ESTABLISHED_IN_THIS_FILE",
        },
        "native_verification": "NOT_RUN", "new_native_acceptance": False,
        "batch_status": "BATCH_DONE", "terminal_verdict": "CHECKPOINT",
    }
    (OUT / "READ_RECEIPTS.jsonl").write_text(
        json.dumps(receipt, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    status = {
        "at": timestamp, "problem_id": "history_001", "batch": "staged_002",
        "batch_status": "BATCH_DONE", "terminal_verdict": "CHECKPOINT",
        "RH_MODE": "RETHLAS_ONLY", "role": "archive_only_reader",
        "allowed_history_visibility": "assigned single staged document plus local instructions/infrastructure",
        "requested_model": "gpt-6-astra", "requested_reasoning_effort": "ultra",
        "local_config_pair_confirmed": True, "runtime_model_independently_attested": False,
        "assigned_documents": 1, "completed_documents_this_batch": 1,
        "fact_id": FACT, "source_sha256": SHA, "bytes_read": len(data),
        "coverage": [[1, 2002]], "chunks": len(chunks), "eof": True,
        "first_unread_line": None,
        "next_cursor": {"sha256": SHA, "line": 2003, "byte_offset": len(data), "eof": True},
        "assigned_queue_exhausted": True, "next_document": None, "next_batch_dispatched": False,
        "stop_reason": "finite_single_document_queue_checkpoint",
        "resource_failure": False, "access_blocked": False,
        "HISTORY_READ_COVERAGE": "IN_PROGRESS",
        "global_archive_complete": False,
        "inherited_completed_receipts_elsewhere": 23,
        "inherited_receipts_restarted": False,
        "W1_DEPENDENCIES_READY": "NOT_ADJUDICATED_BY_THIS_READER",
        "W1_DERIVATION_STARTED_BY_THIS_READER": False,
        "W1_REVIEW_STATUS_BY_THIS_READER": "NOT_RUN",
        "native_verification": "NOT_RUN", "Horizon_Lean": "NOT_RUN",
        "new_native_acceptance": False, "claim_promotions": [],
        "first_open_arrow": OPEN_ARROW,
        "first_open_arrow_scope": "source-reported renewal boundary, not a new W1 proof finding",
        "summary_path": rel(SUMMARY), "summary_sha256": digest(SUMMARY.read_bytes()),
        "receipt_path": rel(OUT / "READ_RECEIPTS.jsonl"),
        "receipt_sha256": digest((OUT / "READ_RECEIPTS.jsonl").read_bytes()),
        "instruction_paths_read": ["input/READING_AMENDMENT.md", "input/EXECUTION_CONTRACT.md",
                                   "input/ACTUAL_DISPATCH_STAGED_002.md", "input/QUEUE.json"],
        "operational_notes": [
            "EXECUTION_CONTRACT.md resolved to input/EXECUTION_CONTRACT.md after root-path miss.",
            "Windows python alias returned exit 1; local-config interpreter executed read_staged.py successfully.",
            "Artifact finalizer was repaired to distinguish memory_append event markers from reader records; no source or coverage changed.",
            "No permission request or outside-workspace content read was used.",
        ],
    }
    dump(OUT / "FINAL_READ_STATUS.json", status)
    dump(OUT / "STATE_DELTA.json", {
        "terminal_verdict": "CHECKPOINT", "batch_status": "BATCH_DONE",
        "scope": "non-root archive reading only", "canonical_control_edits": [],
        "source_mutations": [], "claim_promotions": [], "new_native_acceptance": False,
        "new_personal_receipts": [{"fact_id": FACT, "sha256": SHA,
                                  "coverage": [[1, 2002]], "eof": True}],
        "inherited_receipts": "23 retained elsewhere; not reread or recopied",
        "HISTORY_READ_COVERAGE": "IN_PROGRESS", "first_open_arrow": OPEN_ARROW,
        "next_cursor": status["next_cursor"], "next_document": None,
    })
    report = validate()
    dump(OUT / "ARTIFACT_CHECK.json", report)
    (OUT / "FINALIZE_LOG.txt").write_text(json.dumps(report, ensure_ascii=False) + "\n",
                                         encoding="utf-8", newline="\n")
    artifacts = sorted(p for p in OUT.rglob("*") if p.is_file()
                       and p.name != "CHECKSUMS.sha256" and "__pycache__" not in p.parts)
    artifacts.extend([SOURCE, ROOT / "read_staged.py", ROOT / "input" / "QUEUE.json",
                      ROOT / "input" / "READING_AMENDMENT.md",
                      ROOT / "input" / "EXECUTION_CONTRACT.md"])
    manifest = "".join(digest(p.read_bytes()) + "  " + rel(p) + "\n" for p in artifacts)
    (OUT / "CHECKSUMS.sha256").write_text(manifest, encoding="utf-8", newline="\n")
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
