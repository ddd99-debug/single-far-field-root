"""Stop only own B/C first-stage process trees after observed prohibited route drift.
Preserve truthful interrupted state; no fabricated completed turn or provider cancellation.
"""
from pathlib import Path
import json,datetime,subprocess,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
def observe(pid):
 script="$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(pid)+"'; if($p){[pscustomobject]@{pid=$p.ProcessId;created=$p.CreationDate.ToUniversalTime().ToString('o');command=$p.CommandLine} | ConvertTo-Json -Compress}"
 raw=subprocess.check_output(['powershell','-NoProfile','-Command',script]);return json.loads(raw.decode('utf-8-sig')) if raw.strip() else None
for role,stage in [('B','B_001'),('C','C_001')]:
 out=R/'dispatches'/stage;entry=json.loads((R/'owned'/f'{stage}.json').read_text(encoding='utf-8'));before=observe(entry['pid'])
 assert before and before['created']==entry['created'] and str(ROOT).lower() in before['command'].lower() and f' {role} {stage}' in before['command']
 messages=[];tid=None
 for line in (out/'events.jsonl').read_bytes().splitlines():
  try:e=json.loads(line)
  except ValueError:continue
  if e.get('type')=='thread.started':tid=e['thread_id']
  if e.get('type')=='item.completed' and e.get('item',{}).get('type')=='agent_message':messages.append(e['item']['text'])
 assert tid and not (out/'COMPLETION.json').exists()
 put(out/'INTERRUPT_REQUEST.json',{'at_utc':now(),'scope':'Own registered B/C first-stage only; preserve main/A and Goal','reason':'Public messages announce time-reversal returned-incident exploration. Fixed TASK section 1 forbids reopening auxiliary-incident returns. Stop this route, preserve partial work and resume same role with corrected prompt.','entry':entry,'verified_before':before,'observed_public_messages':messages,'native_thread_id':tid,'action':['taskkill','/PID',str(entry['pid']),'/T','/F']})
 x=subprocess.run(['taskkill','/PID',str(entry['pid']),'/T','/F'],capture_output=True,timeout=15);after=observe(entry['pid'])
 native_process=json.loads((out/'PROCESS.json').read_text(encoding='utf-8'));native_after=observe(native_process['pid'])
 receipt={'at_utc':now(),'exit_code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace'),'runner_readback':after,'native_cli_readback':native_after,'status':'INTERRUPTED_NOT_COMPLETED','turn_completed_claimed':False,'provider_cancellation':'UNKNOWN; no provider interrupt acknowledgement','reason':'User scope correction, not mathematical adjudication'}
 put(out/'INTERRUPTION.json',receipt);assert x.returncode==0 and after is None and native_after is None
 session=R/'sessions'/f'{role}.json'
 if session.exists():assert json.loads(session.read_text())['thread_id']==tid
 else:put(session,{'role':role,'thread_id':tid,'first_stage':stage,'actual_interface':'Observed native CLI thread.started before recorded local interruption','first_stage_completed':False})
 source=ROOT/'native'/role/'results'/('R012_'+role);dest=ROOT/'results/interrupted'/stage;dest.mkdir(parents=True);rows=[]
 if source.exists():
  for p in source.rglob('*'):
   if p.is_file():
    b=p.read_bytes();q=dest/p.relative_to(source);q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);rows.append({'path':p.relative_to(source).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
 put(dest/'INTERRUPTED_MANIFEST.json',{'at_utc':now(),'stage':stage,'status':'Incomplete intermediate artifacts preserved; no completed author proof or acceptance claimed','files':rows,'native_thread_id':tid})
 print(json.dumps({'stage':stage,'thread':tid,'local_tree_stopped':True,'partial_files':len(rows),'provider_cancellation':'UNKNOWN'}))
