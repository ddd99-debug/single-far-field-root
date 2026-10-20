from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,re
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
R=A/"runtime";D=A/"native/generation/results/c153/review_001"
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
start=json.loads((D/"NATIVE_CALL_STARTED.json").read_bytes());rid=start["native_run_id"]
native=A/"native/verification/results"/rid
wire=json.loads((D/"NATIVE_REQUEST.json").read_bytes())
expected=f"Run_id: {rid}. Statement: {wire['statement']}. Proof:\n{wire['proof']}\n\nUse AGENTS.md to verify the above proof for the statement."
prompt=(native/"prompt.md").read_text(encoding="utf8")
assert prompt==expected,"Actual consumed prompt differs from unchanged native builder"
log=(native/"log.md").read_text(encoding="utf8",errors="replace")
header=log.split("\nuser\n",1)[0]
fields={}
for name in ["model","provider","approval","sandbox","reasoning effort","reasoning summaries","session id"]:
    m=re.search(r"^"+re.escape(name)+r": (.+)$",header,re.M)
    fields[name]=m.group(1) if m else "UNKNOWN"
assert fields["session id"]!="UNKNOWN"
save(D/"ACTUAL_NATIVE_INPUT_BINDING.json",{"at":now(),"native_run_id":rid,"actual_prompt_bytes":len((native/"prompt.md").read_bytes()),"actual_prompt_sha256":sha((native/"prompt.md").read_bytes()),"native_request_sha256":sha((D/"NATIVE_REQUEST.json").read_bytes()),"actual_consumed_builder_equality":True,"fields_supplied_in_full":["statement","proof"],"client_header":fields,"header_is_backend_attestation":False,"actual_provider_attestation":"UNKNOWN","fresh_native_cli_exec_without_resume":True,"full_native_transcript_exported":False})
health=json.loads((R/"STACK_HEALTH_OBSERVATION_003.json").read_bytes())
safe={}
for key in ["rethlas","horizon"]:
    rows=health[key]["results"]
    safe[key]={"path":health[key]["path"],"origin":rows[0].get("stdout","").strip(),"branch":rows[1].get("stdout","").strip(),"head":rows[2].get("stdout","").strip(),"dirty":bool(rows[3].get("stdout","").strip()),"dirty_entry_count":len(rows[3].get("stdout","").splitlines()),"upstream_head":rows[4].get("stdout","").split()[0],"local_edits_preserved":True,"updated_or_installed":False}
safe.update({"at":now(),"source_record_sha256":sha((R/"STACK_HEALTH_OBSERVATION_003.json").read_bytes()),"doctor":"DENIED by existing PowerShell execution policy before launcher body ran","separate_HTTP_health":"connection refused","denial_bypassed":False,"service_restarted":False,"native_review_channel":"unchanged installed native API implementation in activation-owned process, not HTTP","actual_Lean_version":"UNKNOWN","actual_mathlib_revision":"UNKNOWN","Horizon_model_invocations":0,"Lean_build":"NONE","unrelated_untracked_path_names_exported":False})
save(R/"STACK_SAFE_SUMMARY.json",safe)
(R/"producer_sources/c153_bind_live_review_metadata.py").write_bytes(Path(__file__).read_bytes())
print(json.dumps({"native_run_id":rid,"actual_native_session":fields["session id"],"actual_prompt_equal":True,"client_model":fields["model"],"client_effort":fields["reasoning effort"],"backend_attestation":"UNKNOWN"}))
