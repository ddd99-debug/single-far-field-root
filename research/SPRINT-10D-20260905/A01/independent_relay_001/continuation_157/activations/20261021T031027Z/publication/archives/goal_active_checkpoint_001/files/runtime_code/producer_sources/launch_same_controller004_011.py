from pathlib import Path
from datetime import datetime,timezone
import sys,json,subprocess,hashlib
A=Path(__file__).resolve().parents[2];R=A/'runtime';D=R/'goal_amendment'
sys.path.insert(0,str(R));from goal_resource_guard_003 import process_time
assert process_time(13868) is None and process_time(17624) is None
assert process_time(22312)==134370311347329530
assert json.loads((R/'controller003/PROCESS_EXIT.json').read_bytes())['exit_code']==0
assert not (D/'CONTROLLER004_LAUNCH.json').exists()
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0
p=R/'native_controller_004.py';s=p.read_text(encoding='utf8')
s=s.replace("K.update(status='NATIVE_THREAD_CREATED',no_model_dispatched=True,author_thread=tid,actual_author_dispatched=False)","K.update(status='SAME_AUTHOR_CONTROL_RESUMED',no_model_dispatched=False,author_thread=tid,actual_author_dispatched=True)")
s=s.replace("status='GOAL_BOUND_ACTIVE_CONTROLLER_IDLE'","status=('GOAL_BOUND_AUTHOR_TURN_ACTIVE' if turn else 'GOAL_BOUND_CONTROLLER_IDLE')")
p.write_text(s,encoding='utf8',newline='\n')
py='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
with (R/'controller004_stdout.txt').open('x',encoding='utf8') as out,(R/'controller004_stderr.txt').open('x',encoding='utf8') as err:
 proc=subprocess.Popen([py,'-X','utf8','-B',str(p)],cwd=R,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
rec={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z',
 'pid':proc.pid,'creation_time_100ns':process_time(proc.pid),'script_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
 'same_native_thread':'01a15c73-b2bc-7573-8dbe-d658bcae0b6c',
 'old_controller003_absent':True,'native_inflight':0,'fixed_research_deadline':None,
 'script_delta_before_launch':'Correct no_model_dispatched and active/idle metadata to reflect existing native Goal continuation.'}
(D/'CONTROLLER004_LAUNCH.json').write_text(json.dumps(rec,indent=2)+'\n',encoding='utf8')
print(json.dumps(rec))

