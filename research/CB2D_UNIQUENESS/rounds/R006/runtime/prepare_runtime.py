"""Prepare the same supported native resume with R006-specific immutable input."""
import hashlib,json,py_compile
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;ROUND=R.parent;OLD=ROUND.parent/'R005/runtime';G=R/'native/generation'
assert G.is_dir() and not (R/'DISPATCH_LEDGER.jsonl').exists()
def sha(b):return hashlib.sha256(b).hexdigest()
def write(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
prompt=(ROUND/'input/dispatch_000.md').read_bytes()
record={'sequence':0,'round':'CB2D-R006','role':'same native main','target_RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','parent_goal_chat':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','path':'input/dispatch_000.md','bytes':len(prompt),'sha256':sha(prompt),'saved_before_dispatch_at_utc':datetime.now(timezone.utc).isoformat(),'mechanism':'native codex exec resume; exact saved UTF-8 bytes on stdin'}
(R/'DISPATCH_LEDGER.jsonl').write_text(json.dumps(record,ensure_ascii=False)+'\n',encoding='utf-8')
(G/'input').mkdir(exist_ok=True);(G/'input/dispatch_000.md').write_bytes(prompt)
(G/'runtime/SUPERVISOR_NOTICES.md').write_text('# R006 supervisor notices\n\nNo additional notice yet. Current TASK governs the new six-hour window.\n',encoding='utf-8')
hashes=[]
for name in ['observe_native.py','notice_to_main.py','brief_status.py','audit_dispatches.py','inspect_stop_state.py']:
    old=(OLD/name).read_bytes();source=old.decode('utf-8-sig').replace('R005','R006').replace('r005','r006')
    (R/name).write_text(source,encoding='utf-8');hashes.append({'file':name,'source_sha256':sha(old),'new_sha256':sha(source.encode())})
write(R/'CURRENT_EXECUTION_ATTEMPT.json',{'round':'CB2D-R006','relative_path':'.','meaning':'Single initial R006 resume; native activation pending real turn context.'})
old=(OLD/'run_native_resume.py').read_bytes();source=old.decode('utf-8-sig').replace('R005','R006').replace('r005','r006')
source=source.replace('3211eaaa6a287d20c820cb15e80181d4aa9da02c','c1a8552dfc72addae57bdc91335dfcf1fbbaa20c')
source=source.replace('c66cf34a1c866971627fbbf57b34439e2fb70628','f5b186aa48bf1b36d50439b5116a1755068e265f')
source=source.replace("binding['continuation_of_round']='R004'","binding['continuation_of_round']='R005';binding['sealed_baseline']='54f7103bc5fbc3c21ac86265a8fd97f708f2b705'")
assert "binding['ACTIVATION_ID']=p['turn_id']" in source
assert '3211eaaa' not in source and 'c66cf34a' not in source
(R/'run_native_resume.py').write_text(source,encoding='utf-8');py_compile.compile(str(R/'run_native_resume.py'),doraise=True)
launcher=Path(r'C:\Users\dell\src\dongbin-ai4math-workflow\scripts\run_horizon_conjecture_lab.ps1').read_bytes()
adapter=launcher.replace(b'8092',b'8193');(R/'scoped_horizon_doctor.ps1').write_bytes(adapter)
write(R/'HORIZON_DOCTOR_ADAPTER.json',{'source_sha256':sha(launcher),'scoped_sha256':sha(adapter),'change':'Only verifier endpoint 8092 -> 8193 in this new R006 copy; no shared mutation or policy override.'})
write(R/'RUNTIME_ADAPTER_PROVENANCE.json',{'prepared_at_utc':datetime.now(timezone.utc).isoformat(),'source':'R005/runtime/run_native_resume.py','source_sha256':sha(old),'result_sha256':sha(source.encode()),'copied_control_tools':hashes,'changes':'R006 input/clock/branch/task/baselines. Same exact RUN_ID and supported workspace-write/on-request/auto_review invocation; no bypass introduced.'})
print(json.dumps(record,ensure_ascii=False))
