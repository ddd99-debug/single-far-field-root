"""Verify the exact R004 task; prepare a branch without activating a Goal."""
import hashlib,json,socket,subprocess
from datetime import datetime,timezone
from pathlib import Path

R=Path(__file__).resolve().parent
ROUND=R.parent
REPO=R.parents[4]
TASK='d3c06eb9eb2349042485f9e02015217bec8db181'
BASE='bc186502cd5b1e35e47640b0dc34d61cc6199ba6'
BRANCH='root/cb2d-r004-20261016'
PREFIX='research/CB2D_UNIQUENESS/rounds/R004/'
RUN='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
GOAL='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
def now():return datetime.now(timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def write(name,obj):(R/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*args):return subprocess.check_output(['git',*args],cwd=REPO)
def actual(args,**kw):
    p=subprocess.run(args,cwd=REPO,capture_output=True,**kw)
    return {'argv':args,'observed_at_utc':now(),'returncode':p.returncode,'stdout':p.stdout.decode('utf-8',errors='replace'),'stderr':p.stderr.decode('utf-8',errors='replace')}
assert not (R/'INPUT_VERIFICATION.json').exists(),'R004 input already bound: inspect, do not reset.'
assert not (R/'ACTIVATION_BINDING.json').exists() and not (R/'RUN_CLOCK.json').exists()
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--name-only','HEAD').strip() and not git('diff','--cached','--name-only').strip()
assert git('rev-parse',TASK+'^').decode().strip()==BASE
changed=git('diff','--name-status',BASE,TASK).decode().splitlines()
assert sorted(changed)==sorted('A\t'+PREFIX+x for x in ['TASK.md','NEW_PROBE.md','MANIFEST.json'])
binding=json.loads((ROUND.parent/'R001/runtime/PROJECT_BINDING.json').read_text(encoding='utf-8'))
latest=json.loads((ROUND.parent/'R003/runtime/ACTIVATION_BINDING.json').read_text(encoding='utf-8'))
assert binding['RUN_ID']==latest['RUN_ID']==RUN
assert binding['goal_thread_id']==latest['goal_thread_id']==GOAL
assert binding['native_problem_id']==latest['native_problem_id']=='cb2d/CB2D-R001-20261016'
script="$taskProbe = $PID; Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -ne $taskProbe -and ($_.Name -match '^(python|pythonw|codex|node)(\\.exe)?$') -and (($_.CommandLine -like '*"+RUN+"*') -or ($_.CommandLine -like '*CB2D_UNIQUENESS*rounds*R00[1234]*native*')) } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | ConvertTo-Json -Compress"
check=actual(['powershell','-NoProfile','-Command',script],timeout=30)
assert check['returncode']==0
observed=json.loads(check['stdout']) if check['stdout'].strip() else []
if isinstance(observed,dict):observed=[observed]
def port(n):
    with socket.socket() as s:s.settimeout(2);return s.connect_ex(('127.0.0.1',n))==0
process={'observed_at_utc':now(),'same_RUN_ID':RUN,'actual_query_return':check,'matching_native_processes':observed,'port_8193_open':port(8193),'shared_8092_open_read_only':port(8092),'process_or_service_actions':[]}
write('PRELAUNCH_PROCESS_CHECK.json',process)
assert not observed and not process['port_8193_open'],'Native in-flight or port conflict; no launch or service changes.'
old=[]
for round_id in ['R001','R002','R003']:
    base=ROUND.parent/round_id
    for p in sorted(base.rglob('*')):
        if p.is_file() and not any(s in {'.git','.lake','__pycache__'} for s in p.relative_to(base).parts):
            b=p.read_bytes();old.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
write('OLD_ROUNDS_IMMUTABILITY_BASELINE.json',{'observed_at_utc':now(),'files':old,'excludes_only':['.git','.lake','__pycache__'],'old_file_actions':[]})
raws={n:git('show',TASK+':'+PREFIX+n) for n in ['TASK.md','NEW_PROBE.md','MANIFEST.json']}
manifest=json.loads(raws['MANIFEST.json'])
assert manifest['baseline']==BASE and manifest['round']=='CB2D-R004'
assert manifest['new_probe_status']=='WEB_AUTHOR_DERIVATION_NOT_INDEPENDENTLY_VERIFIED'
checks=[]
for row in manifest['files']:
    assert row['path'] in {'TASK.md','NEW_PROBE.md'}
    b=raws[row['path']]
    blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    assert len(b)==row['bytes'] and sha(b)==row['sha256'] and blob==row['git_blob_sha1']
    checks.append({**row,'bytes_match':True,'sha256_match':True,'git_blob_match':True})
assert len(checks)==2
command=['git','-c','core.autocrlf=false','switch','-c',BRANCH,TASK]
write('BRANCH_CREATE_REQUEST.json',{'saved_before_call_at_utc':now(),'argv':command,'expected_old_head':BASE,'expected_new_head':TASK,'scope':'New independent R004 publication branch at exact task commit; its parent is the fixed mathematical baseline and its only additions are the three task files.'})
ret=actual(command)
write('BRANCH_CREATE_ACTUAL_RETURN.json',ret)
assert ret['returncode']==0
for name,b in raws.items():assert (ROUND/name).read_bytes()==b,name
problem=git('show',BASE+':research/CB2D_UNIQUENESS/PROBLEM.md')
assert (REPO/'research/CB2D_UNIQUENESS/PROBLEM.md').read_bytes()==problem
record={'verified_at_utc':now(),'round':'CB2D-R004','fixed_task_commit':TASK,'mathematical_baseline':BASE,'publication_branch':BRANCH,'same_RUN_ID':RUN,'same_goal_thread_id':GOAL,'same_native_problem_id':'cb2d/CB2D-R001-20261016','manifest_bytes':len(raws['MANIFEST.json']),'manifest_sha256':sha(raws['MANIFEST.json']),'manifest_self_hash_excluded_as_declared':True,'files':checks,'all_task_bytes_match':True,'problem_bytes':len(problem),'problem_sha256':sha(problem),'old_files_snapshotted':len(old),'activation_state':'NOT_STARTED','T0':'NOT_CREATED','NEW_PROBE_evidence_level':'WEB_AUTHOR_DERIVATION_NOT_INDEPENDENTLY_VERIFIED','source_scope':'R003 conclusions/reviews remain unchanged; no source claim promoted by byte verification.'}
write('INPUT_VERIFICATION.json',record)
print(json.dumps(record,ensure_ascii=False))
