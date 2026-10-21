"""Preserve pre-dispatch import failure; use the existing configured verifier Python."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util
A=Path(__file__).resolve().parents[1];R=A/'runtime';D=R/'native_review001'
spec=importlib.util.spec_from_file_location('id034',R/'process_identity_016.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());last=reg['roles'][-1]
assert last['role']=='verifier' and last['state']=='active'
assert not (D/'ACTUAL_REQUEST.json').exists() and not (D/'TOOL_FAILURE.json').exists()
assert not (R/'verifier_gate/ACTUAL_NATIVE_ARGV.json').exists()
for p in last['owned_processes']:assert g.process_time(p['pid'])!=p['creation_time_100ns']
record=dict(at=datetime.now(timezone.utc).isoformat(),activation_id=reg['activation_id'],
 error="ModuleNotFoundError: No module named 'fastapi'",
 actual_failure_location='native_review_owned_002.py line68 from api import server; api/server.py line13',
 phase='PRE_MODEL_DISPATCH_IMPORT',model_requests=0,native_run_id=None,
 mathematical_verdict='NONE_FROM_TOOL_ERROR',permission_denial=False,
 failed_python='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe',
 existing_supported_python='C:/Users/dell/src/Rethlas/agents/verification/.venv-win/Scripts/python.exe',
 configuration_source='C:/Users/dell/src/dongbin-ai4math-workflow/config/workflow.json:components.rethlas.windows_python_verification',
 read_only_import_probe=dict(fastapi='0.141.1',pydantic='2.13.4',exit_code=0),
 installed_upgraded_or_shared_config_changed=False,
 original_owned_identity_absent=True,native_inflight=0)
(D/'TOOL_FAILURE.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
last['state']='stopped';last['model_dispatch_occurred']=False;last['terminal_reason']='pre_dispatch_import_failure'
reg['native_verifications_inflight']=0
(R/'ROLE_REGISTRY.json').write_text(json.dumps(reg,indent=2)+'\n',encoding='utf8')
old=R/'native_review_owned_002.py';new=R/'native_review_owned_003.py';assert not new.exists()
s=old.read_text(encoding='utf8').replace("D=R/'native_review001'","D=R/'native_review002'")
assert s!=old.read_text(encoding='utf8');compile(s,str(new),'exec');new.write_text(s,encoding='utf8')
record['repaired_runner_sha256']=hashlib.sha256(new.read_bytes()).hexdigest()
record['upstream_api_unchanged']=True
(A/'coordinator/NATIVE_ENVIRONMENT_REPAIR_034.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(native_model_requests_before_repair=0,native_inflight=0,runner=new.name,shared_changes=0)))
