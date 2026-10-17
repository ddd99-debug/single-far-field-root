"""Bind exact R005 inputs and a new publication branch; old bytes are read only."""
import hashlib, json, socket, subprocess
from datetime import datetime, timezone
from pathlib import Path
R=Path(__file__).resolve().parent; ROUND=R.parent; REPO=R.parents[4]
BASE='c66cf34a1c866971627fbbf57b34439e2fb70628'
TASK='3211eaaa6a287d20c820cb15e80181d4aa9da02c'
BRANCH='root/cb2d-r005-20261017'; PREFIX='research/CB2D_UNIQUENESS/rounds/R005/'
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()
def write(name,obj): (R/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*args): return subprocess.check_output(['git',*args],cwd=REPO)
assert not (R/'INPUT_BINDING.json').exists(), 'Existing R005 binding: inspect; never reset.'
goal=json.loads((R/'GOAL_RESUME_OBSERVATION.json').read_text(encoding='utf-8'))['actual_get_goal_response']['goal']
assert goal['status']=='active' and goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--name-only','HEAD').strip()
assert not git('diff','--cached','--name-only').strip()
assert not git('branch','--list',BRANCH).strip()
subprocess.run(['git','merge-base','--is-ancestor',BASE,TASK],cwd=REPO,check=True)
delta=git('diff','--name-status',BASE,TASK).decode().splitlines()
assert len(delta)==3 and all(x.startswith('A\t'+PREFIX) for x in delta),delta
raws={name:git('show',TASK+':'+PREFIX+name) for name in ['TASK.md','MATHEMATICAL_TARGETS.md','MANIFEST.json']}
manifest=json.loads(raws['MANIFEST.json'])
assert manifest['baseline']==BASE and manifest['suggested_total_minutes']==360
checks=[]
for entry in manifest['files']:
    b=raws[entry['path']]
    blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    assert len(b)==entry['bytes'] and sha(b)==entry['sha256'] and blob==entry['git_blob_sha1']
    checks.append(dict(entry,verified=True))
old=[]
for rid in ['R001','R002','R003','R004']:
    for p in sorted((ROUND.parent/rid).rglob('*')):
        if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(ROUND.parent/rid).parts):
            b=p.read_bytes(); old.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
write('OLD_ROUNDS_IMMUTABILITY_BASELINE.json',{'observed_at_utc':now(),'scope':'All existing R001-R004 files excluding .git and __pycache__; no old file modified','files':old})
process_cmd="Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(python|pythonw|codex|node)(\\.exe)?$' -and ($_.CommandLine -like '*01a142a8-a0ec-7a13-bc4a-d08725f2f8cf*' -or $_.CommandLine -like '*CB2D-R001-20261016*') } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | ConvertTo-Json -Compress"
proc=subprocess.run(['powershell','-NoProfile','-Command',process_cmd],capture_output=True,timeout=30)
raw=proc.stdout.decode('utf-8-sig',errors='replace').strip()
observed=json.loads(raw) if raw else []
if isinstance(observed,dict): observed=[observed]
import os
observed=[x for x in observed if x['ProcessId'] not in {os.getpid(),os.getppid()}]
with socket.socket() as s: port_open=s.connect_ex(('127.0.0.1',8193))==0
write('PRELAUNCH_PROCESS_CHECK.json',{'observed_at_utc':now(),'returncode':proc.returncode,'bound_processes':observed,'owned_endpoint_8193_occupied':port_open,'actions':[]})
assert proc.returncode==0 and not observed and not port_open, 'Existing owned work or occupied endpoint; do not duplicate/kill.'
args=['git','switch','-c',BRANCH,TASK]
write('BRANCH_CREATE_REQUEST.json',{'saved_before_dispatch_at_utc':now(),'argv':args,'existing_branch_left_unchanged':'root/cb2d-r004-20261016'})
created=subprocess.run(args,cwd=REPO,capture_output=True)
write('BRANCH_CREATE_RETURN.json',{'at_utc':now(),'returncode':created.returncode,'stdout':created.stdout.decode(errors='replace'),'stderr':created.stderr.decode(errors='replace')})
assert created.returncode==0
for name,b in raws.items(): assert (ROUND/name).read_bytes()==b
(ROUND/'.gitattributes').write_bytes(b'* -text\n')
write('INPUT_BINDING.json',{'round':'CB2D-R005','verified_at_utc':now(),'fixed_task_commit':TASK,'mathematical_baseline':BASE,'branch':BRANCH,'manifest_sha256':sha(raws['MANIFEST.json']),'files':checks,'exact_manifest_bytes':len(raws['MANIFEST.json']),'old_files_baseline_count':len(old),'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':'cb2d/CB2D-R001-20261016','goal_thread_id':goal['threadId'],'ACTIVATION_ID':'Pending actual native turn; no new identity created.','prior_goals_or_services_restored':False})
print(json.dumps({'fixed_inputs_verified':len(checks),'manifest_sha256':sha(raws['MANIFEST.json']),'branch':BRANCH,'old_files_hashed':len(old),'owned_inflight':observed,'endpoint_8193_occupied':port_open}))
