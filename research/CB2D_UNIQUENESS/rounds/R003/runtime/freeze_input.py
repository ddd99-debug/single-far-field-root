import hashlib, json, os, socket, subprocess
from datetime import datetime, timezone
from pathlib import Path

R=Path(__file__).resolve().parent
ROUND=R.parent
REPO=R.parents[4]
BASE='8f32bc33759f9a789e597ddb8c09102970ae1e89'
BRANCH='root/cb2d-r003-20261016'
RUN='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
PREFIX='research/CB2D_UNIQUENESS/rounds/R003/'
def now(): return datetime.now(timezone.utc).isoformat()
def sha(b): return hashlib.sha256(b).hexdigest()
def write(name,obj):
    p=ROUND/name;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*a): return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'INPUT_PUBLICATION.json').exists(),'Already archived: inspect existing receipt.'
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--cached','--name-only').strip()
assert not git('diff','--name-only','HEAD').strip()
old_binding=json.loads((ROUND.parent/'R002/runtime/ACTIVATION_BINDING.json').read_text(encoding='utf-8'))
assert old_binding['RUN_ID']==RUN and old_binding['goal_thread_id']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
script="$runMarker='"+RUN+"'; Get-CimInstance Win32_Process | Where-Object { ($_.Name -match '^(python|pythonw|codex|node)(\\.exe)?$') -and (($_.CommandLine -like ('*'+$runMarker+'*')) -or ($_.CommandLine -like '*CB2D-R001-20261016*rounds*R00[123]*native*')) } | Select-Object ProcessId,ParentProcessId,Name,CreationDate,CommandLine | ConvertTo-Json -Compress"
p=subprocess.run(['powershell','-NoProfile','-Command',script],capture_output=True,timeout=30)
assert p.returncode==0
data=p.stdout.decode('utf-8-sig',errors='replace').strip()
processes=json.loads(data) if data else []
if isinstance(processes,dict):processes=[processes]
processes=[dict({k:x.get(k) for k in ['ProcessId','ParentProcessId','Name','CreationDate']},command_sha256=sha((x.get('CommandLine') or '').encode())) for x in processes]
def port(n):
    with socket.socket() as s:s.settimeout(2);return s.connect_ex(('127.0.0.1',n))==0
check={'observed_at_utc':now(),'same_RUN_ID':RUN,'old_binding_sha256':sha((ROUND.parent/'R002/runtime/ACTIVATION_BINDING.json').read_bytes()),'matched_native_processes':processes,'port_8193_open':port(8193),'shared_8092_open_read_only':port(8092),'process_actions':[],'mutations_of_old_projects':[]}
write('runtime/PRELAUNCH_PROCESS_CHECK.json',check)
assert not processes and not check['port_8193_open'],'In-flight or owned-port conflict; no launch.'
old=[]
for round_id in ['R001','R002']:
    for f in sorted((ROUND.parent/round_id).rglob('*')):
        if f.is_file() and not any(x in {'.git','.lake','__pycache__'} for x in f.relative_to(ROUND.parent/round_id).parts):
            b=f.read_bytes();old.append({'path':f.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
write('runtime/OLD_ROUNDS_IMMUTABILITY_BASELINE.json',{'observed_at_utc':now(),'files':old,'excludes_only':'.git internals, .lake dependencies, __pycache__; no old file mutated'})
task=ROUND/'input/NEXT_TASK.md'
raw=task.read_bytes()
assert raw.startswith('执行 CB2D-R003：'.encode()) and raw.rstrip(b'\n').endswith('不自动R004。'.encode())
# Store the complete visible user message in UTF-8 with LF separators, without
# the terminal LF inserted by apply_patch. No prose or headings are added.
if raw.endswith(b'\n'):raw=raw[:-1];task.write_bytes(raw)
write('input/NEXT_TASK.sha256.json',{'saved_at_utc':now(),'source':'Complete visible human instruction in this chat; no pre-existing web repository copy was supplied.','serialization':'UTF-8 without BOM; LF separators; no appended terminal newline; excludes UI/message-envelope metadata.','path':PREFIX+'input/NEXT_TASK.md','bytes':len(raw),'sha256':sha(raw),'git_blob_sha1':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),'mathematical_baseline':BASE,'status':'INPUT_FROZEN_NATIVE_NOT_STARTED'})
selected=['.gitattributes','input/NEXT_TASK.md','input/NEXT_TASK.sha256.json','runtime/INITIAL_GOAL_OBSERVATION.json','runtime/GOAL_RESUME_OBSERVATION.json','runtime/RUN_CLOCK.json','runtime/PRELAUNCH_PROCESS_CHECK.json','runtime/OLD_ROUNDS_IMMUTABILITY_BASELINE.json','runtime/freeze_input.py']
write('input/MANIFEST.json',{'round':'CB2D-R003-20261016','mathematical_baseline':BASE,'prepared_at_utc':now(),'files':[{ 'path':PREFIX+s,'bytes':(ROUND/s).stat().st_size,'sha256':sha((ROUND/s).read_bytes())} for s in selected]})
selected.append('input/MANIFEST.json')
paths=[PREFIX+s for s in selected]
(R/'INPUT_PUBLICATION_PATHS.txt').write_text('\n'.join(paths)+'\n',encoding='utf-8')
request={'saved_before_mutation_at_utc':now(),'base':BASE,'branch':BRANCH,'paths':paths,'commands':[['git','switch','-c',BRANCH,BASE],['git','add','--pathspec-from-file='+str(R/'INPUT_PUBLICATION_PATHS.txt')]],'scope':'Input archive only; user authorized independent R003 branch, no new mathematical project or identity.'}
write('runtime/INPUT_PUBLICATION_REQUEST.json',request)
returns=[]
for args in request['commands']:
    out=subprocess.run(args,cwd=REPO,capture_output=True)
    returns.append({'argv':args,'returncode':out.returncode,'stdout':out.stdout.decode(errors='replace'),'stderr':out.stderr.decode(errors='replace')})
    assert out.returncode==0,returns[-1]
changed=git('diff','--cached','--name-status').decode().splitlines()
assert len(changed)==len(paths) and all(x.startswith('A\t'+PREFIX) for x in changed)
args=['git','-c','user.name=ddd99-debug','-c','user.email=291098338+ddd99-debug@users.noreply.github.com','commit','--quiet','-m','CB2D R003: freeze the complete user task and same-project activation clock']
out=subprocess.run(args,cwd=REPO,capture_output=True)
returns.append({'argv':args,'returncode':out.returncode,'stdout':out.stdout.decode(errors='replace'),'stderr':out.stderr.decode(errors='replace')})
write('runtime/INPUT_GIT_RETURNS.json',returns)
assert out.returncode==0
commit=git('rev-parse','HEAD').decode().strip()
write('runtime/INPUT_PUBLICATION.json',{'committed_at_utc':now(),'input_commit':commit,'mathematical_baseline':BASE,'branch':BRANCH,'files':len(paths),'task_bytes':len(raw),'task_sha256':sha(raw),'old_files_snapshotted':len(old),'push_readback':'PENDING'})
print(json.dumps({'input_commit':commit,'task_sha256':sha(raw),'files':len(paths),'old_files':len(old),'no_matched_native_processes':not processes},ensure_ascii=False))
