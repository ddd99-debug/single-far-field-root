import hashlib,json,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;ROUND=R.parent;G=R/'native/generation'
assert not (R/'DISPATCH_LEDGER.jsonl').exists()
prompt=(ROUND/'input/dispatch_000.md').read_bytes()
record={'sequence':0,'round':'CB2D-R003-20261016','role':'same native main M','target_RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','parent_goal_chat':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','path':'input/dispatch_000.md','bytes':len(prompt),'sha256':hashlib.sha256(prompt).hexdigest(),'saved_before_dispatch_at_utc':datetime.now(timezone.utc).isoformat(),'mechanism':'codex exec resume with exact saved UTF-8 bytes on stdin; no new main'}
(R/'DISPATCH_LEDGER.jsonl').write_text(json.dumps(record,ensure_ascii=False)+'\n',encoding='utf-8')
(G/'input').mkdir(exist_ok=True)
(G/'input/dispatch_000.md').write_bytes(prompt)
(G/'runtime/SUPERVISOR_NOTICES.md').write_text('# R003 supervisor notices\n\nNo new notice yet.\n',encoding='utf-8')
original=Path(r'C:\Users\dell\src\dongbin-ai4math-workflow\scripts\run_horizon_conjecture_lab.ps1').read_bytes()
local=(R/'scoped_horizon_doctor.ps1').read_bytes()
receipt={'prepared_at_utc':datetime.now(timezone.utc).isoformat(),'original_launcher_sha256':hashlib.sha256(original).hexdigest(),'scoped_adapter_sha256':hashlib.sha256(local).hexdigest(),'change':'Only read-only doctor health reference 8092 -> this round-owned 8193, in a new local copy. No original changes.','original_default_doctor_attempt':{'ended_at_utc':'2026-10-16T11:22:13Z','time_precision_note':'Approximate supervisor observation after tools returned; not fabricated exact process start/finish.','exit_code':1,'actual_error':'Invoke-RestMethod, installed launcher line 75, http://127.0.0.1:8092/health: connection actively refused.','shared_service_actions':[]},'original_error_log_sha256':None}
previous=R/'HORIZON_DOCTOR.txt'
if previous.exists():
    shutil.copyfile(previous,R/'HORIZON_DOCTOR_INITIAL_FAILURE.txt')
    receipt['original_error_log_sha256']=hashlib.sha256(previous.read_bytes()).hexdigest()
(R/'HORIZON_DOCTOR_ADAPTER.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
cmd=['git','-C',r'G:\AI4Math\horizon-conjecture-lab\.lake\packages\mathlib','rev-parse','HEAD']
out=subprocess.run(cmd,capture_output=True)
(R/'MATHLIB_REVISION_OBSERVATION.json').write_text(json.dumps({'observed_at_utc':datetime.now(timezone.utc).isoformat(),'argv':cmd,'returncode':out.returncode,'stdout':out.stdout.decode(errors='replace'),'stderr':out.stderr.decode(errors='replace'),'mutations':[]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert out.returncode==0
print(json.dumps(record,ensure_ascii=False))
