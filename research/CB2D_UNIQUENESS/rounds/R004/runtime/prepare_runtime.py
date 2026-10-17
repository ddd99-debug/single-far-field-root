"""Save exact prompt and scoped native adapters before the first dispatch."""
import hashlib,json
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent; ROUND=R.parent; OLD=ROUND.parent/'R003/runtime'; G=R/'native/generation'
assert G.is_dir() and not (R/'DISPATCH_LEDGER.jsonl').exists()
def sha(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.now(timezone.utc).isoformat()
prompt=(ROUND/'input/dispatch_000.md').read_bytes()
record={'sequence':0,'round':'CB2D-R004','role':'same native main','target_RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','parent_goal_chat':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','path':'input/dispatch_000.md','bytes':len(prompt),'sha256':sha(prompt),'saved_before_dispatch_at_utc':now(),'mechanism':'native codex exec resume; exact saved UTF-8 bytes on stdin'}
(R/'DISPATCH_LEDGER.jsonl').write_text(json.dumps(record,ensure_ascii=False)+'\n',encoding='utf-8')
(G/'input').mkdir(exist_ok=True);(G/'input/dispatch_000.md').write_bytes(prompt)
(G/'runtime/SUPERVISOR_NOTICES.md').write_text('# R004 supervisor notices\n\nNo additional notice yet.\n',encoding='utf-8')
original=Path(r'C:\Users\dell\src\dongbin-ai4math-workflow\scripts\run_horizon_conjecture_lab.ps1').read_bytes()
adapter=original.replace(b'8092',b'8193')
(R/'scoped_horizon_doctor.ps1').write_bytes(adapter)
(R/'HORIZON_DOCTOR_ADAPTER.json').write_text(json.dumps({'prepared_at_utc':now(),'original_launcher_sha256':sha(original),'scoped_adapter_sha256':sha(adapter),'change':'Only literal 8092 -> owned 8193 in new copy; original launcher and shared services unchanged.'},indent=2)+'\n',encoding='utf-8')
for name in ['observe_native.py','notice_to_main.py','brief_status.py']:
    p=OLD/name
    if p.exists():(R/name).write_text(p.read_text(encoding='utf-8-sig').replace('R003','R004'),encoding='utf-8')
env=(R/'collect_environment.py').read_text(encoding='utf-8').replace("ENVIRONMENT_RECEIPTS.json","ENVIRONMENT_ACTIVATION_RECEIPTS.json")
(R/'collect_environment_activation.py').write_text(env,encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
