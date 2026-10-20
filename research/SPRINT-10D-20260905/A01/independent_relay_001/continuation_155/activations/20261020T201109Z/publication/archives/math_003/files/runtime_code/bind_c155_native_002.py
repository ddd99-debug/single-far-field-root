from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, shutil, re

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_155/activations/20261020T201109Z")
O=A/"native/generation/results/c155";P=O/"review_002";V=A/"native/verification"
sha=lambda b:hashlib.sha256(b).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8",newline="\n")
def fp(p):
    b=p.read_bytes()
    return {"bytes":len(b),"sha256":sha(b)}

response=json.loads((P/"ACTUAL_RESPONSE.json").read_bytes())
started=json.loads((P/"NATIVE_CALL_STARTED.json").read_bytes())
rid=started["native_run_id"]
assert (P/"OWNED_PROCESS_FINISHED.json").is_file()
assert json.loads((A/"runtime/ROLE_REGISTRY.json").read_bytes())["native_verifications_inflight"]==0
request=json.loads((P/"NATIVE_REQUEST.json").read_bytes())
assert response==json.loads((V/"results"/rid/"verification.json").read_bytes())
for row in json.loads((P/"FROZEN_MANIFEST.json").read_bytes())["files"]:
    assert fp(P/row["path"])=={"bytes":row["bytes"],"sha256":row["sha256"]}

expected=(f"Run_id: {rid}. Statement: {request['statement']}. Proof:\n{request['proof']}\n\n"
          "Use AGENTS.md to verify the above proof for the statement.").encode("utf8")
actual=(V/"results"/rid/"prompt.md").read_bytes()
assert actual.decode("utf8").replace("\r\n","\n")==expected.decode("utf8").replace("\r\n","\n")
(P/"ACTUAL_NATIVE_PROMPT.md").write_bytes(actual)
save(P/"ACTUAL_PROMPT_BINDING.json",{
    "at":now(),"native_run_id":rid,"native_builder_implementation_sha256":sha((V/"api/server.py").read_bytes()),
    "expected_stdin_utf8_bytes":len(expected),"expected_stdin_utf8_sha256":sha(expected),
    "saved_actual_prompt_bytes":len(actual),"saved_actual_prompt_sha256":sha(actual),
    "raw_byte_equal":expected==actual,"normalized_equal":True,
    "line_endings":"Raw versions preserved independently; no byte-equal claim when only CRLF/LF normalization matches.",
    "input_fields_consumed":["statement","proof"]
})
report=P/"native_report";report.mkdir()
rows=[]
for filename in ("meta.json","statement_checks.jsonl","reference_checks.jsonl","failed_checks.jsonl","verification_reports.jsonl","events.jsonl"):
    source=V/"memory"/rid/filename
    shutil.copyfile(source,report/filename)
    rows.append({"source":str(source),"packet_path":"native_report/"+filename,**fp(source),"copy_byte_equal":source.read_bytes()==(report/filename).read_bytes()})
calculation_names={"verification.json","exact_checks.log","verify_exact.py","exact_checks.py","exact_checks.json","audit_carrying.py","audit_references.py","audit_remaining.py","audit_support.py","independent_exact_checks.py","independent_exact_checks.log","independent_exact_checks.json","reference_checks.json","reference_search_attempts.json"}
calculation_names.update(p.name for p in (V/"results"/rid).glob("statement_checks_*.json"))
for filename in sorted(calculation_names):
    source=V/"results"/rid/filename
    if source.exists():
        shutil.copyfile(source,report/filename)
        rows.append({"source":str(source),"packet_path":"native_report/"+filename,**fp(source),"copy_byte_equal":source.read_bytes()==(report/filename).read_bytes()})
for filename in ("ACTUAL_FINAL_NATIVE_CAPABILITY.json","ACTUAL_NATIVE_ARGV.json"):
    shutil.copyfile(A/"runtime/verifier_gate"/filename,report/filename)
native_log=V/"results"/rid/"log.md"
log=fp(native_log) if native_log.exists() else None
safe_header=[]
if native_log.exists():
    for line in native_log.read_text(encoding="utf8",errors="replace").splitlines()[:30]:
        if re.match(r"^(model|reasoning effort|service tier|session id|provider):",line,re.I):
            safe_header.append(line)
save(P/"NATIVE_REPORT_BINDING.json",{
    "at":now(),"native_run_id":rid,"actual_namespace":str(V/"memory"/rid),
    "records":rows,"full_private_transcript_exported":False,
    "native_cli_log_identity_only":log,"visible_cli_metadata":safe_header,
    "provider_model_attestation":"UNKNOWN",
    "source_of_model_request_evidence":"Actual final argv and effective config, not model self-description"
})
assert response["verdict"] in ("correct","wrong")
verdict=response["verdict"]
if verdict=="correct":
    assert not response["verification_report"]["critical_errors"]
    assert not response["verification_report"]["gaps"]
save(P/"ACCEPTANCE.json",{
 "at":now(),"native_run_id":rid,"verdict":verdict,
 "evidence_level":"RETHLAS_VERIFIED_NONFORMAL" if verdict=="correct" else "NATIVE_REJECTION",
 "statement":fp(P/"STATEMENT.md"),"complete_proof":fp(P/"PROOF.md"),
 "request":fp(P/"NATIVE_REQUEST.json"),"actual_return":fp(P/"NATIVE_VERIFICATION.json"),
 "accepted_if_correct":[
   "For actual original K and rho K plane-wave normal density, all harmonic rows satisfy C sqrt(2l+1)(rho b0)^l, with explicit b0 and no assumed W/DC.",
   "Original physical noncollision for every k,d and 0<rho<=rho_new; actual proof also works whenever rho b0<rc. Full-ratio corollary 0<k<=k_new uses the complete unchanged C154 energy theorem.",
   "Explicit full-operator joint dual tests and rigorously bounded infinite inner tail, paying the combined DC estimate in the new declared range; no polynomial-degree complexity bound.",
   "Strict actual Green pairing and pairwise positive distance from the complete shell normal-trace image in either exclusion range, all multiplicities retained."
 ],
 "not_accepted":[
   "Global W/DC or noncollision throughout the remaining curved homothetic parameter region",
   "Coordinator post-freeze uniform cross-chord followthrough and other author research outside the submitted four claims",
   "General nonhomothetic T_QN, general CB, or a new Xi interval or middle arrival",
   "C153 high-frequency theorem, a frequency-independent exact radius, or a general arbitrary-incidence result",
   "Literature/world priority, formal Lean proof, numerical scattering or provider backend attestation"
 ],
 "HORIZON_LEAN_VERIFIED":False,
 "tool_start_failure_is_not_a_mathematical_rejection":True
})
print(json.dumps({"native_run_id":rid,"actual_verdict":verdict,"raw_prompt_byte_equal":expected==actual,"normalized_prompt_equal":True,"native_report_files":len(rows)}))
