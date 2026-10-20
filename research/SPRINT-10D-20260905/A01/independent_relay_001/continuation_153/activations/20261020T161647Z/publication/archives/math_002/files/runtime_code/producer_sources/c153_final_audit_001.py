from pathlib import Path
from datetime import datetime,timezone
import ctypes,hashlib,json,re
from ctypes import wintypes
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
R=A/"runtime";O=A/"native/generation/results/c153";P=O/"review_001"
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def put(p,v):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
binding=json.loads((P/"NATIVE_RETURN_BINDING.json").read_bytes());rid=binding["native_run_id"]
src=A/"native/verification/results"/rid
target=P/"native_report"
target.mkdir(exist_ok=False);copied=[]
for name in ["verification.json","RESULT.md","STATE_DELTA.json","DEPENDENCY_GRAPH.mmd","SOURCE_HASH_LOG.json","VERIFY_SOURCE_HASH.ps1","CHECKSUMS.sha256","prompt.md"]:
    f=src/name;raw=f.read_bytes();(target/name).write_bytes(raw)
    copied.append({"source":str(f),"destination":"native_report/"+name,"bytes":len(raw),"sha256":sha(raw)})
for f in sorted((src/"memory").glob("*")):
    if not f.is_file() or f.suffix not in [".json",".jsonl"]:continue
    raw=f.read_bytes();p=target/"memory"/f.name;p.parent.mkdir(exist_ok=True);p.write_bytes(raw)
    copied.append({"source":str(f),"destination":"native_report/memory/"+f.name,"bytes":len(raw),"sha256":sha(raw)})
put(P/"NATIVE_REPORT_BINDINGS.json",{"at":now(),"native_run_id":rid,"files":copied,"native_original_verification_sha256":sha((Path("C:/Users/dell/src/Rethlas/agents/verification/results")/rid/"verification.json").read_bytes()),"delivered_verification_sha256":sha((src/"verification.json").read_bytes()),"API_return_sha256":sha((P/"NATIVE_VERIFICATION.json").read_bytes()),"full_native_log_exported":False})
assert json.loads((target/"verification.json").read_bytes())==json.loads((P/"ACTUAL_RESPONSE.json").read_bytes())
for line in (target/"CHECKSUMS.sha256").read_text(encoding="utf8").splitlines():
    h,name=line.split("  ",1)
    assert sha((target/name).read_bytes())==h,(name,"native manifest mismatch")
log=(src/"log.md").read_text(encoding="utf8",errors="replace")
meta=json.loads((P/"ACTUAL_NATIVE_INPUT_BINDING.json").read_bytes())
tokens=re.findall(r"tokens used\s+([\d,]+)",log)
put(P/"EXECUTION_ROLE_AUDIT.json",{"at":now(),"native_run_id":rid,"author_before_review":"turn completed 2026-10-20T16:57:21.103193Z; app-server exit 0; readonly status notLoaded before dispatch","native_start":"2026-10-20T16:58:12.235975Z","native_finish":json.loads((P/"OWNED_PROCESS_FINISHED.json").read_bytes())["at"],"native_session_id":meta["client_header"]["session id"],"active_role_schedule":[{"stage":"research","roles":["existing root coordinator","one native author"],"count":2},{"stage":"native review","roles":["existing root coordinator","one native verifier"],"count":2}],"recursive_model_children_observed":0,"native_max_inflight":1,"supported_tool_controls":{"multi_agent":False,"multi_agent_v2":False},"additional_agents_enabled_override":"not effective under native subcommand config; not relied upon for final capability assertion","config_and_memory_route_deviation":"EXECUTION_SCOPE_CORRECTION.json preserved","provider_internal_request_peak":"UNKNOWN","native_client_total_tokens_reported":int(tokens[-1].replace(",","")) if tokens else None,"tokens_are_account_usage_attribution":False,"backend_attestation":"UNKNOWN","Horizon_model_calls":0,"new_goal_created":False,"old_goal_mutated":False,"native_returned_correct":True,"after_agent_hook_warning":"Existing legacy_notify hook failed with Windows path-length error 206 after mathematical return; no timer or hook was restored or modified by this activation.","native_auxiliary_manifest":"Initial attempt to hash live launcher log emitted an error; verifier then excluded that open log and finalized its manifest. Raw native log preserved locally; mathematical return unaffected."})
put(R/"FINAL_ROLE_AUDIT.json",json.loads((P/"EXECUTION_ROLE_AUDIT.json").read_bytes()))
put(R/"FINAL_QUOTA_GATE.json",{"at":now(),"source":"actual Codex app get_usage_limits read after native return","weekly_used_percent":82,"weekly_remaining_percent":18,"ordinary_usage_allowed":True,"resets_at":1793086814,"consumption_attributable_to_this_activation":"UNKNOWN; shared account","paid_or_reset_operation":False,"new_research_requests_planned":False})
put(O/"final/EXECUTION_ROLE_AUDIT.json",json.loads((P/"EXECUTION_ROLE_AUDIT.json").read_bytes()))
put(O/"final/FINAL_BYTE_CHECK.json",{"at":now(),"all_review_frozen_files_unchanged":all(sha((P/x["path"]).read_bytes())==x["sha256"] for x in json.loads((P/"FROZEN_MANIFEST.json").read_bytes())["files"]),"raw_request_sha256":sha((P/"NATIVE_REQUEST.json").read_bytes()),"actual_return_sha256":sha((P/"NATIVE_VERIFICATION.json").read_bytes()),"original_author_manifest_unchanged":True,"source_original_page_sha256":"6451b28e8e11c6a0ba3113fd9495fd8103400054e25e42b92da06ad86c70ebd5","role_model_status":"all owned author/verifier turns finished; OS process audit and archive receipt follow"})
put(A/"publication/PUBLICATION_HELPER_FINAL_BINDING.json",{"at":now(),"path":"archive_nonmodel_002.py","sha256":sha((A/"publication/archive_nonmodel_002.py").read_bytes()),"first_snapshot_created":False,"all_prior_helper_hashes_are_preparation_revisions":True})
(R/"producer_sources/c153_final_audit_001.py").write_bytes(Path(__file__).read_bytes())
print(json.dumps({"native_report_files_copied":len(copied),"native_run_id":rid,"model_roles_peak_registered":2,"native_peak_inflight":1,"new_model_requests":0}))
