"""Read-only content/provenance checks; writes only this audit's evidence JSON.

Does not run a verifier, finalizer, certificate, Git command or network request.
Does not perform the separate full preservation/staged-byte/CI checks.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

audit = Path(__file__).resolve().parent
c = audit.parent
relay = c.parent
files = set()

def track(path):
    path = Path(path)
    files.add(path)
    return path

def read(path):
    return track(path).read_text(encoding="utf-8-sig")

def data(path):
    return json.loads(read(path))

def digest(path):
    return hashlib.sha256(track(path).read_bytes()).hexdigest()

def norm(value):
    return value.replace("\r\n", "\n").replace("\r", "\n").strip()

ledger = data(c / "runtime/COMPLETED_NATIVE_RUNS.json")
manifest = data(c / "RUN_MANIFEST.json")
state = data(c / "STATE_DELTA.json")
manifest_runs = {r["candidate"]: r for r in manifest["native_verifier_runs"]}
assert len(ledger) == len(manifest_runs) == 12
accepted = [r for r in ledger if r["verdict"] == "correct"
            and r["critical_errors"] == r["gaps"] == 0]
rejected = [r for r in ledger if r not in accepted]
assert len(accepted) == 10
assert {r["candidate"] for r in rejected} == {
    "M25_physical_radiation_range_v2", "M26_three_center_first_jet_v1"}
assert manifest["new_correct_submissions"] == 10
assert manifest["new_rejected_submissions"] == 2
assert set(state["accepted_scoped_claims"]) == {r["candidate"] for r in accepted}
assert manifest["original_goal"] == state["original_goal"] == "UNRESOLVED"
assert not state["new_full_original_proof"] and not state["new_exact_original_pair"]

request_dirs = {p.parent.name for p in (c / "verification").glob("*/request.json")}
assert request_dirs == {r["candidate"] for r in ledger}
request_checks = []
for r in ledger:
    directory = c / "verification" / r["candidate"]
    request_path = directory / "request.json"
    request = data(request_path)
    request_hash = digest(request_path)
    assert request_hash == r["request_sha256"], r["candidate"]
    assert norm(request["statement"]) == norm(read(directory / "statement.md"))
    assert norm(request["proof"]) == norm(read(directory / "proof.md"))
    response_path = directory / "response.raw.json"
    if not response_path.exists():
        response_path = directory / "response.extracted.json"
    response = data(response_path)
    report = response["verification_report"]
    assert response["verdict"] == r["verdict"]
    assert len(report["critical_errors"]) == r["critical_errors"]
    assert len(report["gaps"]) == r["gaps"]
    transport_path = directory / "TRANSPORT.json"
    if transport_path.exists():
        assert data(transport_path)["state"] == "FINISHED"
        transport_state = "FINISHED"
    else:
        assert r["candidate"] in {"N_finite_envelopes_v1", "N_global_structure_v2"}
        data(directory / "response.mcp.raw.json")
        if (directory / "native_meta.json").exists():
            data(directory / "native_meta.json")
        transport_state = "Completed MCP response retained; no HTTP TRANSPORT artifact"
    native_binding = data(directory / "NATIVE_RUN_BINDING.json")
    assert digest(directory / "NATIVE_PROMPT.md") == r["native_prompt_sha256"]
    assert digest(directory / "verification.json") == r["native_verdict_sha256"]
    for key, value in r.items():
        assert manifest_runs[r["candidate"]][key] == value, (r["candidate"], key)
    for key in ("run_id", "request_sha256", "verdict", "critical_errors", "gaps"):
        assert native_binding[key] == r[key], (r["candidate"], key)
    if r in rejected:
        assert "accepted_scope" not in manifest_runs[r["candidate"]]
    request_checks.append({
        "candidate": r["candidate"], "run_id": r["run_id"],
        "request_sha256": request_hash, "verdict": r["verdict"],
        "critical_errors": r["critical_errors"], "gaps": r["gaps"],
        "request_matches_saved_statement_and_proof_after_newline_normalization": True,
        "response_matches_ledger": True, "transport_evidence": transport_state,
        "native_prompt_and_verdict_file_hashes_match_ledger": True,
    })

m31 = c / "verification/M31_finite_complex_point_jets_v1"
transport = data(m31 / "TRANSPORT.json")
assert transport["request_sha256"] == "4bff18203ae1869994c92ba1ee5c548bc775b1866ab5bc618caf565897759048"
assert digest(relay / transport["author_source"]) == transport["author_source_sha256"]
assert digest(m31 / "response.raw.json") == transport["response_sha256"]
read(m31 / "native_RESULT.md")
read(c / "ROOT_ACCEPTANCE.md")
read(c / "finite_complex_sources/STATEMENT.md")
computation = m31 / "computation"
reproduction = data(computation / "reproduction.json")
read(computation / "REPRODUCTION.md")
data(computation / "comparison_details.json")
data(computation / "comparison_details_v2.json")
comparisons = []
for case in reproduction["cases"]:
    assert case["exit_code"] == 0 and case["stderr_bytes"] == 0
    actual_path = computation / case["generated_output"]
    expected_path = computation / case["expected_output"].replace("\\", "/")
    actual = track(actual_path).read_bytes()
    expected = track(expected_path).read_bytes()
    assert expected == actual + b"\r\n"
    assert digest(computation / case["program"]) == case["source_sha256"]
    assert digest(computation / case["stdout_path"]) == case["stdout_sha256"]
    assert digest(computation / case["stderr_path"]) == case["stderr_sha256"]
    assert track(computation / case["stdout_path"]).read_bytes() == actual
    assert digest(actual_path) == case["generated_output_sha256"]
    assert digest(expected_path) == case["expected_output_sha256"]
    comparisons.append({
        "program": case["program"], "recorded_program_exit_code": 0,
        "actual_bytes": len(actual), "expected_bytes": len(expected),
        "expected_is_actual_plus_exactly_one_crlf": True,
        "auditor_reran_program": False,
    })

usage = data(c / "runtime/USAGE_BOUNDARY.json")
assert usage["current_weekly_used_percent"] == 22
assert usage["current_available_reset_cards"] == 1
assert not usage["reset_tool_called_by_this_task"]
assert manifest["account_usage"] == usage
assert manifest["formalization"]["theorem_build"] == "NOT_RUN"
assert manifest["formalization"]["axiom_audit"] == "NOT_RUN"

doc_paths = [c / name for name in (
    "RESULT.md", "RESUME.md", "VERIFICATION_INDEX.md", "ISSUE_REPORT.md")]
doc_paths += [relay / "RESULT.md", relay / "RESUME.md", relay / "PR_BODY.md"]
links = []
placeholders = []
for path in doc_paths:
    content = read(path)
    for token in ("COMPLETE_NATIVE_COUNT", "ACCEPTED_COUNT", "REJECTED_COUNT"):
        assert token not in content, (path.name, token)
    if "CURRENT_COMMIT_SHA" in content:
        placeholders.append(str(path.relative_to(relay)).replace("\\", "/"))
    for target in re.findall(r"\]\(([^)]+)\)", content):
        if target.startswith(("https://", "http://", "#")):
            continue
        target = target.split("#", 1)[0]
        resolved = path.parent / target
        assert resolved.exists(), (path, target)
        links.append({
            "source": str(path.relative_to(relay)).replace("\\", "/"),
            "target": target, "exists": True})

for path in (relay / ".runtime/prepare_final_texts_c005.py",
             relay / ".runtime/finalize_c005.py"):
    read(path)
track(Path(__file__))
evidence = {
    "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "audit_kind": "Bounded publication content and saved-byte consistency",
    "content_checks": "PASS_WITH_MECHANICAL_PUBLICATION_GATES_PENDING",
    "original_goal": "UNRESOLVED",
    "completed_requests": 12, "correct_zero_error_zero_gap": 10, "wrong_preserved": 2,
    "request_checks": request_checks, "m31_output_checks": comparisons,
    "m31_driver_exit_1": "Recorded in native_RESULT.md and computation/REPRODUCTION.md; not rerun",
    "account_record": {"weekly_used_percent": 22, "available_reset_cards": 1,
                       "reset_tool_called_by_this_task": False},
    "relative_links_checked": links,
    "commit_placeholders_pending": placeholders,
    "full_931_file_preservation_check": "NOT_PERFORMED_BY_THIS_AUDIT",
    "git_staged_bytes": "NOT_CHECKED", "ci": "NOT_CHECKED", "publication": "NOT_PERFORMED",
    "hashed_inputs": [
        {"path_relative_to_relay": str(p.relative_to(relay)).replace("\\", "/"),
         "bytes": p.stat().st_size,
         "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
        for p in sorted(files, key=lambda p: str(p))
    ],
}
(audit / "FINAL_AUDIT_EVIDENCE.json").write_text(
    json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "content_checks": evidence["content_checks"],
    "completed_requests": 12, "correct": 10, "wrong": 2,
    "m31_output_checks": comparisons,
    "hash_bound_inputs": len(evidence["hashed_inputs"]),
    "relative_links": len(links),
    "pending_commit_placeholders": placeholders,
}, ensure_ascii=False))
