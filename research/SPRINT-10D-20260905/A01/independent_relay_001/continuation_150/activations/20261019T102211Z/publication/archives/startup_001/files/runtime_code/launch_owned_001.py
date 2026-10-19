from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,subprocess,os,time,sys,importlib.util
A=Path(__file__).resolve().parents[1];R=A.parents[2];old=R/'continuation_149/activations/20261019T054305Z'
def save(p,v):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
p=A/'publication/archive_nonmodel_001.py'
s=(old/'publication/archive_nonmodel_001.py').read_text(encoding='utf8').replace('C149','C150').replace('c149','c150').replace('20261019T054305Z','20261019T102211Z').replace('66b6f9aa922e2ff17cd6c6816988565d06949bc7','1cbdddac06c1f82f29e585e9d7fd6479305f18a8').replace('author/rethlas-c150-two-wall-green-20261019','author/rethlas-c150-physical-seed-closure-20261019')
s=s.replace("def save(p, v): Path(p).parent.mkdir(parents=True, exist_ok=True); Path(p).write_bytes(enc(v))","def save(p, v):\n    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);t=p.with_suffix(p.suffix+'.tmp');t.write_bytes(enc(v));os.replace(t,p)")
s=s.replace("'START_AUTHORIZATION.md','INPUT_IDENTITY_CHECK.json'","'INPUT_REGISTRATION.json','START_AUTHORIZATION.md','INPUT_IDENTITY_CHECK.json'")
s=s.replace("'INPUT_READBACK.json','SOURCE_RESTORE.json'","'CHECKSUM_VERIFICATION.json','INPUT_READBACK.json','SOURCE_RESTORE.json'")
s=s.replace("'native_controller_002.py','prepare_recovery_002.py'","'prepare_native_001.py','launch_owned_001.py','deadline_archive_001.py','native_controller_002.py','prepare_recovery_002.py'")
# Explicit allowlist only for new public input verification files.
s=s.replace("s=relative.as_posix();name=relative.name","s=relative.as_posix();name=relative.name\n    if name in ('DESIGN_SYMBOLIC_CHECK.json','SOURCE_VERIFICATION.json','MATH_START.json'):return True")
# Reuse all exact frozen source objects by hash; prepare independently checks fixed remote blobs.
s=s.replace("external_reuse={}","external_reuse={}\n    srcmap=RUN/'inputs/SOURCE_BINDINGS.json'\n    if srcmap.exists():\n        bb=load(srcmap)\n        for entry in bb.get('sources',bb.get('files',[])):\n            external_reuse[entry['sha256']]={'bytes':entry['bytes'],'sha256':entry['sha256'],'git_blob_sha1':entry['git_blob_sha1'],'remote_commit':entry['ref'],'remote_path':entry['path']}")
p.write_text(s,encoding='utf8')
compile(s,str(p),'exec')
save(A/'publication/ARCHIVER_IDENTITY.json',{'at':datetime.now(timezone.utc).isoformat(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'derived_from_c149_exact_existing_nonmodel_process':True,'branch':'author/rethlas-c150-physical-seed-closure-20261019','baseline':'1cbdddac06c1f82f29e585e9d7fd6479305f18a8','shared_code_changed':False,'old_files_changed':False})
# Native process scan restricted to our activation before any launch.
ps='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe'
q="Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'python|codex' -and $_.CommandLine -match 'continuation_150|C150_' } | Select-Object ProcessId,ParentProcessId,CreationDate,Name | ConvertTo-Json -Depth 3"
r=subprocess.run([ps,'-NoProfile','-Command',q],capture_output=True,text=True,encoding='utf8')
(A/'runtime/C150_LOCAL_PROCESS_CHECK.json').write_text(r.stdout or '[]',encoding='utf8')
# Present script itself may appear; every other C150-owned interpreter is a conflict.
rows=json.loads(r.stdout) if r.stdout.strip() else []
if isinstance(rows,dict):rows=[rows]
assert all(x['ProcessId']==os.getpid() for x in rows),'Actual other C150 process conflict'
sys.path.insert(0,str(A/'runtime'));from hard_stop_watchdog import process_time
py='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
launched=[]
for name,log in [('hard_stop_watchdog.py','watchdog'),('deadline_archive_001.py','deadline_archive')]:
 args=[py,'-X','utf8','-B',str(A/'runtime'/name)]
 with (A/'runtime'/(log+'_stdout.txt')).open('wb') as out,(A/'runtime'/(log+'_stderr.txt')).open('wb') as err:
  p1=subprocess.Popen(args,cwd=A,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
 launched.append({'kind':log,'pid':p1.pid,'creation_time_100ns':process_time(p1.pid),'argv':args})
 for i in range(40):
  if (A/'runtime'/log/'READY.json').exists():break
  assert p1.poll() is None,log+' failed before READY'
  time.sleep(.1)
 assert (A/'runtime'/log/'READY.json').exists(),log+' not ready'
save(A/'runtime/OWNED_CONTROLS_LAUNCH.json',{'at':datetime.now(timezone.utc).isoformat(),'processes':launched,'no_scheduled_tasks':True})
args=[py,'-X','utf8','-B',str(A/'runtime/native_controller_002.py')]
with (A/'runtime/controller_stdout.txt').open('wb') as out,(A/'runtime/controller_stderr.txt').open('wb') as err:
 author=subprocess.Popen(args,cwd=A,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
save(A/'runtime/AUTHOR_CONTROLLER_LAUNCH.json',{'at':datetime.now(timezone.utc).isoformat(),'pid':author.pid,'creation_time_100ns':process_time(author.pid),'argv':args,'status':'LAUNCHED_WAITING_NATIVE_START'})
print(json.dumps({'controls':launched,'author_controller_pid':author.pid,'status':'WAITING_NATIVE_START'}))

