from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
R=A/"runtime";D=A/"native/generation/results/c153/review_001"
rid=json.loads((D/"NATIVE_CALL_STARTED.json").read_bytes())["native_run_id"]
old=Path("C:/Users/dell/src/Rethlas/agents/verification/memory")/rid
evidence=json.loads((R/"verifier_gate/OPTION_PRECEDENCE_READONLY.json").read_bytes())
assert evidence["features"]=={"multi_agent":False,"multi_agent_v2":False}
assert evidence["agents_enabled"] is None
rows=[]
for p in sorted(old.glob("*")):
    if p.is_file():
        b=p.read_bytes()
        rows.append({"path":str(p),"bytes":len(b),"sha256":hashlib.sha256(b).hexdigest(),"created_utc":datetime.fromtimestamp(p.stat().st_ctime,timezone.utc).isoformat(),"mtime_utc":datetime.fromtimestamp(p.stat().st_mtime,timezone.utc).isoformat(),"live_not_frozen":True})
obj={"at":datetime.now(timezone.utc).isoformat(),"native_run_id":rid,"kind":"ACTUAL_NATIVE_OPTION_PRECEDENCE_AND_MEMORY_ROUTE_DEVIATION","preflight_without_native_subcommand_config":"All proposed settings were effective in that preflight only.","actual_native_additional_option":"--config model_reasoning_effort=ultra appended by unchanged native build_codex_command","observed_effect":"The subcommand config vector supersedes the wrapper's global -c vector. The separate --disable multi_agent and --disable multi_agent_v2 switches remain effective.","actual_recursive_capability_controls":evidence["features"],"agents_enabled_false_effective_in_native_exec":"NOT_ESTABLISHED; matching config/read returns null","actual_local_MCP_routing":"Default installed verification_agent MCP server, not activation-local copy","actual_memory_namespace":str(old),"namespace_run_id_matches_actual_request":True,"observed_files":rows,"old_frozen_objects_modified":False,"shared_implementation_or_configuration_modified":False,"deviation_hidden":False,"actual_service_tier_attestation":"UNKNOWN; priority was requested in wrapper but that -c override is not established in actual exec","actual_requested_model_effort":"gpt-6-astra / ultra through actual exec -m / --config, independently visible in client header","new_author_or_verifier_started_to_repair":False,"mathematical_verdict":"PENDING, do not infer from this execution observation","provider_internal_peak":"UNKNOWN","direct_recursive_dispatch_tools":"Disabled by both supported feature switches; semantic prohibition additionally in consumed proof prompt"}
(D/"EXECUTION_SCOPE_CORRECTION.json").write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
(R/"producer_sources/c153_record_native_routing_deviation.py").write_bytes(Path(__file__).read_bytes())
print(json.dumps({"native_run_id":rid,"deviation_recorded":True,"multi_agent_features":evidence["features"],"namespace":str(old),"new_model_calls":0}))
