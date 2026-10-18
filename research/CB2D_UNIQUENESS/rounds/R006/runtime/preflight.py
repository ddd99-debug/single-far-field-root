"""Bind exact R006 inputs and an isolated branch without mutating old rounds."""
import hashlib, json, os, socket, subprocess
from datetime import datetime, timezone
from pathlib import Path

R=Path(__file__).resolve().parent; ROUND=R.parent; REPO=R.parents[4]
BASE='54f7103bc5fbc3c21ac86265a8fd97f708f2b705'
MATH='f5b186aa48bf1b36d50439b5116a1755068e265f'
TASK='c1a8552dfc72addae57bdc91335dfcf1fbbaa20c'
BRANCH='root/cb2d-r006-20261017'; PREFIX='research/CB2D_UNIQUENESS/rounds/R006/'
RUN='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.now(timezone.utc).isoformat()
def write(name,obj):
    p=R/name; assert not p.exists(), str(p)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*args): return subprocess.check_output(['git',*args],cwd=REPO)

assert not (R/'INPUT_BINDING.json').exists(), 'Inspect an existing activation; never reset it.'
goal=json.loads((R/'GOAL_RESUME_OBSERVATION.json').read_text(encoding='utf-8'))['actual_get_goal_response']['goal']
assert goal['status']=='active' and goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--name-only','HEAD').strip() and not git('diff','--cached','--name-only').strip()
assert not git('branch','--list',BRANCH).strip()
subprocess.run(['git','merge-base','--is-ancestor',BASE,TASK],cwd=REPO,check=True)
delta=git('diff','--name-status',BASE,TASK).decode().splitlines()
assert len(delta)==3 and all(x.startswith('A\t'+PREFIX) for x in delta),delta
raws={name:git('show',TASK+':'+PREFIX+name) for name in ['TASK.md','REVIEW_AND_TARGET.md','MANIFEST.json']}
manifest=json.loads(raws['MANIFEST.json'])
assert manifest['baseline']==BASE and manifest['mathematical_source']==MATH and manifest['recommended_max_minutes']==360
checks=[]
for entry in manifest['files']:
    b=raws[entry['path']]
    assert b==(ROUND/'input/fixed'/entry['path']).read_bytes()
    assert len(b)==entry['bytes'] and sha(b)==entry['sha256']
    assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==entry['git_blob_sha1']
    checks.append(dict(entry,verified=True))
old=[]
for number in range(1,6):
    old_root=ROUND.parent/f'R{number:03d}'
    for p in sorted(old_root.rglob('*')):
        if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(old_root).parts):
            b=p.read_bytes();old.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
write('OLD_ROUNDS_IMMUTABILITY_BASELINE.json',{'observed_at_utc':now(),'scope':'All existing R001-R005 bytes and paths excluding .git/__pycache__; read only.','files':old})
command="Get-CimInstance Win32_Process | Where-Object { $_.Name -match '^(python|pythonw|codex|node)(\\.exe)?$' -and ($_.CommandLine -like '*"+RUN+"*' -or $_.CommandLine -like '*CB2D-R001-20261016*') } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | ConvertTo-Json -Compress"
proc=subprocess.run(['powershell','-NoProfile','-Command',command],capture_output=True,timeout=30)
raw=proc.stdout.decode('utf-8-sig',errors='replace').strip();observed=json.loads(raw) if raw else []
if isinstance(observed,dict): observed=[observed]
observed=[x for x in observed if x['ProcessId'] not in {os.getpid(),os.getppid()}]
with socket.socket() as probe: port_open=probe.connect_ex(('127.0.0.1',8193))==0
write('PRELAUNCH_PROCESS_CHECK.json',{'observed_at_utc':now(),'returncode':proc.returncode,'bound_processes':observed,'endpoint_8193_occupied':port_open,'actions':[]})
assert proc.returncode==0 and not observed and not port_open, 'Existing work or occupied port: do not duplicate or kill.'
args=['git','switch','-c',BRANCH,TASK]
write('BRANCH_CREATE_REQUEST.json',{'saved_before_dispatch_at_utc':now(),'argv':args,'existing_branch_left_unchanged':'root/cb2d-r005-20261017','verified_delta':delta})
created=subprocess.run(args,cwd=REPO,capture_output=True)
write('BRANCH_CREATE_RETURN.json',{'observed_at_utc':now(),'returncode':created.returncode,'stdout':created.stdout.decode(errors='replace'),'stderr':created.stderr.decode(errors='replace')})
assert created.returncode==0
checkout=[]
for name,b in raws.items():
    path=ROUND/name; actual=path.read_bytes()
    assert actual.replace(b'\r\n',b'\n')==b or actual==b
    if actual!=b:
        dest=R/'input_checkout_observed'/name;dest.parent.mkdir(exist_ok=True);dest.write_bytes(actual)
        path.write_bytes(b)
    checkout.append({'name':name,'checkout_bytes':len(actual),'checkout_sha256':sha(actual),'fixed_bytes':len(b),'fixed_sha256':sha(b),'CRLF_only_resolution':actual!=b})
(ROUND/'.gitattributes').write_bytes(b'* -text\n')
write('CHECKOUT_BYTE_RESOLUTION.json',{'observed_at_utc':now(),'files':checkout,'scope':'Only new R006 task files restored to exact Git bytes; old bytes and clock untouched.'})
old_binding=json.loads((ROUND.parent/'R005/runtime/ACTIVATION_BINDING.json').read_text(encoding='utf-8'))
assert old_binding['RUN_ID']==RUN and old_binding['native_problem_id']=='cb2d/CB2D-R001-20261016'
write('INPUT_BINDING.json',{'round':'CB2D-R006','verified_at_utc':now(),'fixed_task_commit':TASK,'sealed_baseline':BASE,'mathematical_baseline':MATH,'branch':BRANCH,'manifest_sha256':sha(raws['MANIFEST.json']),'exact_manifest_bytes':len(raws['MANIFEST.json']),'files':checks,'old_files_baseline_count':len(old),'RUN_ID':RUN,'problem_id':'cb2d/CB2D-R001-20261016','goal_thread_id':goal['threadId'],'ACTIVATION_ID':'Pending actual native resumed turn; no new identity created.','prior_R005_binding_sha256':sha((ROUND.parent/'R005/runtime/ACTIVATION_BINDING.json').read_bytes()),'clock_sha256':sha((R/'RUN_CLOCK.json').read_bytes()),'other_goals_or_services_restored':False})
print(json.dumps({'fixed_inputs_verified':len(checks),'manifest_sha256':sha(raws['MANIFEST.json']),'branch':BRANCH,'old_files_hashed':len(old),'owned_inflight':observed,'endpoint_8193_occupied':port_open}))
