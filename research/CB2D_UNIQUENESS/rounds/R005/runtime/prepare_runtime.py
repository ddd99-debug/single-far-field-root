"""Prepare supported native continuation using the already exercised R004 adapter."""
import hashlib,json,py_compile
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent; ROUND=R.parent; OLD=ROUND.parent/'R004/runtime'; G=R/'native/generation'
assert G.is_dir() and not (R/'DISPATCH_LEDGER.jsonl').exists()
def sha(b):return hashlib.sha256(b).hexdigest()
def write(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
prompt=(ROUND/'input/dispatch_000.md').read_bytes()
record={'sequence':0,'round':'CB2D-R005','role':'same native main','target_RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','parent_goal_chat':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','path':'input/dispatch_000.md','bytes':len(prompt),'sha256':sha(prompt),'saved_before_dispatch_at_utc':datetime.now(timezone.utc).isoformat(),'mechanism':'native codex exec resume; exact saved UTF-8 bytes on stdin'}
(R/'DISPATCH_LEDGER.jsonl').write_text(json.dumps(record,ensure_ascii=False)+'\n',encoding='utf-8')
(G/'input').mkdir(exist_ok=True);(G/'input/dispatch_000.md').write_bytes(prompt)
(G/'runtime/SUPERVISOR_NOTICES.md').write_text('# R005 supervisor notices\n\nNo further notice yet. R005 task overrides old stopping habits.\n',encoding='utf-8')
for name in ['observe_native.py','notice_to_main.py','brief_status.py','audit_dispatches.py','inspect_stop_state.py']:
    source=(OLD/name).read_text(encoding='utf-8-sig')
    (R/name).write_text(source.replace('R004','R005').replace('r004','r005'),encoding='utf-8')
write(R/'CURRENT_EXECUTION_ATTEMPT.json',{'round':'CB2D-R005','relative_path':'.','meaning':'Initial R005 execution; activation will come from the actual resumed turn.'})
source=(OLD/'attempts/003/run.py').read_text(encoding='utf-8')
source=source.replace('R004','R005').replace('r004-20261016','r005-20261017')
source=source.replace("R=Path(__file__).resolve().parents[2];A=Path(__file__).resolve().parent;", "R=Path(__file__).resolve().parent;A=R;")
source=source.replace("initial_binding=json.loads((R/'ACTIVATION_BINDING.json').read_text(encoding='utf-8'))\n",'')
source=source.replace("assert json.loads((R/'NATIVE_PROCESS_STOP.json').read_text())['native_exit_code'] is not None\n",'')
source=source.replace('d3c06eb9eb2349042485f9e02015217bec8db181','3211eaaa6a287d20c820cb15e80181d4aa9da02c').replace('bc186502cd5b1e35e47640b0dc34d61cc6199ba6','c66cf34a1c866971627fbbf57b34439e2fb70628')
source=source.replace('SUPERVISOR_RESUME_004.md','dispatch_000.md')
source=source.replace("binding['ACTIVATION_ID']=initial_binding['ACTIVATION_ID'];binding['EXECUTION_TURN_ID']=p['turn_id'];binding['actual_resumed_turn_context']=actual;binding['continuation_of_attempt']='002';binding['T0_reset']=False", "binding['ACTIVATION_ID']=p['turn_id'];binding['EXECUTION_TURN_ID']=p['turn_id'];binding['actual_resumed_turn_context']=actual;binding['continuation_of_round']='R004';binding['T0_reset']=False")
source=source.replace("# First-attempt native doctor refusal is retained. Do not bypass PowerShell policy.", "# Native doctor runs separately without changing PowerShell policy or shared services.")
assert 'initial_binding' not in source and 'SUPERVISOR_RESUME' not in source
assert source.count("binding['ACTIVATION_ID']=p['turn_id']")==1
(R/'run_native_resume.py').write_text(source,encoding='utf-8')
py_compile.compile(str(R/'run_native_resume.py'),doraise=True)
launcher=Path(r'C:\Users\dell\src\dongbin-ai4math-workflow\scripts\run_horizon_conjecture_lab.ps1').read_bytes()
adapter=launcher.replace(b'8092',b'8193');(R/'scoped_horizon_doctor.ps1').write_bytes(adapter)
write(R/'HORIZON_DOCTOR_ADAPTER.json',{'source_sha256':sha(launcher),'scoped_sha256':sha(adapter),'change':'Only isolated verifier endpoint 8092 -> 8193 in new R005 copy; shared launcher unchanged.'})
write(R/'RUNTIME_ADAPTER_PROVENANCE.json',{'prepared_at_utc':datetime.now(timezone.utc).isoformat(),'source':'R004/runtime/attempts/003/run.py','source_sha256':sha((OLD/'attempts/003/run.py').read_bytes()),'result_sha256':sha(source.encode()),'changes':'R005 paths/input/task/baseline and first real R005 activation; same native RUN_ID and tested supported workspace-write/on-request/auto-review invocation. No bypass flag introduced.'})
print(json.dumps(record,ensure_ascii=False))
