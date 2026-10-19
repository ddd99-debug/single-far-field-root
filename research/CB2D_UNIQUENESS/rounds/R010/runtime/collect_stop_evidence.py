"""Observe only this R010 activation after independent close; never stop shared services."""
from pathlib import Path
import json,subprocess,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'runtime'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,o):
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
clock=read(RT/'RUN_CLOCK.json')
gate=read(RT/'DEADLINE_GATE_READBACK.json')
pause=read(RT/'DEADLINE_GOAL_PAUSE_READBACK.json')
finished=read(RT/'WATCHDOG_FINISHED.json')
assert gate['status']=='CLOSED' and finished['goal_status']=='paused'
goal=pause['readback']['goal']
assert goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b' and goal['status']=='paused' and pause['identity_preserved']
rows=[]
for d in sorted((RT/'dispatches').iterdir()):
 if not (d/'DISPATCH.json').is_file():continue
 dispatch=read(d/'DISPATCH.json')
 completion=read(d/'COMPLETION.json') if (d/'COMPLETION.json').is_file() else None
 obs=read(d/'PUBLIC_OBSERVATION.json') if (d/'PUBLIC_OBSERVATION.json').is_file() else {}
 rows.append({'stage':d.name,'role':dispatch['role'],'completion':completion,'public_lifecycle':obs.get('lifecycle',[]),'thread_ids':obs.get('thread_ids',[])})
owned_ids=[]
for p in sorted((RT/'owned').glob('*.json')):owned_ids.append(read(p)['pid'])
for p in sorted((RT/'dispatches').glob('*/PROCESS.json')):owned_ids.append(read(p)['pid'])
for p in sorted(RT.glob('*rpc/PROCESS.json')):owned_ids.append(read(p)['pid'])
for p in [RT/'control_probe_read/PROCESS.json',RT/'WATCHDOG_ARMED.json']:
 if p.exists():owned_ids.append(read(p)['pid'])
ids=','.join(str(i) for i in sorted(set(owned_ids)))
root_literal=str(ROOT).replace("'","''")
ps="$r010Ids=@("+ids+"); $r010Root='"+root_literal+"'; $r010Rows=@(Get-CimInstance Win32_Process | Where-Object { ($r010Ids -contains [int]$_.ProcessId) -or ($_.CommandLine -and $_.CommandLine.Contains($r010Root) -and ($_.Name -match '^(codex|python|pythonw)\\.exe$')) } | ForEach-Object { [pscustomobject]@{pid=$_.ProcessId;parent_pid=$_.ParentProcessId;name=$_.Name;created=$_.CreationDate.ToUniversalTime().ToString('o');command=$_.CommandLine} }); ConvertTo-Json -InputObject $r010Rows -Depth 4 -Compress"
cmd=subprocess.run(['powershell','-NoProfile','-Command',ps],capture_output=True,timeout=20)
cmd.check_returncode();processes=json.loads(cmd.stdout.decode('utf-8-sig'))
# The collector itself is a task-owned Python process, not a research/model role.
own_control=[p for p in processes if 'collect_stop_evidence.py' in (p.get('command') or '')]
remaining=[p for p in processes if p not in own_control]
normal_all=all(x['completion'] and x['completion']['exit_code']==0 and x['completion']['final_exists'] and any(e.get('type')=='turn.completed' for e in x['public_lifecycle']) for x in rows)
proofs=[]
for name in ['DEADLINE_GATE_READBACK.json','DEADLINE_GOAL_PAUSE_READBACK.json','DEADLINE_OWNED_STOP.json','WATCHDOG_FINISHED.json']:
 b=(RT/name).read_bytes();proofs.append({'path':'runtime/'+name,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
result={'at_utc':now(),'activation_id':clock['activation_id'],'T0_utc':clock['t0_utc'],'hard_end_utc':clock['hard_end_utc'],'close_reason':finished['reason'],'goal_status':'paused','goal_identity_preserved':True,'dispatch_gate':'CLOSED','normal_completed_all_roles':normal_all,'role_receipts':rows,'observed_remaining_task_processes':remaining,'collector_control_processes':own_control,'no_remaining_owned_processes':not remaining,'provider_cancellation':'NOT_REQUIRED for normal completed turns; no separate provider cancellation receipt asserted','other_project_processes_stopped':[],'stop_receipt_bindings':proofs,'clock_reset':False,'automatic_R011':False}
put(RT/'FINAL_OWNED_PROCESS_OBSERVATION.json',{'at_utc':now(),'scope':'Known recorded PIDs plus R010-path codex/python processes; unrelated commands not exported','observed':processes})
put(ROOT/'delivery/STOP_EVIDENCE.json',result)
print(json.dumps({'normal_completed_all_roles':normal_all,'no_remaining_owned_processes':not remaining,'goal_status':'paused','remaining_count':len(remaining)}))
assert normal_all and not remaining,'Inspect precise own-process evidence; do not claim clean stop'
