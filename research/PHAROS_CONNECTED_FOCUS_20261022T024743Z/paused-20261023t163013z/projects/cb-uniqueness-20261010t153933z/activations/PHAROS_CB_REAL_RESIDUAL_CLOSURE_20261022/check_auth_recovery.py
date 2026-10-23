"""Documentary recovery check: owned processes and actual successful research calls; no credential access."""
import json, subprocess, hashlib
from pathlib import Path
from datetime import datetime, timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2]
act=root/'activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022'
p=act/'AUTH_RECOVERY_20261023T1146.json';record=json.loads(p.read_text())
roster=json.loads((act/'parallel24_roster.json').read_text())
observed=datetime.now(timezone.utc).isoformat();rows=[]
for failed in record['failed_launches']:
    h=next(x for x in roster['helpers'] if x['actor']==failed['actor'])
    assert h['retry_of_stem']==failed['stem']
    oldlog=Path(failed['native_log'])
    assert hashlib.sha256(oldlog.read_bytes()).hexdigest()==failed['log_sha256']
    prompt=act/(h['stem']+'.txt')
    assert hashlib.sha256(prompt.read_bytes()).hexdigest()==failed['previous_prompt_sha256']
    lines=(act/(h['stem']+'.launch.log')).read_text().splitlines()
    logs=[x.split('[pharos sub] log:',1)[1].strip() for x in lines if '[pharos sub] log:' in x]
    log=Path(logs[-1]);assert log.parent.parent==root/'subagents'/h['actor']
    body=log.read_text(errors='replace')
    pid=(act/(h['stem']+'.pid')).read_text().strip()
    proc=subprocess.run(['ps','-p',pid,'-o','pid=,ppid=,stat=,comm='],capture_output=True,text=True).stdout.strip()
    children=subprocess.run(['pgrep','-P',pid],capture_output=True,text=True).stdout.split()
    ok=bool(proc) and not proc.split()[2].startswith('Z') and body.count('succeeded in')>0 and body.count('401 Unauthorized')==0 and body.count('Missing bearer')==0
    rows.append({'actor':h['actor'],'launcher_pid':int(pid),'owned_process':proc,'direct_children':[int(x) for x in children],'native_log':str(log),'log_bytes':log.stat().st_size,'log_modified_utc':datetime.fromtimestamp(log.stat().st_mtime,timezone.utc).isoformat(),'successful_research_tool_results':body.count('succeeded in'),'tool_exec_markers':body.count('\nexec\n'),'unauthorized_occurrences':body.count('401 Unauthorized'),'missing_bearer_occurrences':body.count('Missing bearer'),'same_home_same_task':True,'failed_log_unchanged':True,'authenticated_research_activity_confirmed':ok})
record.setdefault('activity_observations',[]).append({'timestamp_utc':observed,'actors':rows})
if all(x['authenticated_research_activity_confirmed'] for x in rows):
    record.update(state='RECOVERED_ACTUAL_AUTHENTICATED_RESEARCH_CONFIRMED',research_activity_confirmed_utc=observed,recovered_actors=[x['actor'] for x in rows])
else:record.update(state='RECOVERY_INCOMPLETE_CHECK_ACTIVITY')
atomic_write(p,json.dumps(record,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'state':record['state'],'time_utc':observed,'actors':rows},ensure_ascii=False,indent=2))
