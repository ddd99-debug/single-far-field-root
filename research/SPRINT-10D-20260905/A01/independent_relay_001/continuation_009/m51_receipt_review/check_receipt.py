"""Read-only M51 request/report binding and artifact comparison; no verification replay."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path(__file__).resolve().parent
RELAY = OUT.parent.parent
RUN_ID = "20260908T235125Z_4fa7530484c6"
NATIVE = RELAY / ".runtime/verification/results" / RUN_ID
PUBLIC = RELAY / "continuation_009/verification/M51_distribution_jets_and_local_Herglotz_escape"
assert OUT.name == "m51_receipt_review" and OUT.parent.name == "continuation_009"

def sh(b):
    return hashlib.sha256(b).hexdigest()

def txt(p):
    return p.read_text(encoding="utf-8-sig")

def norm(s):
    return s.replace("\r\n", "\n").replace("\r", "\n").rstrip() + "\n"

def info(p, role):
    b = p.read_bytes()
    return {"path": p.relative_to(RELAY).as_posix(), "bytes": len(b), "sha256": sh(b), "role": role}

def save(name, obj):
    p = OUT / name
    assert p.resolve().is_relative_to(OUT)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

req = json.loads(txt(PUBLIC / "request.json"))
transport = json.loads(txt(PUBLIC / "TRANSPORT.json"))
response = json.loads(txt(PUBLIC / "response.raw.json"))
verification = json.loads(txt(NATIVE / "verification.json"))
prompt = txt(NATIVE / "prompt.md")
statement = txt(PUBLIC / "statement.md")
proof = txt(PUBLIC / "proof.md")
checks = {
    "request_hash_matches_transport": sh((PUBLIC / "request.json").read_bytes()) == transport["request_sha256"],
    "response_hash_matches_transport": sh((PUBLIC / "response.raw.json").read_bytes()) == transport["response_sha256"],
    "transport_finished": transport["state"] == "FINISHED",
    "request_has_exact_statement_proof_fields": set(req) == {"statement", "proof"},
    "saved_statement_equals_request_after_file_newline_decode": statement == req["statement"],
    "saved_proof_equals_request_after_file_newline_decode": proof == req["proof"],
    "response_equals_native_verification_object": response == verification,
    "native_correct_zero_errors_zero_gaps": verification["verdict"] == "correct"
        and verification["verification_report"]["critical_errors"] == []
        and verification["verification_report"]["gaps"] == [],
    "original_goal_not_completed": transport["original_goal_completed"] is False,
}
author_path = RELAY / transport["author_source"]
statement_path = RELAY / transport["statement_source"]
checks["actual_author_hash_matches"] = sh(author_path.read_bytes()) == transport["author_source_sha256"]
checks["actual_statement_hash_matches"] = sh(statement_path.read_bytes()) == transport["statement_source_sha256"]
checks["statement_is_exact_final_author_text"] = statement == txt(statement_path)
checks["proof_starts_with_complete_final_author_text"] = proof.startswith(txt(author_path).rstrip())

appended = []
for a in transport["appended_files"]:
    p = RELAY / a["path"]
    text = txt(p)
    row = {
        **a,
        "actual_hash_matches": sh(p.read_bytes()) == a["sha256"],
        "entire_content_present_in_request_proof": text.rstrip() in proof,
    }
    appended.append(row)
checks["all_complete_appended_sources_present_and_hash_matched"] = all(
    r["actual_hash_matches"] and r["entire_content_present_in_request_proof"] for r in appended
)

checks["native_prompt_exact_statement_inclusion"] = req["statement"] in prompt
checks["native_prompt_exact_proof_inclusion"] = req["proof"] in prompt
checks["native_prompt_run_id"] = prompt.startswith("Run_id: " + RUN_ID + ". Statement: ")
statement_pos = prompt.find(req["statement"])
proof_pos = prompt.find(req["proof"])
prompt_parts = {
    "prefix": prompt[:statement_pos] if statement_pos >= 0 else None,
    "statement_to_proof_separator": prompt[statement_pos + len(req["statement"]):proof_pos]
        if statement_pos >= 0 and proof_pos >= 0 else None,
    "suffix": prompt[proof_pos + len(req["proof"]):] if proof_pos >= 0 else None,
}

def extract(name, fence):
    marker = "# Complete accompanying file: " + name
    start = prompt.index(marker)
    start = prompt.index("```" + fence, start) + len("```" + fence)
    end = prompt.index("\n```", start)
    return prompt[start:end].lstrip("\n").rstrip() + "\n"

native_source = (NATIVE / "algebra/certify_complex_dipole.py").read_bytes()
author_source = (RELAY / "continuation_006/shape_incidence_continuation/certify_complex_dipole.py").read_bytes()
source_from_prompt = extract("certify_complex_dipole.py", "python")
native_cert = json.loads(txt(NATIVE / "algebra/certificate_replay.json"))
prompt_cert = json.loads(extract("complex_dipole_certificate.json", "text"))
prompt_replay = json.loads(extract("CERTIFICATE_REPLAY.certificate.json", "text"))
author_cert_path = RELAY / "continuation_006/shape_incidence_continuation/complex_dipole_certificate.json"
author_cert = json.loads(txt(author_cert_path))
checks["native_executed_source_raw_equals_author_source"] = native_source == author_source
checks["native_executed_source_normalized_equals_prompt_source"] = norm(native_source.decode("utf-8-sig")) == norm(source_from_prompt)
checks["all_complete_certificate_json_objects_match"] = native_cert == prompt_cert == prompt_replay == author_cert
checks["all_128_inverse_rows_match"] = all(
    len(native_cert["blocks"][b]["inverse_row_sum_enclosures"]) == 64
    and native_cert["blocks"][b]["inverse_row_sum_enclosures"] == prompt_cert["blocks"][b]["inverse_row_sum_enclosures"]
    for b in (0, 1)
)
checks["all_four_rational_endpoints_match"] = all(
    native_cert[root][side] == prompt_cert[root][side]
    for root in ("root_a", "root_b") for side in ("left", "right")
)
old_compare = json.loads(txt(NATIVE / "algebra/replay_comparison.transcription_v1.json"))
new_compare = json.loads(txt(NATIVE / "algebra/replay_comparison.json"))
old_bad = [r for r in old_compare["checks"] if not r["equal"]]
checks["one_preserved_verifier_transcription_mismatch_only"] = (
    old_compare["status"] == "MISMATCH" and len(old_bad) == 1
    and old_bad[0]["location"] == "blocks[0].rows[2]"
    and old_bad[0]["actual"] == native_cert["blocks"][0]["inverse_row_sum_enclosures"][2]
    and old_bad[0]["supplied"] != prompt_cert["blocks"][0]["inverse_row_sum_enclosures"][2]
)
checks["corrected_representatives_all_match"] = new_compare["status"] == "MATCH" and all(r["equal"] for r in new_compare["checks"])

audits = {
    "main": json.loads(txt(NATIVE / "AUDIT_RECORDS.json")),
    "algebra": json.loads(txt(NATIVE / "algebra/algebra_audit.json")),
    "physical": json.loads(txt(NATIVE / "physical/physical_audit.json")),
}
summaries = {}
for name, a in audits.items():
    rows = a["statement_checks"]
    summaries[name] = {
        "statement_check_count": len(rows),
        "all_statement_rows_have_empty_error_gap_arrays": all(
            not r.get("critical_errors") and not r.get("gaps") for r in rows
        ),
        "historical_pending_rows": [{"index": i, "location": r["location"], "status": r.get("status"), "root_review": r.get("root_review")}
            for i, r in enumerate(rows) if "pending" in r.get("status", "") or "conditional" in r.get("status", "")],
    }

paths = [
    (PUBLIC / f, "actual public request or transport artifact")
    for f in ("statement.md", "proof.md", "request.json", "response.raw.json", "TRANSPORT.json")
]
native_names = [
    "prompt.md", "RESULT.md", "verification.json", "AUDIT_RECORDS.json", "STATE_DELTA.json",
    "algebra/RESULT.md", "algebra/algebra_audit.json", "physical/physical_audit.json",
    "algebra/certify_complex_dipole.py", "algebra/certificate_replay.json", "algebra/certificate_replay.log",
    "algebra/full_replay_comparison.json", "algebra/full_replay_comparison.log", "algebra/compare_full_supplied_certificate.py",
    "algebra/replay_comparison.json", "algebra/replay_comparison.transcription_v1.json",
    "algebra/supplied_certificate_representatives.transcription_v1.json",
]
paths += [(NATIVE / f, "actual native artifact; read/bound, not rerun") for f in native_names]
paths += [(author_path, "frozen mathematical author source"), (statement_path, "frozen mathematical author statement")]
paths += [(RELAY / a["path"], "complete appended carrying source") for a in transport["appended_files"]]
binding = [info(p, role) for p, role in paths]
save("RECEIPT_BINDING.json", {
    "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    "run_id": RUN_ID,
    "transport_state": transport["state"],
    "endpoint": transport["endpoint"],
    "model_banner": [transport["model"], transport["reasoning_effort"]],
    "effective_backend_identity": "UNVERIFIED; banner only",
    "controller_handle": 23847,
    "handle_consumption": "Root reports actual exit 0 consumed; this reviewer did not control or re-poll the process",
    "checks": checks,
    "all_checks_true": all(checks.values()),
    "native_prompt_wrapper": prompt_parts,
    "complete_appended_sources": appended,
    "audit_summaries": summaries,
    "artifacts": binding,
    "new_verification_or_numerical_replay": "NOT_RUN",
    "native_logs_or_memory_or_PDF_exports": "NONE; hash binding and review only",
})
print(json.dumps({"all_checks_true": all(checks.values()), "checks": checks, "prompt_wrapper": prompt_parts, "audit_summaries": summaries}, ensure_ascii=False, indent=2))
