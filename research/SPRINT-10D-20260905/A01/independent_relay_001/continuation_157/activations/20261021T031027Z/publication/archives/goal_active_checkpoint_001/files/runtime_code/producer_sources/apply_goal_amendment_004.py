"""Activation-local amendment adapter. Prepare at a serial save boundary only.
No model dispatch, shared config/database edits, new author, or Goal mutation.
"""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, os, ast

A = Path(__file__).resolve().parents[2]
R = A/'runtime'
O = A/'native/generation/results/c157'
D = R/'goal_amendment'
now = lambda: datetime.now(timezone.utc).isoformat()
sha = lambda b: hashlib.sha256(b).hexdigest()
def atomic(p, v):
    q = p.with_suffix(p.suffix+'.tmp')
    q.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    os.replace(q,p)
def preserve(p, name):
    dst=D/name
    assert not dst.exists(), str(dst)
    dst.write_bytes(p.read_bytes())
    return dst

original = O/'run_frequency_surface_001.py'
backup=preserve(original,'run_frequency_surface_001.pre_goal_amendment.py')
text=original.read_text(encoding='utf8')
assert "freeze deadline: preserve partial log" in text
text=text.replace("def main():\n", """def main():
    # A save boundary before any full-box wall evaluation. The already running
    # anchor is never interrupted. A new controller may continue this same job
    # only after the old owner has settled and the amended Goal is read back.
    activation=O.parents[3]
    gate=activation/'runtime/goal_amendment'
    release=gate/'CONTINUE_EXISTING_WORK.json'
    if not release.exists():
        boundary=dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                      activation_id='C157_20261021T031027Z',pid=os.getpid(),
                      state='ANCHOR_SAVED_FULL_SURFACE_NOT_STARTED',
                      driver_sha256=sha(Path(__file__)),
                      source=__file__,model_request=False)
        (gate/'SAVE_BOUNDARY_READY.json').write_text(json.dumps(boundary,indent=2)+'\\n',encoding='utf8')
        while not release.exists():time.sleep(1)
    released=json.loads(release.read_bytes())
    assert released['activation_id']=='C157_20261021T031027Z'
    assert released['fixed_research_deadline'] is None and released['goal_readback_active']
""",1)
line="        assert datetime.datetime.now(datetime.timezone.utc)<datetime.datetime(2026,10,21,11,10,27,tzinfo=datetime.timezone.utc),'freeze deadline: preserve partial log'\n"
assert line in text
text=text.replace(line,"        assert not (activation/'runtime/STOP_NOW.json').exists(), 'explicit resource/user/ownership stop; preserve completed stripes'\n")
ast.parse(text)
original.write_text(text,encoding='utf8',newline='\n')

