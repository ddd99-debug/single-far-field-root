from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,subprocess,os,time,sys,importlib.util
A=Path(__file__).resolve().parents[1];R=A.parents[2];old=R/'continuation_150/activations/20261019T102211Z'
def save(p,v):
 t=p.with_suffix(p.suffix+'.tmp');t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8');os.replace(t,p)
p=A/'publication/archive_nonmodel_001.py'
s=(old/'publication/archive_nonmodel_001.py').read_text(encoding='utf8').replace('C150','C151').replace('c150','c151').replace('20261019T102211Z','20261020T080540Z').replace('1cbdddac06c1f82f29e585e9d7fd6479305f18a8','173d99f711afff7e0bc70d22aaeec05fb57dbcbf').replace('author/rethlas-c151-physical-seed-closure-20261019','author/rethlas-c151-inner-disk-cauchy-20261020')
s=s.replace("entry['git_blob_sha1']","entry.get('git_blob_sha1',entry.get('git_blob_sha'))")
s=s.replace("'INPUT_REGISTRATION.json','START_AUTHORIZATION.md'","'INPUT_REGISTRATION.json','START_AUTHORIZATION.md'")
s=s.replace("'CHECKSUM_VERIFICATION.json','INPUT_READBACK.json'","'T0_BINDING.json','BOOTSTRAP_RECONCILIATION.json','CHECKSUM_VERIFICATION.json','INPUT_READBACK.json'")
p.write_text(s,encoding='utf8');compile(s,str(p),'exec')
save(A/'publication/ARCHIVER_IDENTITY.json',{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'derived_from_c150_existing_nonmodel_process':True,'branch':'author/rethlas-c151-inner-disk-cauchy-20261020','baseline':'173d99f711afff7e0bc70d22aaeec05fb57dbcbf','shared_code_changed':False,'old_files_changed':False})
# Native process scan restricted to our activation before any launch.
ps='C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe'
q="Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'python|codex' -and $_.CommandLine -match 'continuation_151|C151_' } | Select-Object ProcessId,ParentProcessId,CreationDate,Name | ConvertTo-Json -Depth 3"
r=subprocess.run([ps,'-NoProfile','-Command',q],capture_output=True,text=True,encoding='utf8')
(A/'runtime/C151_LOCAL_PROCESS_CHECK.json').write_text(r.stdout or '[]',encoding='utf8')
# Present script itself may appear; every other C151-owned interpreter is a conflict.
rows=json.loads(r.stdout) if r.stdout.strip() else []
if isinstance(rows,dict):rows=[rows]
assert all(x['ProcessId']==os.getpid() for x in rows),'Actual other C151 process conflict'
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

