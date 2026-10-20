from pathlib import Path
from datetime import datetime,timezone
import json,subprocess,os,time,sys
A=Path(__file__).resolve().parents[1]
def save(p,v):
 t=p.with_suffix(p.suffix+".tmp");t.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8");os.replace(t,p)
assert (A/"runtime/SOURCE_RESTORE.json").is_file()
assert (A/"ACTUAL_MAIN_PROMPT.txt").is_file()
assert not (A/"runtime/OWNED_CONTROLS_LAUNCH.json").exists(),"Existing launch; reconcile, never duplicate"
ps="C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/powershell/pwsh.exe"
q="Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'python|codex' -and $_.CommandLine -match 'continuation_152|C153_' } | Select-Object ProcessId,ParentProcessId,CreationDate,Name | ConvertTo-Json -Depth 3"
r=subprocess.run([ps,"-NoProfile","-Command",q],capture_output=True,text=True,encoding="utf8")
(A/"runtime/C153_LOCAL_PROCESS_CHECK.json").write_text(r.stdout or "[]",encoding="utf8")
rows=json.loads(r.stdout) if r.stdout.strip() else []
if isinstance(rows,dict):rows=[rows]
assert all(x["ProcessId"]==os.getpid() for x in rows),"Other actual C153 process: reconcile"
sys.path.insert(0,str(A/"runtime"));from hard_stop_watchdog import process_time
py="C:/Users/dell/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
launched=[]
for name,log in [("hard_stop_watchdog.py","watchdog"),("deadline_archive_001.py","deadline_archive")]:
 args=[py,"-X","utf8","-B",str(A/"runtime"/name)]
 with (A/"runtime"/(log+"_stdout.txt")).open("wb") as out,(A/"runtime"/(log+"_stderr.txt")).open("wb") as err:
  child=subprocess.Popen(args,cwd=A,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
 launched.append({"kind":log,"pid":child.pid,"creation_time_100ns":process_time(child.pid),"argv":args})
 for i in range(40):
  if (A/"runtime"/log/"READY.json").exists():break
  assert child.poll() is None,log+" failed before READY"
  time.sleep(.1)
 assert (A/"runtime"/log/"READY.json").exists(),log+" not ready"
save(A/"runtime/OWNED_CONTROLS_LAUNCH.json",{"at":datetime.now(timezone.utc).isoformat(),"processes":launched,"no_scheduled_tasks":True})
args=[py,"-X","utf8","-B",str(A/"runtime/native_controller_002.py")]
with (A/"runtime/controller_stdout.txt").open("wb") as out,(A/"runtime/controller_stderr.txt").open("wb") as err:
 author=subprocess.Popen(args,cwd=A,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
save(A/"runtime/AUTHOR_CONTROLLER_LAUNCH.json",{"at":datetime.now(timezone.utc).isoformat(),"pid":author.pid,"creation_time_100ns":process_time(author.pid),"argv":args,"status":"LAUNCHED_WAITING_NATIVE_START"})
print(json.dumps({"controls":launched,"author_controller_pid":author.pid,"status":"WAITING_NATIVE_START"}))
