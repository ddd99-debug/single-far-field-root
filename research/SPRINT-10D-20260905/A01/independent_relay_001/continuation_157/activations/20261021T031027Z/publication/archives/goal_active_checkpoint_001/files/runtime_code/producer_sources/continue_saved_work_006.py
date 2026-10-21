"""Launch exactly one already-authored nonmodel serial job after successful Goal readback."""
from pathlib import Path
from datetime import datetime,timezone
import sys,json,os,subprocess,time,hashlib
A=Path(__file__).resolve().parents[2];R=A/'runtime';D=R/'goal_amendment';O=A/'native/generation/results/c157'
sys.path.insert(0,str(R));from goal_resource_guard_003 import process_time
now=lambda:datetime.now(timezone.utc).isoformat()
def atomic(p,v):
 q=p.with_suffix(p.suffix+'.tmp');q.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(q,p)
assert not (D/'CONTINUATION_COMPUTATION_LAUNCH.json').exists()
b=json.loads((D/'GOAL_BINDING.json').read_bytes())
assert b['activation_id']=='C157_20261021T031027Z' and b['status']=='active'
assert b['fixed_research_deadline'] is None
for pid in (46320,50604,50968,19040,28040):assert process_time(pid) is None
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
assert reg['native_verifications_inflight']==0
assert not (O/'FREQUENCY_SURFACE_RUN_001.jsonl').exists()
atomic(D/'CONTINUE_EXISTING_WORK.json',{'at':now(),'activation_id':b['activation_id'],
 'goal_id':b['native_goal_id'],'goal_readback_active':True,'fixed_research_deadline':None,
 'preserve_anchor':True,'no_repeat_fit':True,'same_frozen_input_sha256':'fa372deb500f78a7bbcb54513bd92edb05ef76d9464f57ef262f5e6c0d9986c5'})
py='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
script=O/'serial_full_after_goal_002.py'
with (R/'full_serial002_stdout.txt').open('x',encoding='utf8') as out,(R/'full_serial002_stderr.txt').open('x',encoding='utf8') as err:
 p=subprocess.Popen([py,'-X','utf8','-B',str(script)],cwd=O,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
identity={'pid':p.pid,'creation_time_100ns':process_time(p.pid),'kind':'owned_serial_computation_no_model',
 'script':str(script),'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest()}
assert identity['creation_time_100ns'] is not None
reg['roles'].append({'role':'computation','model_role':False,'state':'active','owned_processes':[identity]})
atomic(R/'ROLE_REGISTRY.json',reg)
atomic(D/'CONTINUATION_COMPUTATION_LAUNCH.json',{'at':now(),'activation_id':b['activation_id'],
 'goal_id':b['native_goal_id'],'process':identity,'new_author':False,'model_requests':0,
 'old_anchor_and_point_certificates_retained':True,'repeated_evaluations':0})
print(json.dumps({'state':'FULL_J5_SERIAL_CONTINUED','identity':identity,'goal_id':b['native_goal_id']}))