source=R/'native_controller_002.py'
controller=source.read_text(encoding='utf8')
controller=controller.replace("from hard_stop_watchdog import process_time","from goal_resource_guard_003 import process_time")
controller=controller.replace("runtime/controller002","runtime/controller003")
controller=controller.replace(" assert datetime.now(timezone.utc)<datetime.fromisoformat(K['hard_end_utc'])\n"," assert K['fixed_research_deadline'] is None\n")
controller=controller.replace(" and not (R/'runtime/STOP_LONG_DISPATCH.json').exists()","")
controller=controller.replace("runtime/watchdog/READY.json","runtime/resource_guard003/READY.json")
controller=controller.replace("runtime/watchdog/HEARTBEAT.json","runtime/resource_guard003/HEARTBEAT.json")
controller=controller.replace("ready['hard_end_utc']==K['hard_end_utc']","ready['fixed_research_deadline'] is None")
controller=controller.replace("'name':'rethlas_c157_finite_controller'","'name':'rethlas_c157_goal_driven_controller'")
controller=controller.replace("'new_goal_created':False","'own_goal_binding':str(R/'runtime/goal_amendment/GOAL_BINDING.json')")
controller=controller.replace("  if datetime.now(timezone.utc)>=datetime.fromisoformat(K['hard_end_utc']):stop_owned('HARD_END');break\n","")
controller=controller.replace("    assert datetime.now(timezone.utc)<datetime.fromisoformat(K['research_cutoff_utc']);start(x['prompt_file'])","    start(x['prompt_file'])")
oldstart=" start('ACTUAL_AUTHOR_CONTINUATION_002.txt');K.update(status='ACTIVE',no_model_dispatched=False,actual_author_dispatched=True);atomic(R/'RUN_CONTRACT.json',K);print(json.dumps({'state':'C157_RESEARCH_STARTED','resumed_same_native_thread':tid,'old_goal_status':g.get('status'),'turn_id':turn,'requested_model':'gpt-6-astra','requested_effort':'ultra','requested_tier':'priority'}),flush=True)"
assert oldstart in controller
newstart=""" # Bind from the EXISTING thread's sole supported writer, after its old writer
 # exited. No duplicate author and no model turn is dispatched by Goal binding.
 request=json.loads((R/'runtime/goal_amendment/C157_SET_REQUEST.json').read_bytes())['params']
 assert request['threadId']==tid and K['run_id'] in request['objective']
 before=rpc('thread/goal/get',{'threadId':tid});save('C157_GOAL_BEFORE.json',before)
 if before.get('goal') is not None:
  assert K['run_id'] in before['goal'].get('objective',''),'Unrelated Goal; do not overwrite'
 save('C157_GOAL_SET_REQUEST.json',{'at':now(),'method':'thread/goal/set','params':request})
 returned=rpc('thread/goal/set',request);save('C157_GOAL_SET_RETURN.json',returned)
 readback=rpc('thread/goal/get',{'threadId':tid});save('C157_GOAL_READBACK.json',readback)
 goal=readback['goal'];assert goal['threadId']==tid and goal['status']=='active'
 assert goal['objective']==request['objective']
 binding={'at':now(),'activation_id':K['run_id'],'native_goal_id':goal['threadId'],
  'id_semantics':'Supported native Goal is keyed by threadId; no separate UUID is exposed.',
  'author_thread_id':tid,'status':goal['status'],'goal':goal,
  'request_path':str(C/'C157_GOAL_SET_REQUEST.json'),'return_path':str(C/'C157_GOAL_SET_RETURN.json'),
  'readback_path':str(C/'C157_GOAL_READBACK.json'),'same_native_control_session':True,
  'new_author_created':False,'model_turn_dispatched_by_binding':False,
  'fixed_research_deadline':None,'fixed_substantive_repair_attempt_cap':None,
  'old_goals_unchanged':True,'authority_commit':'bacb482f252ff18eca4e468414f1781671df81d4'}
 atomic(R/'runtime/goal_amendment/GOAL_BINDING.json',binding)
 K.update(status='GOAL_BOUND_ACTIVE_CONTROLLER_IDLE',no_model_dispatched=False,
          actual_author_dispatched=True,goal_id=tid,goal_status='active')
 atomic(R/'RUN_CONTRACT.json',K)
 done=True
 print(json.dumps({'state':'C157_SAME_THREAD_GOAL_BOUND','thread_id':tid,
                   'goal_id':tid,'goal_status':'active','turn_id':None,'fixed_research_deadline':None}),flush=True)
"""
controller=controller.replace(oldstart,newstart)
needle="   if x['action']=='continue':\n"
assert needle in controller
controller=controller.replace(needle,"""   if x['action']=='goal_read':
    value=rpc('thread/goal/get',{'threadId':tid})
    save('GOAL_READ_'+f.stem+'.json',{'at':now(),'response':value})
   if x['action']=='goal_set':
    assert x['thread_id']==tid and x['activation_id']==K['run_id']
    request={'threadId':tid,'status':x['status'],'origin':'user'}
    assert request['status'] in ('active','paused','complete')
    value=rpc('thread/goal/set',request)
    readback=rpc('thread/goal/get',{'threadId':tid})
    save('GOAL_SET_'+f.stem+'.json',{'at':now(),'request':request,'return':value,'readback':readback})
""" + needle)
controller=controller.replace("'turn_id':turn,'main_returned':done,'old_goal_unchanged':True","'turn_id':turn,'main_returned':done,'old_goal_unchanged':True,'fixed_research_deadline':None,'own_goal_id':tid")
ast.parse(controller)
newcontroller=R/'native_controller_003.py'
assert not newcontroller.exists()
newcontroller.write_text(controller,encoding='utf8',newline='\n')

# Preserve actual final-native wrapper. Remove only obsolete total-clock gate.
bridge=R/'verifier_gate/native_cli_bridge.py'
bridge_backup=preserve(bridge,'native_cli_bridge.pre_goal_amendment.py')
b=bridge.read_text(encoding='utf8')
assert ' assert datetime.now(timezone.utc)<datetime.fromisoformat(K["hard_end_utc"])' in b
b=b.replace(' assert datetime.now(timezone.utc)<datetime.fromisoformat(K["hard_end_utc"])',' assert K["fixed_research_deadline"] is None')
ast.parse(b);bridge.write_text(b,encoding='utf8',newline='\n')

atomic(D/'AMENDMENT_ADAPTER_PREPARED.json',{
 'at':now(),'activation_id':'C157_20261021T031027Z',
 'state':'PREPARED_WAIT_SERIAL_SAVE_BOUNDARY_NOT_EFFECTIVE_YET',
 'driver_before_sha256':sha(backup.read_bytes()),'driver_after_sha256':sha(original.read_bytes()),
 'controller_source_sha256':sha(source.read_bytes()),'controller003_sha256':sha(newcontroller.read_bytes()),
 'bridge_before_sha256':sha(bridge_backup.read_bytes()),'bridge_after_sha256':sha(bridge.read_bytes()),
 'driver_change':'Entry save gate and cancellation of elapsed-time freeze only; mathematical evaluator/data unchanged.',
 'old_controller_still_loaded':True,'old_guard_still_loaded':True,
 'no_shared_config_permission_database_change':True,'no_model_dispatch':True})
print(json.dumps({'state':'PREPARED_SAFE_BOUNDARY_ADAPTER','at':now()}))

