"""Independent deadline closer, confined to this recovery's registered processes."""
from control_rpc import *
import os,msvcrt,socket
R=ROOT/'runtime';clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
def atomic(name,obj):
 p=R/name;t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');os.replace(t,p)
def locked():
 f=(R/'DISPATCH.lock').open('a+b');f.seek(0);f.write(b'0');f.flush();f.seek(0);msvcrt.locking(f.fileno(),msvcrt.LK_LOCK,1);return f
def unlock(f):f.seek(0);msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1);f.close()
def stop_registered():
 receipts=[]
 for file in sorted((R/'owned').glob('*.json')):
  entry=json.loads(file.read_text(encoding='utf-8'));pid=entry['pid']
  # Only recovery launchers registered under the dispatch lock can be targeted.
  cmd="$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(pid)+"'; if ($null -eq $p) { [pscustomobject]@{present=$false} | ConvertTo-Json -Compress } else { [pscustomobject]@{present=$true;pid=$p.ProcessId;command=$p.CommandLine;created=$p.CreationDate.ToUniversalTime().ToString('o')} | ConvertTo-Json -Compress }"
  obs=subprocess.run(['powershell','-NoProfile','-Command',cmd],capture_output=True,timeout=10)
  raw=obs.stdout.decode('utf-8-sig',errors='replace');state=json.loads(raw)
  receipt={'entry':entry,'observation':state,'observed_at_utc':now(),'action':'already_absent'}
  if state['present']:
   if state.get('created')!=entry['created'] or str(ROOT).lower() not in state.get('command','').lower():
    receipt['action']='REFUSED_IDENTITY_MISMATCH'
   else:
    kill=subprocess.run(['taskkill','/PID',str(pid),'/T','/F'],capture_output=True,timeout=15)
    receipt.update(action='taskkill_owned_tree',returncode=kill.returncode,stdout=kill.stdout.decode(errors='replace'),stderr=kill.stderr.decode(errors='replace'),stop_at_utc=now())
  receipts.append(receipt)
 return receipts
client=None
try:
 client=Client('production_goal_rpc')
 before=client.request('thread/goal/get',{'threadId':GOAL})
 assert before['goal']['status']=='paused' and before['goal']['threadId']==GOAL
 put(R/'WATCHDOG_ARMED.json',{'at_utc':now(),'pid':os.getpid(),'activation_id':clock['activation_id'],'deadline_epoch':clock['hard_end_epoch'],'deadline_utc':clock['hard_end_utc'],'goal':before,'main_final_reply_required':False,'allowed_goal_mutation':'status-only paused','model_tasks_at_arm':[]})
 while time.time()<clock['hard_end_epoch'] and not (R/'EARLY_CLOSE_REQUEST.json').exists():time.sleep(.25)
 reason='hard_deadline' if time.time()>=clock['hard_end_epoch'] else 'early_delivery_close'
 lock=locked()
 try:
  atomic('DISPATCH_GATE.json',{'status':'CLOSED','at_utc':now(),'reason':reason,'activation_id':clock['activation_id']})
  gate=json.loads((R/'DISPATCH_GATE.json').read_text(encoding='utf-8'))
 finally:unlock(lock)
 put(R/'DEADLINE_GATE_READBACK.json',gate)
 # Stop local model execution before any potentially delayed Goal RPC.
 stop=stop_registered();put(R/'DEADLINE_OWNED_STOP.json',{'at_utc':now(),'receipts':stop,'provider_cancellation':'UNKNOWN unless a separate native protocol interruption receipt exists','other_project_targets':[]})
 response=client.request('thread/goal/set',{'threadId':GOAL,'status':'paused'})
 after=client.request('thread/goal/get',{'threadId':GOAL})
 assert after['goal']['threadId']==GOAL and after['goal']['status']=='paused'
 assert after['goal']['createdAt']==before['goal']['createdAt'] and after['goal']['objective']==before['goal']['objective']
 put(R/'DEADLINE_GOAL_PAUSE_READBACK.json',{'at_utc':now(),'reason':reason,'pause_return':response,'readback':after,'identity_preserved':True})
 put(R/'WATCHDOG_FINISHED.json',{'at_utc':now(),'reason':reason,'goal_status':'paused','gate_status':'CLOSED','self_exit':True})
except Exception as e:
 atomic('DISPATCH_GATE.json',{'status':'CLOSED','at_utc':now(),'reason':'controller_error'})
 try:receipts=stop_registered()
 except Exception as stop_error:receipts=[{'error':repr(stop_error)}]
 put(R/'WATCHDOG_ERROR.json',{'at_utc':now(),'error':repr(e),'owned_stop_attempts':receipts})
finally:
 if client:client.close()
