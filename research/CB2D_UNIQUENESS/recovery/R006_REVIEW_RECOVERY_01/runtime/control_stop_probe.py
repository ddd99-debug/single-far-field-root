"""Finite independent control test. No model, thread resume, or new Goal."""
from control_rpc import *
import os,sys,hashlib
P=ROOT/'runtime/stop_probe';P.mkdir(exist_ok=True)
deadline=time.time()+5
canary=subprocess.Popen([sys.executable,'-c','import time; time.sleep(600)'],creationflags=subprocess.CREATE_NO_WINDOW)
put(P/'START.json',{'at_utc':now(),'deadline_epoch':deadline,'controller_pid':os.getpid(),'canary_pid':canary.pid,'canary_is_model':False,'goal_must_remain':'paused','reason':'Deadline fires without a mathematical main or final reply.'})
with (P/'GATE.json').open('w') as f:json.dump({'status':'OPEN_TEST_CANARY_ONLY'},f)
while time.time()<deadline:time.sleep(min(.1,max(.001,deadline-time.time())))
with (P/'GATE.json').open('w') as f:json.dump({'status':'CLOSED','at_utc':now()},f)
put(P/'GATE_READBACK.json',json.loads((P/'GATE.json').read_text()))
r=subprocess.run(['taskkill','/PID',str(canary.pid),'/T','/F'],capture_output=True)
canary.wait(timeout=5)
put(P/'OWNED_STOP.json',{'at_utc':now(),'pid':canary.pid,'returncode':r.returncode,'stdout':r.stdout.decode(errors='replace'),'stderr':r.stderr.decode(errors='replace'),'canary_exit_code':canary.returncode,'other_process_targets':[]})
c=None
try:
 c=Client('stop_probe/goal_rpc')
 before=c.request('thread/goal/get',{'threadId':GOAL})
 assert before['goal']['threadId']==GOAL and before['goal']['status']=='paused'
 response=c.request('thread/goal/set',{'threadId':GOAL,'status':'paused'})
 after=c.request('thread/goal/get',{'threadId':GOAL})
 for key in ['threadId','objective','createdAt','tokenBudget','tokensUsed','timeUsedSeconds']:
  assert before['goal'].get(key)==after['goal'].get(key),(key,before,after)
 assert after['goal']['status']=='paused'
 put(P/'GOAL_PAUSE_AND_READBACK.json',{'at_utc':now(),'before':before,'pause_response':response,'after':after,'identity_and_usage_preserved':True})
 put(P/'RESULT.json',{'at_utc':now(),'status':'PASS_LOCAL_CONTROL_TEST','gate_closed':True,'owned_nonmodel_canary_stopped':True,'same_goal_paused_readback':True,'main_final_reply_dependency':False,'scope':'Actual idempotent pause of already-paused Goal; does not test active-to-paused transition or provider-side model cancellation.'})
except Exception as e:
 put(P/'RESULT.json',{'at_utc':now(),'status':'CONTROL_BLOCKED','error':repr(e)})
finally:
 if c:c.close()
 print((P/'RESULT.json').read_text())
