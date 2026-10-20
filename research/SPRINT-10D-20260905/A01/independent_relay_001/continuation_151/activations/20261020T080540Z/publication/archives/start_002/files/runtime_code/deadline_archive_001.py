"""Owned nonmodel closeout: archive existing bytes after the activation hard-stop.
No model calls, no theorem reassessment, no retries of unknown remote mutations.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,os,subprocess,time
from hard_stop_watchdog import process_time
A=Path(__file__).resolve().parents[1];R=A/'runtime';P=A/'publication'
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());D=R/'deadline_archive';D.mkdir(exist_ok=True)
py='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
helper=P/'archive_nonmodel_001.py'
def now():return datetime.now(timezone.utc).isoformat()
def save(path,value):path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
assert K['run_id']=='C151_20261020T080540Z' and helper.is_file()
save(D/'READY.json',{'at':now(),'pid':os.getpid(),'creation_time_100ns':process_time(os.getpid()),'activation_id':K['run_id'],'hard_end_utc':K['hard_end_utc'],'trigger':'watchdog HARD_STOP_RESULT; existing-byte archive only','does_not_start_model':True,'remote_conflict_policy':'fail closed; no blind mutation retry'})
try:
 while True:
  if (P/'FINAL_ARCHIVE_DONE.json').exists():
   save(D/'CLOSED.json',{'at':now(),'reason':'manual final archive already acknowledged','model_calls':0});break
  if (R/'watchdog/HARD_STOP_RESULT.json').exists():
   time.sleep(15)
   stop=R/'controller/STOP_EVIDENCE.json'
   if not stop.exists():
    stop.parent.mkdir(exist_ok=True)
    reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
    with stop.open('x',encoding='utf8') as f:
     json.dump({'at':now(),'generator':'NONMODEL','reason':'watchdog stop result observed','activation_id':K['run_id'],'registered_roles':[{k:r.get(k) for k in ('role','thread_id','state')}for r in reg['roles']],'provider_cancellation':'UNKNOWN','old_goal_mutated':False,'mathematical_summary_generated':False,'no_next_round':True},f,indent=2)
   label='deadline_stop_001'
   assert not (P/'snapshots'/label).exists(),'Existing closeout attempt requires reconciliation; do not duplicate'
   for mode,args in [('snapshot',['--stop']),('prepare',[]),('publish',['--write'])]:
    log=D/(mode+'.log')
    with log.open('wb') as f:r=subprocess.run([py,'-X','utf8','-B',str(helper),mode,'--label',label]+args,stdout=f,stderr=subprocess.STDOUT)
    assert r.returncode==0,'Archive '+mode+' failed; inspect preserved exact log, no automatic retry'
   last=json.loads((P/'LAST_PUBLICATION.json').read_bytes())
   save(P/'FINAL_ARCHIVE_DONE.json',{'at':now(),'generator':'NONMODEL','head':last['head'],'readback_file':last['readback_file'],'model_calls':0,'all_model_or_provider_processes_closed':'SEE_STOP_EVIDENCE_NOT_INFERRED','mathematical_status':'NOT_REASSESSED'})
   save(D/'CLOSED.json',{'at':now(),'reason':'existing bytes published and read back','head':last['head'],'model_calls':0});break
  time.sleep(5)
except Exception as e:
 save(D/'FAILURE.json',{'at':now(),'error':str(e),'model_calls':0,'no_automatic_retry':True})
 raise
