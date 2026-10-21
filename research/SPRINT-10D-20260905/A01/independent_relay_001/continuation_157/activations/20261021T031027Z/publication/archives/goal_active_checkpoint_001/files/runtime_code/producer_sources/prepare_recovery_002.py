from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_157/activations/20261021T031027Z");R=A/'runtime'
sys.path.insert(0,str(R))
from hard_stop_watchdog import process_time
K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
assert K['run_id']=='C157_20261021T031027Z'
assert datetime.now(timezone.utc)<datetime.fromisoformat(K['hard_end_utc'])
old=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
assert old['native_verifications_inflight']==0
assert old['roles'][0]['thread_id']=='01a15c73-b2bc-7573-8dbe-d658bcae0b6c'
assert all(process_time(p['pid'])!=p['creation_time_100ns'] for r in old['roles'] for p in r.get('owned_processes',[])), 'Old owned process still active'
assert json.loads((R/'controller/MAIN_LAST_RETURN.json').read_bytes())['turn']['status']=='interrupted'
src=(R/'native_controller_001.py').read_text()
src=src.replace("C=R/'runtime/controller';","C=R/'runtime/controller002';")
src=src.replace("K['weekly_remaining_before']=qr['remaining_percent'];K['week_resets_at']=qr['resets_at'];atomic(R/'RUN_CONTRACT.json',K)", "assert abs(qr['resets_at']-K['week_resets_at'])<=300;K['last_recovery_remaining']=qr['remaining_percent'];atomic(R/'RUN_CONTRACT.json',K)")
src=src.replace("out=rpc('thread/start',{'model':", "out=rpc('thread/resume',{'threadId':'01a15c73-b2bc-7573-8dbe-d658bcae0b6c','model':")
src=src.replace("start('ACTUAL_MAIN_PROMPT.txt')", "start('ACTUAL_AUTHOR_CONTINUATION_002.txt')")
src=src.replace("'new_native_thread':tid", "'resumed_same_native_thread':tid")
src=src.replace("save('ACTUAL_THREAD_START_PUBLIC.json',safe)", "save('ACTUAL_THREAD_RESUME_PUBLIC.json',safe)")
original="v=rpc('turn/steer',{'threadId':tid,'expectedTurnId':turn,'input':[{'type':'text','text':x['text']}]});save('STEER_'+f.stem+'.json',{'at':now(),'return':v})"
repaired="""try:
     v=rpc('turn/steer',{'threadId':tid,'expectedTurnId':turn,'input':[{'type':'text','text':x['text']}]});save('STEER_'+f.stem+'.json',{'at':now(),'return':v})
    except RuntimeError as exc:
     if 'no active turn to steer' not in str(exc):raise
     save('UNDELIVERED_'+f.stem+'.json',{'at':now(),'reason':str(exc),'command':f.name,'do_not_restart_automatically':True})"""
assert original in src
src=src.replace(original,repaired)
compile(src,str(R/'native_controller_002.py'),'exec')
(R/'native_controller_002.py').write_text(src,encoding='utf8')
prompt="""Resume the SAME C157 author thread and activation after the explicit permission cancellation. T0 and hard stop are unchanged: 2026-10-21T03:10:27.046261Z through 13:10:27.046261Z. This is not new research authorization outside C157.
Actual interrupted turn: 01a15c73-b900-78d2-9004-70160e265a09. Your ProcessPool attempt encountered WinError5 at process pipe creation. Coordinator cancelled request20 for unsandboxed retry. Preserve that genuine permission refusal and failed stdout/stderr. Do not retry ProcessPool, change permissions/sandbox, use thread/pipe tricks, or another host for that denied operation.
Proceed with the already authorized SERIAL numerical evaluation from the exact 83-stripe prefix in SURFACE_RUN_002.jsonl, using unchanged evaluation function and separate new resume driver/log. Verify all 384 unique stripe indices before final certificate. This is a different permitted serial operation, not a retry outside the sandbox. All children from the exited owned job were stopped; first check files/progress and start only one serial checker.
Finish the required actual C156 body reading lines1-1517 and record it. All coordinator exact scripts/notes are under data/c157.coordinator; exact point result has Re>9/10 for the fixed approximate field ONLY.
First finish continuous surface and physical subbox certificate. Then continue the previously supplied same-route frequency-polynomial full-box plan if a substantive feasible step exists; do not relabel a tiny subbox as full A157. Native final verification remains coordinator-only, at most one; do not spawn/delegate.
The controller had a race after cancellation: a pending steer reached a turn already interrupted, and it exited with no active turn to steer. That is a recorded client lifecycle error, not mathematical rejection. Same native context has now been legitimately resumed; no Goal or shared configuration was changed.
"""
(A/'ACTUAL_AUTHOR_CONTINUATION_002.txt').write_text(prompt,encoding='utf8')
rec={'at':datetime.now(timezone.utc).isoformat(),'activation_id':K['run_id'],'same_thread':old['roles'][0]['thread_id'],'T0_unchanged':K['T0_utc'],'deadline_unchanged':K['hard_end_utc'],'old_owned_processes_confirmed_not_running':True,'permission_rejection_respected':True,'controller_sha256':hashlib.sha256(src.encode()).hexdigest(),'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest(),'new_goal':False,'reason':'Resume same author context for previously allowed serial computation after cancelled unsandboxed request; preserve original logs.'}
(R/'RECOVERY_002_PREPARE.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(rec))
