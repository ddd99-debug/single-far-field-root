"""C145 existing-byte resource stop relay. No model or network calls."""
from pathlib import Path
from datetime import datetime,timezone
import json,os,time
from hard_stop_watchdog import process_time
A=Path(__file__).resolve().parents[1]; R=A/'runtime'; K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
D=R/'resource_stop_relay'; D.mkdir(exist_ok=True)
def now(): return datetime.now(timezone.utc).isoformat()
def save(p,v):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,indent=2)+'\n',encoding='utf8');os.replace(t,p)
assert K['run_id']=='C145_20261017T013338Z'
save(D/'READY.json',{'at':now(),'activation_id':K['run_id'],'pid':os.getpid(),'creation_time_100ns':process_time(os.getpid()),'purpose':'relay existing controller resource/error stop to the already running activation-only watchdog and archiver','model_calls':0,'network_calls':0})
while True:
 if (A/'publication/FINAL_ARCHIVE_DONE.json').exists() or (R/'watchdog/CLOSED.json').exists() or (R/'watchdog/HARD_STOP_RESULT.json').exists():
  save(D/'CLOSED.json',{'at':now(),'reason':'activation terminal gate observed','model_calls':0});break
 p=R/'controller/STOP_EVIDENCE.json'
 if p.exists():
  s=json.loads(p.read_bytes())
  if s.get('reason') in ('CONFIRMED_RESOURCE_RESERVE_OR_EPOCH_BOUNDARY','CONTROLLER_ERROR'):
   gate=R/'STOP_NOW.json'
   value={'at':now(),'activation_id':K['run_id'],'reason':s['reason'],'source':'controller/STOP_EVIDENCE.json','nonmodel_relay':True,'existing_owned_watchdog_only':True}
   if not gate.exists():save(gate,value)
   save(D/'TRIGGERED.json',value)
   break
 time.sleep(5)

