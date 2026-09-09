"""Read/hash/parse existing M56 receipts. Never executes mathematical certificates."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re

HERE = Path(__file__).resolve().parent
RELAY = HERE.parent.parent
RID = "20260909T002735Z_cc09b51f4648"
V = RELAY / ".runtime/verification"
RUN, MEM = V / "results" / RID, V / "memory" / RID
RESUME = V / "resumes" / RID / "attempt_01"
PUB = RELAY / "continuation_009/verification/M56_analytic_annular_realization_of_actual_tangent"

def raw(p): return p.read_bytes()
def txt(p): return p.read_text(encoding="utf-8-sig")
def js(p): return json.loads(txt(p))
def sha(p): return hashlib.sha256(raw(p)).hexdigest()
def norm(s): return s.replace("\r\n", "\n").replace("\r", "\n").strip()
def info(p): return {"path": str(p), "bytes": len(raw(p)), "sha256": sha(p)}
def dt(s): return datetime.fromisoformat(s.replace("Z", "+00:00"))
def save(name, obj):
    (HERE / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
def same(a,b):
    assert raw(a) == raw(b), (a,b)
    return {"source": info(a), "copy": str(b), "byte_equal": True}
def jsonl(p): return [json.loads(s) for s in txt(p).splitlines() if s.strip()]

now = datetime.now(timezone.utc).isoformat()
request, tr, rt, binding = [js(PUB/name) for name in
    ("request.json", "TRANSPORT.json", "RESUMED_TRANSPORT.json", "NATIVE_RUN_BINDING.json")]
prompt = norm(txt(RUN/"prompt.md"))
prefix = f"Run_id: {RID}. Statement: "
suffix = "Use AGENTS.md to verify the above proof for the statement."
assert prompt.startswith(prefix) and prompt.endswith(suffix)
statement, proof = prompt[len(prefix):-len(suffix)].split(". Proof:\n",1)
assert norm(statement) == norm(request["statement"]) == norm(txt(PUB/"statement.md"))
assert norm(proof) == norm(request["proof"]) == norm(txt(PUB/"proof.md"))
assert sha(PUB/"request.json") == rt["original_request_sha256"] == binding["request_sha256"] == tr["request_sha256"]
assert sha(RUN/"prompt.md") == rt["original_prompt_sha256"] == binding["native_prompt_sha256"]
assert sha(RUN/"log.md") == rt["original_private_log_sha256"] == binding["native_private_log_sha256"]
assert len(raw(RUN/"log.md")) == binding["native_private_log_bytes"]
assert sha(RESUME/"BASELINE.json") == rt["baseline_sha256"]
assert sha(RESUME/"resume_prompt.md") == rt["resume_prompt_sha256"]
assert sha(RESUME/"native_resume.log") == rt["resumed_log_sha256"]
assert len(raw(RESUME/"native_resume.log")) == rt["resumed_log_bytes"]
assert sha(PUB/"RESUMED_TRANSPORT.json") == binding["resumed_transport_sha256"]
assert sha(RUN/"verification.json") == rt["native_verdict_sha256"] == binding["native_verdict_sha256"]
assert rt["run_id"] == binding["run_id"] == RID
assert rt["session_id"] == binding["native_session_id"]
assert rt["state"] == "TERMINAL" and rt["exit_code"] == 0
assert rt["changed_prior_result_files"] == []
assert rt["http_response_available"] is False and binding["http_response_available"] is False
assert rt["original_goal_completed"] is False
assert rt["verdict"] == binding["verdict"] == "correct"
assert rt["critical_errors"] == rt["gaps"] == binding["critical_errors"] == binding["gaps"] == 0
verdict = js(RUN/"verification.json")
assert verdict["verdict"] == "correct"
assert verdict["verification_report"]["critical_errors"] == verdict["verification_report"]["gaps"] == []
assert verdict == js(RESUME/"final.md")

sources = []
for key in ("author_source", "statement_source"):
    p = RELAY/tr[key]
    assert sha(p) == tr[key+"_sha256"]
    assert norm(txt(p)) in norm(request["proof"] if key == "author_source" else request["statement"])
    sources.append(info(p))
for item in tr["appended_files"]:
    p = RELAY/item["path"]
    assert sha(p) == item["sha256"] and norm(txt(p)) in norm(request["proof"])
    sources.append(info(p))

preserved = []
for item in js(RESUME/"BASELINE.json"):
    p = V/item["path"]
    assert p.resolve().is_relative_to(RUN.resolve())
    assert len(raw(p)) == item["bytes"] and sha(p) == item["sha256"]
    preserved.append(info(p))
assert len(preserved) == 5

manifests = []
for p in (RUN/"CHECKSUMS.sha256", RUN/"spectral_resume/CHECKSUMS.sha256", RUN/"spectral_resume/FINITE_N_AND_THIRD_CHECKSUMS.sha256"):
    names = []
    for line in txt(p).splitlines():
        if not line.strip(): continue
        digest, name = line.split(None,1)
        name = name.strip()
        target = p.parent/name
        assert target.resolve().is_relative_to(p.parent.resolve())
        assert sha(target) == digest, (p,name)
        names.append(name)
    assert len(names) == len(set(names))
    manifests.append({"manifest":info(p), "entries":names, "all_actual_hashes_match":True})
actual = {p.relative_to(RUN).as_posix() for p in RUN.rglob("*") if p.is_file()}
assert set(manifests[0]["entries"]) == actual - {"CHECKSUMS.sha256"}

copies = []
for public, original in [
    ("NATIVE_PROMPT.md","prompt.md"), ("verification.json","verification.json"),
    ("resumed_result.raw.json","verification.json"), ("native_RESULT.md","RESULT.md"),
    ("native_STATE_DELTA.json","STATE_DELTA.json"), ("native_DEPENDENCY_GRAPH.mmd","DEPENDENCY_GRAPH.mmd"),
    ("native_CHECKSUMS.sha256","CHECKSUMS.sha256"),
    ("native_statement_checks.final.json","statement_checks.final.json"),
    ("native_reference_checks.final.json","reference_checks.final.json"),
    ("native_failed_checks.final.json","failed_checks.final.json")]:
    copies.append(same(RUN/original,PUB/public))
for name in ("resume_prompt.md","BASELINE.json","final.md"):
    copies.append(same(RESUME/name,PUB/"resume_evidence"/name))
for source_dir, public_dir in ((RUN/"seed_audit", PUB/"native_details/seed"),
                               (RUN/"spectral_resume", PUB/"native_details/spectral"),
                               (MEM, PUB/"native_details/run_checks")):
    for copy in sorted(public_dir.iterdir()):
        assert copy.is_file()
        name = copy.name[:-4] if copy.name.endswith(".log.txt") else copy.name
        copies.append(same(source_dir/name,copy))

checks, refs = jsonl(MEM/"statement_checks.jsonl"), jsonl(MEM/"reference_checks.jsonl")
assert len(checks) == 76 and len(refs) == 7
for name,rows in (("statement",checks),("reference",refs)):
    snapshot = js(RUN/f"{name}_checks.final.json")
    assert snapshot["count"] == len(rows) == len(snapshot["items"])
    for saved,orig in zip(snapshot["items"],rows):
        assert saved["record"] == orig["record"]
        assert saved["channel"] == orig["channel"]
        assert dt(saved["timestamp_utc"]) == dt(orig["timestamp_utc"])
        assert not orig["record"].get("critical_errors") and not orig["record"].get("gaps")
assert not raw(MEM/"failed_checks.jsonl")
assert js(RUN/"failed_checks.final.json")["count"] == 0
assert "Final dependency closure" in checks[-1]["record"]["location"]
before = [r for r in checks if dt(r["timestamp_utc"]) < dt(rt["started_utc"])]
after = [r for r in checks if dt(r["timestamp_utc"]) >= dt(rt["started_utc"])]
events = jsonl(MEM/"events.jsonl")
named_events = [r for r in events if isinstance(r.get("record"),dict) and r["record"].get("event")]
event_names = [r["record"]["event"] for r in named_events]
for expected in ("resumed_same_audit", "original_fresh_certificate_replay_observed_complete", "audit_snapshot_display_error", "resumed_audit_completed"):
    assert expected in event_names
cert_event = next(r for r in named_events if r["record"]["event"] == "original_fresh_certificate_replay_observed_complete")
assert cert_event["record"]["exit_code"] == 0 and cert_event["record"]["precision_bits"] == 768
reports = jsonl(MEM/"verification_reports.jsonl")
assert any(r["record"].get("stage") == "completed_mathematical_synthesis_pending_native_output"
           and r["record"].get("payload") == verdict for r in reports)
assert any(r["record"].get("stage") == "native_output_written_and_readback_verified"
           and r["record"].get("payload") == verdict for r in reports)
assert any(r["record"].get("event_type") == "final_report_written"
           and r["record"].get("verdict") == "correct" for r in reports)

oldlog,newlog = txt(RUN/"log.md"),txt(RESUME/"native_resume.log")
for log in (oldlog,newlog): assert "session id: "+rt["session_id"] in log
assert "ERROR: You've hit your usage limit." in oldlog
assert tr["error"] == "HTTP Error 500: Internal Server Error"
for method in ("validate_verification_output", "write_verification_output"):
    assert f"mcp: verification_agent/{method} (completed)" in newlog

code = RUN/"seed_audit/certify_complex_dipole.py"
normalized_code = norm(txt(code))
offset = prompt.find(normalized_code)
assert offset >= 0, "Complete normalized certificate source must be in the original submitted prompt"
cert = js(RUN/"seed_audit/independent_certificate.json")
assert cert["precision_bits"] == 768 and [r["dimension"] for r in cert["blocks"]] == [64,64]
assert all(len(r["inverse_row_sum_enclosures"]) == 64 and r["inverse_exists_for_entire_root_boxes"] for r in cert["blocks"])
assert all(r["inverse_infinity_norm_strict_upper_bound"] == 1000 for r in cert["blocks"])
assert js(RUN/"seed_audit/certificate_replay.log") == {k:v for k,v in cert.items() if k not in ("blocks","root_a","root_b")}
decoder = json.JSONDecoder()
matches=[]
for match in re.finditer(r'\{\s*"status"\s*:\s*"PASS"',prompt):
    try: obj,end = decoder.raw_decode(prompt[match.start():])
    except json.JSONDecodeError: continue
    if obj == cert: matches.append(prompt[:match.start()].count("\n")+1)
assert matches

joins = []
for name,p,tf,bf in (
    ("request", PUB/"request.json", "original_request_sha256", "request_sha256"),
    ("original_prompt", RUN/"prompt.md", "original_prompt_sha256", "native_prompt_sha256"),
    ("original_private_log", RUN/"log.md", "original_private_log_sha256", "native_private_log_sha256")):
    joins.append({"name":name,"actual":info(p),"resumed_transport_field":tf,"resumed_transport_value":rt[tf],
                  "public_binding_field":bf,"public_binding_value":binding[bf],"all_three_equal":True})

save("REQUEST_AND_PRESERVATION_CHECK.json", {
    "observed_utc":now, "review_type":"Receipt and scope review; not a new independent native mathematical audit",
    "controller_terminal_confirmation":"Parent confirmed actual handle 30549 consumption, exit 0, and completed export before final receipt construction.",
    "request_statement_proof_binding":"Full normalized equality after CRLF/CR to LF, outer strip, explicit native protocol wrapper and Statement period only.",
    "transport_actual_binding_joins":joins, "source_bindings":sources,
    "same_native_session_id":rt["session_id"], "http_response_available":False,
    "transport":info(PUB/"TRANSPORT.json"), "resumed_transport":info(PUB/"RESUMED_TRANSPORT.json"),
    "native_run_binding":info(PUB/"NATIVE_RUN_BINDING.json"),
    "prior_baseline_entries_preserved":len(preserved), "preserved":preserved,
    "native_manifests":manifests, "root_manifest_exact_path_set":True,
    "public_native_byte_bindings":copies, "original_log":info(RUN/"log.md"),
    "resumed_log":info(RESUME/"native_resume.log"), "native_verdict":info(RUN/"verification.json"),
    "native_result":info(RUN/"RESULT.md"), "original_goal_completed":False})
save("CHECK_SCOPE_INDEX.json", {
    "observed_utc":now, "statement_count":len(checks), "reference_count":len(refs),
    "statement_records_before_resume":len(before), "statement_records_during_resume":len(after),
    "reference_records_before_resume":sum(dt(r["timestamp_utc"])<dt(rt["started_utc"]) for r in refs),
    "final_snapshots_match_complete_memory_records_and_timestamp_instants":True,
    "statement_index":[{"ordinal":i+1,"timestamp_utc":r["timestamp_utc"],"location":r["record"]["location"]} for i,r in enumerate(checks)],
    "reference_index":[{"ordinal":i+1,"timestamp_utc":r["timestamp_utc"],"location":r["record"]["location"],"phase":r["record"].get("phase")} for i,r in enumerate(refs)],
    "failed_checks_count":0, "named_resume_events":[{"timestamp_utc":r["timestamp_utc"],"event":r["record"]["event"]} for r in named_events],
    "raw_memory_and_logs_copied_by_this_review":False})
save("COMPUTATION_RECEIPT.json", {
    "observed_utc":now, "mathematical_programs_executed_by_this_review":[],
    "native_seed_replay":{"code":info(code),"output":info(RUN/"seed_audit/independent_certificate.json"),
        "short_log":info(RUN/"seed_audit/certificate_replay.log"),
        "complete_normalized_source_in_original_prompt":True,"prompt_first_line":prompt[:offset].count("\n")+1,
        "supplied_JSON_equal_at_prompt_lines":matches,"precision_bits":768,"block_dimensions":[64,64],"row_enclosures":128,
        "baseline_includes_code_output_log_before_resume":True,
        "native_completion_event":cert_event,
        "log_JSON_equals_output_summary":True},
    "finite_vs_infinite":"Root enclosures, two finite inverse blocks and rational constants were actually replayed in the original native audit. The all-row tail estimate and Neumann argument are written proofs, not a consequence of finite inversion alone.",
    "optional_3366_fraction_checks":"Only supplied transcription aids were reviewed by this native run; no new 3366-check execution is claimed.",
    "new_spectral_computation":"Hadamard sphere moments and rank-five derivative are exact written calculations; no fresh numerical rank certificate or program run is claimed."})
print(json.dumps({"status":"RECEIPT_BINDINGS_VERIFIED_NOT_NEW_AUDIT", "prior_baseline_files":len(preserved),
    "native_root_manifest_entries":len(manifests[0]["entries"]), "public_byte_equal_copies":len(copies),
    "statement_checks":len(checks),"statement_before_resume":len(before),"statement_during_resume":len(after),
    "reference_checks":len(refs),"mathematical_replays_performed":0,
    "request_sha256":sha(PUB/"request.json"),"native_verdict_sha256":sha(RUN/"verification.json")}, indent=2))
