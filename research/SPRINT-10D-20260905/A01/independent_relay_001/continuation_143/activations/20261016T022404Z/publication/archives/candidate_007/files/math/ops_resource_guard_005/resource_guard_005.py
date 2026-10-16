"""Activation-local nonmodel resource gate; reads existing quota evidence only."""
from pathlib import Path
from datetime import datetime,timezone
import json,os,time
from hard_stop_watchdog import process_time
A=Path(__file__).resolve().parents[1];R=A/'runtime';O=R/'resource_guard_005'
M=A/'native/generation/results/c143/ops_resource_guard_005'
K=json.loads((A/'RUN_CONTRACT.json').read_bytes())
O.mkdir(exist_ok=True);M.mkdir(exist_ok=True)
def now():return datetime.now(timezone.utc).isoformat()
def save(name,value):
 raw=(json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode()
 (O/name).write_bytes(raw)
 fence=chr(96)*3
 (M/(name+'.md')).write_text('# Nonmodel resource guard evidence\n\n'+fence+'json\n'+raw.decode()+fence+'\n',encoding='utf8')
assert K['run_id']=='C143_20261016T022404Z'
save('READY.json',{'at':now(),'pid':os.getpid(),'creation_time_100ns':process_time(os.getpid()),'activation':K['run_id'],'threshold_remaining_percent':K['quota_stop_remaining_percent'],'new_model_requests':0,'source':'existing selected native quota records only','unchanged_hard_end':K['hard_end_utc'],'shared_services_changed':False})
try:
 while True:
  if (R/'WATCHDOG_CLOSE.json').exists() or (A/'publication/FINAL_ARCHIVE_DONE.json').exists():
   save('CLOSED.json',{'at':now(),'reason':'activation closing or final archive acknowledged','model_requests':0});break
  if (R/'STOP_NOW.json').exists():
   save('CLOSED.json',{'at':now(),'reason':'existing stop gate observed','model_requests':0});break
  dirs=[R/'controller']+sorted(R.glob('controller_recovery_[0-9][0-9][0-9]'))
  active=next((p for p in reversed(dirs) if (p/'ACTUAL_THREAD_RESUME_PUBLIC.json').exists()),R/'controller')
  qp=active/'LATEST_QUOTA.json'
  if qp.exists():
   try:q=json.loads(qp.read_bytes())
   except (OSError,ValueError):time.sleep(2);continue
   hit=(isinstance(q.get('remaining_percent'),(int,float)) and q['remaining_percent']<=K['quota_stop_remaining_percent']) or q.get('ordinary_usage_allowed') is False
   st=active/'STOP_EVIDENCE.json'
   if st.exists():
    try:hit=hit or json.loads(st.read_bytes()).get('reason')=='CONFIRMED_RESOURCE_OR_EPOCH_BOUNDARY'
    except (OSError,ValueError):pass
   if hit:
    gate={'at':now(),'activation_id':K['run_id'],'reason':'NONMODEL_CONFIRMED_RESOURCE_GATE','generator':'NONMODEL','source':str(qp),'quota':q,'model_requests':0,'provider_cancellation':'UNKNOWN'}
    try:
     with (R/'STOP_NOW.json').open('x',encoding='utf8') as f:json.dump(gate,f,indent=2)
    except FileExistsError:pass
    save('STOP_TRIGGERED.json',gate);break
  if datetime.now(timezone.utc)>=datetime.fromisoformat(K['hard_end_utc']):
   save('CLOSED.json',{'at':now(),'reason':'fixed deadline authority belongs to existing watchdog','model_requests':0});break
  time.sleep(3)
except Exception as e:
 save('FAILURE.json',{'at':now(),'error':str(e),'no_model_call_or_retry':True});raise

