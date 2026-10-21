"""Adapt the sole controller to OBSERVED native Goal automatic continuation.
No second author or blind turn/start. Existing Goal counters are retained.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,ast
A=Path(__file__).resolve().parents[2];R=A/'runtime';D=R/'goal_amendment'
p=R/'native_controller_003.py';s=p.read_text(encoding='utf8')
s=s.replace("runtime/controller003","runtime/controller004")
s=s.replace(" out=rpc('thread/resume',"," tid=K['author_thread']\n out=rpc('thread/resume',",1)
old=""" save('C157_GOAL_SET_REQUEST.json',{'at':now(),'method':'thread/goal/set','params':request})
 returned=rpc('thread/goal/set',request);save('C157_GOAL_SET_RETURN.json',returned)
 readback=rpc('thread/goal/get',{'threadId':tid});save('C157_GOAL_READBACK.json',readback)
"""
assert old in s
new=""" if before.get('goal') is None or before['goal']['status']!='active' or before['goal']['objective']!=request['objective']:
  save('C157_GOAL_SET_REQUEST.json',{'at':now(),'method':'thread/goal/set','params':request})
  returned=rpc('thread/goal/set',request);save('C157_GOAL_SET_RETURN.json',returned)
 else:
  save('C157_GOAL_REUSED.json',{'at':now(),'goal_id':tid,'no_mutation':True,'native_status':'active'})
 readback=rpc('thread/goal/get',{'threadId':tid});save('C157_GOAL_READBACK.json',readback)
"""
s=s.replace(old,new)
s=s.replace("'request_path':str(C/'C157_GOAL_SET_REQUEST.json'),'return_path':str(C/'C157_GOAL_SET_RETURN.json'),",
 "'original_creation_request_path':str(R/'runtime/controller003/C157_GOAL_SET_REQUEST.json'),'original_creation_return_path':str(R/'runtime/controller003/C157_GOAL_SET_RETURN.json'),")
s=s.replace("'model_turn_dispatched_by_binding':False","'native_goal_may_auto_continue_same_thread':True,'explicit_duplicate_turn_start':False")
s=s.replace("atomic(R/'runtime/goal_amendment/GOAL_BINDING.json',binding)",
 "atomic(R/'runtime/goal_amendment/GOAL_BINDING_004.json',binding)")
s=s.replace(" done=True\n print(json.dumps({'state':'C157_SAME_THREAD_GOAL_BOUND'",
 " done=turn is None\n print(json.dumps({'state':'C157_SAME_THREAD_GOAL_BOUND'")
# Do not overwrite known turn state or auto-start. After goal response, a native
# continuation may already be active. Commands steer that actual turn.
old="""   if x['action']=='continue':
    start(x['prompt_file'])
"""
assert old in s
new="""   if x['action']=='continue':
    # Native Goal can already have started the SAME author's continuation.
    # Reuse that turn instead of treating it as an error or duplicating work.
    if turn:
     prompt=(R/x['prompt_file']).read_text(encoding='utf8')
     value=rpc('turn/steer',{'threadId':tid,'expectedTurnId':turn,'input':[{'type':'text','text':prompt}]})
     save('CONTINUATION_STEER_'+f.stem+'.json',{'at':now(),'thread_id':tid,'turn_id':turn,
      'prompt_file':x['prompt_file'],'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest(),
      'return':value,'native_goal_existing_turn':True,'duplicate_turn_started':False})
    else:
     start(x['prompt_file'])
"""
s=s.replace(old,new)
target=R/'native_controller_004.py';assert not target.exists();ast.parse(s);target.write_text(s,encoding='utf8',newline='\n')
record={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z',
 'goal_id':'01a15c73-b2bc-7573-8dbe-d658bcae0b6c',
 'observed_native_behavior':'thread/goal/set active automatically started same-thread turn 01a15cc1-55cd-73d1-b59d-6842e6bbb122 at 04:38:56.735414 UTC.',
 'correction_to_initial_binding':'model_turn_dispatched_by_binding=false was too broad. The client sent no explicit turn/start, but the native Goal did auto-continue the same author.',
 'old_controller_error':'Root continue command hit turn-is-None assertion; no second turn/start was sent. Existing native turn was interrupted by generic error handler; all logs retained.',
 'old_owned_process_exit':'controller003/PROCESS_EXIT.json app-server exit 0',
 'new_behavior':'Controller004 reuses own existing Goal; receives automatic turns and steers current one. No new Goal/author/activation, no fixed deadline, no permissions change.',
 'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'controller004_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),
 'math_state':'Anchor .469 subbox saved, full J5 surface not started.'}
(D/'NATIVE_GOAL_AUTO_CONTINUATION_CORRECTION_010.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print(json.dumps(record))

