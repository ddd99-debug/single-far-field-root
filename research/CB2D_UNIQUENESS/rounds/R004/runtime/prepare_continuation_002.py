"""Prepare a supported permission-profile continuation; keep first attempt intact."""
import hashlib,json
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;G=R/'native/generation';A=R/'attempts/002'
assert not A.exists();A.mkdir(parents=True)
initial=json.loads((R/'ACTIVATION_BINDING.json').read_text());stop=json.loads((R/'NATIVE_PROCESS_STOP.json').read_text())
assert initial['RUN_ID']=='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf' and stop['native_exit_code'] is not None
assert json.loads((R/'SUPPORTED_SANDBOX_PROBE_V2_RETURN.json').read_text())['exit_code']==0
prompt=(R.parent/'input/SUPERVISOR_RESUME_001.md').read_bytes();(G/'input/SUPERVISOR_RESUME_001.md').write_bytes(prompt)
record={'at_utc':datetime.now(timezone.utc).isoformat(),'round':'CB2D-R004','target_RUN_ID':initial['RUN_ID'],'ACTIVATION_ID':initial['ACTIVATION_ID'],'prompt_path':'input/SUPERVISOR_RESUME_001.md','bytes':len(prompt),'sha256':hashlib.sha256(prompt).hexdigest(),'mechanism':'native resume same RUN; supported :workspace profile; new execution turn belongs to existing round activation and clock'}
(A/'DISPATCH_LEDGER.jsonl').write_text(json.dumps(record,ensure_ascii=False)+'\n',encoding='utf-8')
source=(R/'run_native_resume.py').read_text(encoding='utf-8')
source=source.replace("R=Path(__file__).resolve().parent;G=", "R=Path(__file__).resolve().parents[2];A=Path(__file__).resolve().parent;G=")
source=source.replace("(R/name).write_text", "(A/name).write_text")
old="if (R/'ACTIVATION_BINDING.json').exists() or (R/'NATIVE_MAIN_PROCESS.json').exists():raise SystemExit('Existing R004 activation/dispatch: inspect and reuse; no duplicate launch.')"
new="if (A/'ACTIVATION_BINDING.json').exists() or (A/'NATIVE_MAIN_PROCESS.json').exists():raise SystemExit('Continuation already dispatched; no duplicate.')\ninitial_binding=json.loads((R/'ACTIVATION_BINDING.json').read_text(encoding='utf-8'))\nassert json.loads((R/'NATIVE_PROCESS_STOP.json').read_text())['native_exit_code'] is not None"
assert old in source;source=source.replace(old,new)
start=source.index("    doctor_cmd=");end=source.index("    cmd=",start)
source=source[:start]+"    # First-attempt native doctor refusal is retained. Do not bypass PowerShell policy.\n"+source[end:]
source=source.replace("'--sandbox','workspace-write',", "")
source=source.replace("'-c','sandbox_mode=\"workspace-write\"','-c','sandbox_workspace_write.network_access=true',", "'-c','default_permissions=\":workspace\"','-c','windows.sandbox=\"unelevated\"',")
source=source.replace("ROUND/'input/dispatch_000.md'", "ROUND/'input/SUPERVISOR_RESUME_001.md'")
source=source.replace("R/'DISPATCH_LEDGER.jsonl'", "A/'DISPATCH_LEDGER.jsonl'")
source=source.replace("'input/dispatch_000.md'", "'input/SUPERVISOR_RESUME_001.md'")
for name in ['VERIFIER_SERVER.log','NATIVE_MAIN_FINAL.md','NATIVE_MAIN.events.jsonl','NATIVE_MAIN.stderr.log']:
    source=source.replace("R/'"+name+"'", "A/'"+name+"'")
source=source.replace("['turn_id','cwd','model','effort','approval_policy','sandbox_policy']", "['turn_id','cwd','model','effort','approval_policy','sandbox_policy','permission_profile','workspace_roots']")
source=source.replace("binding['ACTIVATION_ID']=p['turn_id'];binding['actual_resumed_turn_context']=actual", "binding['ACTIVATION_ID']=initial_binding['ACTIVATION_ID'];binding['EXECUTION_TURN_ID']=p['turn_id'];binding['actual_resumed_turn_context']=actual;binding['continuation_of_attempt']='001';binding['T0_reset']=False")
source=source.replace("(G/'runtime/ACTIVATION_BINDING.json').write_bytes((R/'ACTIVATION_BINDING.json').read_bytes())", "(G/'runtime/RESUME_CONTINUATION.json').write_bytes((A/'ACTIVATION_BINDING.json').read_bytes())")
oldcheck="if p.get('sandbox_policy',{}).get('type')!='workspace-write':raise RuntimeError('Actual native sandbox is not workspace-write; stop, do not bypass.')"
newcheck="entries=p.get('permission_profile',{}).get('file_system',{}).get('entries',[])\n                    safe_write=any(e.get('access')=='write' and (e.get('path',{}).get('value',{}).get('kind')=='workspace_roots' if isinstance(e.get('path',{}).get('value'),dict) else str(G).lower() in str(e.get('path',{})).lower()) for e in entries)\n                    if p.get('sandbox_policy',{}).get('type')!='workspace-write' and not safe_write:raise RuntimeError('Actual native profile has no workspace write entry; stop without bypass.')"
assert oldcheck in source;source=source.replace(oldcheck,newcheck)
(A/'run.py').write_text(source,encoding='utf-8')
(R/'CURRENT_EXECUTION_ATTEMPT.json').write_text(json.dumps({'attempt':'002','relative_path':'attempts/002','initial_ACTIVATION_ID':initial['ACTIVATION_ID'],'T0_reset':False},indent=2)+'\n',encoding='utf-8')
print(json.dumps(record))
