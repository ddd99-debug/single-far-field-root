"""Read-only M54 receipt binding check. Does NOT execute any mathematical certificate."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, difflib, re
HERE=Path(__file__).resolve().parent
RELAY=HERE.parent.parent
RUN_ID="20260909T001930Z_7cfee0c8559e"
V=RELAY/".runtime/verification"
RUN=V/"results"/RUN_ID
MEM=V/"memory"/RUN_ID
RESUME=V/"resumes"/RUN_ID/"attempt_01"
PUB=RELAY/"continuation_009/verification/M54_actual_curvature_and_entire_countertests"
def raw(p): return p.read_bytes()
def txt(p): return p.read_text(encoding="utf-8-sig")
def norm(t): return t.replace("\r\n","\n").replace("\r","\n").strip()
def js(p): return json.loads(txt(p))
def sha(p): return hashlib.sha256(raw(p)).hexdigest()
def info(p): return {"path":str(p),"bytes":len(raw(p)),"sha256":sha(p)}
def save(name,obj): (HERE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def same(a,b):
    assert raw(a)==raw(b),(a,b)
    return {"source":info(a),"copy":str(b),"byte_equal":True}
now=datetime.now(timezone.utc).isoformat()
request=js(PUB/"request.json")
rt=js(PUB/"RESUMED_TRANSPORT.json")
binding=js(PUB/"NATIVE_RUN_BINDING.json")
transport=js(PUB/"TRANSPORT.json")
prompt=norm(txt(RUN/"prompt.md"))
prefix=f"Run_id: {RUN_ID}. Statement: "
suffix="Use AGENTS.md to verify the above proof for the statement."
assert prompt.startswith(prefix) and prompt.endswith(suffix)
body=prompt[len(prefix):-len(suffix)]
s,p=body.split(". Proof:\n",1)
assert norm(s)==norm(request["statement"])
assert norm(p)==norm(request["proof"])
assert norm(txt(PUB/"statement.md"))==norm(request["statement"])
assert norm(txt(PUB/"proof.md"))==norm(request["proof"])
assert sha(PUB/"request.json")==rt["original_request_sha256"]==binding["request_sha256"]==transport["request_sha256"]
assert sha(RUN/"prompt.md")==rt["original_prompt_sha256"]==binding["native_prompt_sha256"]
assert sha(RUN/"log.md")==rt["original_private_log_sha256"]==binding["native_private_log_sha256"]
assert sha(RESUME/"native_resume.log")==rt["resumed_log_sha256"]
assert sha(RESUME/"resume_prompt.md")==rt["resume_prompt_sha256"]
assert sha(RESUME/"BASELINE.json")==rt["baseline_sha256"]
assert sha(PUB/"RESUMED_TRANSPORT.json")==binding["resumed_transport_sha256"]
assert sha(RUN/"verification.json")==rt["native_verdict_sha256"]==binding["native_verdict_sha256"]
assert rt["http_response_available"] is False
assert binding["http_response_available"] is False
assert rt["session_id"]==binding["native_session_id"]
assert rt["exit_code"]==0 and rt["changed_prior_result_files"]==[]
assert rt["verdict"]=="correct" and rt["critical_errors"]==rt["gaps"]==0
copies=[]
for pub,src in [
 ("NATIVE_PROMPT.md","prompt.md"),("verification.json","verification.json"),
 ("resumed_result.raw.json","verification.json"),("native_RESULT.md","RESULT.md"),
 ("native_STATE_DELTA.json","STATE_DELTA.json"),
 ("native_DEPENDENCY_GRAPH.mmd","DEPENDENCY_GRAPH.mmd"),
 ("native_CHECKSUMS.sha256","CHECKSUMS.sha256")]:
    copies.append(same(RUN/src,PUB/pub))
for name in ["resume_prompt.md","BASELINE.json","final.md"]:
    copies.append(same(RESUME/name,PUB/"resume_evidence"/name))
for sub in ["physical","countertests","asymptotic"]:
    for p in sorted((PUB/"native_details"/sub).iterdir()):
        source_name=p.name[:-4] if p.name.endswith(".log.txt") else p.name
        copies.append(same(RUN/("audit_"+sub)/source_name,p))
assert js(RUN/"verification.json")==js(RESUME/"final.md")
for k in ["author_source","statement_source"]:
    assert sha(RELAY/transport[k])==transport[k+"_sha256"]
for item in transport["appended_files"]:
    assert sha(RELAY/item["path"])==item["sha256"]
    assert norm(txt(RELAY/item["path"])) in norm(request["proof"])
assert norm(txt(RELAY/transport["author_source"])) in norm(request["proof"])
preserved=[]
for item in js(RESUME/"BASELINE.json"):
    path=V/item["path"]
    assert path.is_relative_to(RUN)
    assert len(raw(path))==item["bytes"] and sha(path)==item["sha256"]
    preserved.append(info(path))
manifest_results=[]
for manifest in [RUN/"CHECKSUMS.sha256",RUN/"audit_physical/CHECKSUMS.sha256",RUN/"audit_countertests/CHECKSUMS.sha256"]:
    rows=[]
    for line in txt(manifest).splitlines():
        if not line.strip(): continue
        digest,name=line.split(None,1);name=name.strip()
        target=manifest.parent/name
        assert target.resolve().is_relative_to(manifest.parent.resolve())
        assert sha(target)==digest,(manifest,name)
        rows.append(name)
    manifest_results.append({"manifest":info(manifest),"entries":len(rows),"all_actual_hashes_match":True})
root_entries={line.split(None,1)[1].strip() for line in txt(RUN/"CHECKSUMS.sha256").splitlines() if line.strip()}
actual={p.relative_to(RUN).as_posix() for p in RUN.rglob("*") if p.is_file()}
assert root_entries==actual-{"log.md","CHECKSUMS.sha256"}
checks=[json.loads(line) for line in txt(MEM/"statement_checks.jsonl").splitlines() if line.strip()]
refs=[json.loads(line) for line in txt(MEM/"reference_checks.jsonl").splitlines() if line.strip()]
assert len(checks)==49 and len(refs)==4 and not raw(MEM/"failed_checks.jsonl")
for row in checks+refs:
    assert not row["record"].get("critical_errors") and not row["record"].get("gaps")
    assert row["timestamp_utc"]<rt["started_utc"]
assert "Final resolution" in checks[-1]["record"]["location"]
events=[json.loads(line) for line in txt(MEM/"events.jsonl").splitlines() if line.strip()]
resume_events=[r for r in events if r["timestamp_utc"]>=rt["started_utc"]]
reports=[json.loads(line) for line in txt(MEM/"verification_reports.jsonl").splitlines() if line.strip()]
assert reports[0]["record"]==js(RUN/"verification.json")
oldlog=txt(RUN/"log.md");newlog=txt(RESUME/"native_resume.log")
assert "session id: "+rt["session_id"] in oldlog
assert "session id: "+rt["session_id"] in newlog
assert "ERROR: You've hit your usage limit." in oldlog
assert "verification_agent/write_verification_output (completed)" in newlog
assert "verification_agent/validate_verification_output (completed)" in newlog
cert=js(RUN/"audit_physical/fresh_certificate.json")
assert cert==js(RUN/"audit_physical/initial_certificate.json")
assert cert["precision_bits"]==768
assert [x["dimension"] for x in cert["blocks"]]==[64,64]
assert all(len(x["inverse_row_sum_enclosures"])==64 for x in cert["blocks"])
cert_log=js(RUN/"audit_physical/certificate_replay.log")
assert cert_log=={k:v for k,v in cert.items() if k not in ["blocks","root_a","root_b"]}
fullcode=norm(txt(RUN/"audit_physical/certify_complex_dipole.py"))
shortcode=norm(txt(RUN/"audit_physical/certify_complex_dipole_missing_print.py"))
assert fullcode.startswith(shortcode)
omission=fullcode[len(shortcode):].strip()
assert omission.startswith("print(") and "\n" not in omission
n=js(RUN/"audit_physical/actual_N_interval_evaluation_v3.json")
assert n["precision_bits"]==2048 and n["finite_cutoff"]==129 and len(n["rows"])==48
assert all(x["n_excludes_zero"] for x in n["rows"])
assert n["script_sha256"]==sha(RUN/"audit_physical/actual_N_interval_evaluation_v3.py")
nlog=[json.loads(line) for line in txt(RUN/"audit_physical/actual_N_interval_replay.log").splitlines() if line.strip()]
assert nlog==n["rows"]
asym=[]
for name,total,key in [("exact_angular_checks",3981,"total_checks"),("exact_kernel_checks",121,"total"),("exact_watson_checks",277,"check_count")]:
    dat=js(RUN/f"audit_asymptotic/{name}.json")
    log=js(RUN/f"audit_asymptotic/{name}.replay.log")
    assert dat[key]==total
    assert log==({k:v for k,v in dat.items() if k!="checks"} if name=="exact_watson_checks" else dat)
    if name=="exact_watson_checks":
        assert all(r["passed"] for r in dat["checks"]) and len(dat["checks"])==277
        assert dat["source_sha256"]==sha(RUN/f"audit_asymptotic/{name}.py")
    asym.append({"name":name,"count":total,"source":info(RUN/f"audit_asymptotic/{name}.py"),
                 "output":info(RUN/f"audit_asymptotic/{name}.json"),
                 "log":info(RUN/f"audit_asymptotic/{name}.replay.log")})
source_bindings=[]
for code in [RUN/"audit_physical/certify_complex_dipole.py",RUN/"audit_physical/actual_N_interval_evaluation_v3.py"]+list((RUN/"audit_asymptotic").glob("*.py")):
    content=norm(txt(code))
    offset=prompt.find(content)
    assert offset>=0,("Source not a complete normalized prompt block",code)
    source_bindings.append({"source":info(code),"whole_normalized_source_in_prompt":True,"prompt_first_line":prompt[:offset].count("\n")+1})
# Locate a complete supplied copy of the certificate JSON in the submitted prompt.
decoder=json.JSONDecoder();supplied_matches=[]
for match in re.finditer(r'\{\s*"status"\s*:\s*"PASS"',prompt):
    try:
        obj,end=decoder.raw_decode(prompt[match.start():])
    except json.JSONDecodeError: continue
    if obj==cert:supplied_matches.append(prompt[:match.start()].count("\n")+1)
assert supplied_matches
save("REQUEST_AND_PRESERVATION_CHECK.json",{
 "observed_utc":now,"review_type":"Receipt/integrity review, not a new independent native mathematical audit",
 "request":info(PUB/"request.json"),"native_prompt":info(RUN/"prompt.md"),
 "statement_and_proof_match":"Full normalized contents equal; CRLF/CR to LF and outer whitespace only, with explicit native Statement period and protocol wrapper removed.",
 "same_session_id":rt["session_id"],"http_response_available":False,
 "native_verdict":info(RUN/"verification.json"),"native_result":info(RUN/"RESULT.md"),
 "prior_baseline_entries_preserved":len(preserved),"preserved":preserved,
 "manifest_results":manifest_results,"root_manifest_exact_path_set":True,
 "public_native_byte_bindings":copies,"original_log":info(RUN/"log.md"),
 "resume_log":info(RESUME/"native_resume.log"),
 "native_tools_completed_in_resume":["validate_verification_output","write_verification_output"],
 "original_http_failure_record":info(PUB/"TRANSPORT.json"),
 "resumed_transport":info(PUB/"RESUMED_TRANSPORT.json")})
save("CHECK_SCOPE_INDEX.json",{
 "observed_utc":now,"raw_memory_not_exported":True,
 "statement_checks_source":info(MEM/"statement_checks.jsonl"),
 "reference_checks_source":info(MEM/"reference_checks.jsonl"),
 "statement_count":len(checks),"reference_count":len(refs),"all_checks_before_resume":True,
 "statement_index":[{"ordinal":i+1,"timestamp_utc":r["timestamp_utc"],"location":r["record"]["location"],"status":r["record"]["status"]} for i,r in enumerate(checks)],
 "reference_index":[{"ordinal":i+1,"timestamp_utc":r["timestamp_utc"],"location":r["record"]["location"]} for i,r in enumerate(refs)],
 "terminal_dependency_resolution_ordinal":49,
 "resume_event_names":[r.get("record",{}).get("event") for r in resume_events if r.get("record",{}).get("event")],
 "failed_checks_count":0,"new_native_audit_performed":False})
save("COMPUTATION_RECEIPTS.json",{
 "observed_utc":now,"mathematical_programs_executed_by_this_review":[],
 "source_bindings":source_bindings,"finite_certificate":{"source":info(RUN/"audit_physical/certify_complex_dipole.py"),
 "output":info(RUN/"audit_physical/fresh_certificate.json"),"log":info(RUN/"audit_physical/certificate_replay.log"),
 "bits":768,"blocks":[64,64],"row_enclosures":128,"supplied_JSON_equal_at_prompt_lines":supplied_matches,
 "initial_incomplete_source":info(RUN/"audit_physical/certify_complex_dipole_missing_print.py"),
 "only_missing_source_suffix":omission,"initial_and_complete_JSON_byte_equal":raw(RUN/"audit_physical/initial_certificate.json")==raw(RUN/"audit_physical/fresh_certificate.json")},
 "actual_N":{"source":info(RUN/"audit_physical/actual_N_interval_evaluation_v3.py"),
 "output":info(RUN/"audit_physical/actual_N_interval_evaluation_v3.json"),
 "log":info(RUN/"audit_physical/actual_N_interval_replay.log"),"bits":2048,"cutoff":129,
 "row_count":48,"raw_log_rows_equal_JSON_rows":True,"embedded_source_hash_matches":True,
 "scope":"48 specified actual coefficient enclosures conditional on the full inverse/tail proof; no infinite asymptotic inference from these values."},
 "exact_arithmetic":asym,
 "interpretation":"Existing actual artifacts structurally checked and hashed, not recomputed. Finite evidence does not replace written infinite-tail/sector/physical proofs."})
print(json.dumps({"status":"RECEIPT_BINDINGS_VERIFIED_NOT_NEW_AUDIT","baseline_entries":len(preserved),"native_manifest_entries":len(root_entries),
 "public_byte_bindings":len(copies),"statement_checks":len(checks),"reference_checks":len(refs),
 "mathematical_replays_performed":0,"request_sha256":sha(PUB/"request.json"),"native_verdict_sha256":sha(RUN/"verification.json")},indent=2))

