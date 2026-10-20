from pathlib import Path
import json,datetime,subprocess,time,hashlib,shutil

ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';stage='C_002'
out=R/'dispatches'/stage
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,o):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def observe(pid):
    cmd="$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(pid)+"'; if($p){[pscustomobject]@{present=$true;pid=$p.ProcessId;created=$p.CreationDate.ToUniversalTime().ToString('o');command=$p.CommandLine} | ConvertTo-Json -Compress}else{[pscustomobject]@{present=$false}|ConvertTo-Json -Compress}"
    p=subprocess.run(['powershell','-NoProfile','-Command',cmd],capture_output=True,timeout=10);p.check_returncode();return json.loads(p.stdout.decode('utf-8-sig'))

entry=json.loads((R/'owned'/f'{stage}.json').read_text());assert entry['role']=='C' and entry['stage']==stage
assert not (out/'COMPLETION.json').exists(),'Role finished; use its actual completion instead'
before=observe(entry['pid'])
assert before['present'] and before['created']==entry['created']
assert str(ROOT).lower() in before['command'].lower() and 'run_native.py C C_002' in before['command']
reason='New explicit radial-lobe Poincare obstruction excludes the entire retained C chart. Stop this owned attempt, preserve partial mathematics, then resume SAME C identity with a different authorized task; no round/Goal stop.'
put(out/'INTERRUPTION_REQUEST.json',{'at_utc':now(),'reason':reason,'entry':entry,'actual_observation':before,'main_and_other_roles_untouched':True,'goal_mutation':False})
x=subprocess.run(['taskkill','/PID',str(entry['pid']),'/T','/F'],capture_output=True,timeout=15)
after=observe(entry['pid'])
receipt={'at_utc':now(),'reason':reason,'action':'taskkill_verified_owned_C002_runner_tree','returncode':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace'),'readback':after,'native_provider_cancellation':'UNKNOWN; no provider cancellation receipt','stage_completed_successfully':False,'goal_or_deadline_changed':False,'other_project_targets':[]}
put(out/'INTERRUPTION.json',receipt)
assert not after['present']
source=ROOT/'native/C/results/R015_C';dest=ROOT/'results/frozen/C_002_INTERRUPTED';assert not dest.exists();shutil.copytree(source,dest)
rows=[{'path':p.relative_to(dest).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(dest.rglob('*')) if p.is_file()]
put(dest/'FROZEN_MANIFEST.json',{'at_utc':now(),'native_role':'C','native_stage':stage,'status':'INTERRUPTED_SNAPSHOT_NOT_COMPLETED_AUTHOR_REPORT','reason':reason,'source':str(source),'files':rows,'author_proof_not_automatically_accepted':True})
print(json.dumps({'at_utc':now(),'stage':stage,'local_owned_runner_absent':not after['present'],'partial_files':len(rows),'same_round_continues':True}))
