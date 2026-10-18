"""Registered finite native execution. All model calls have pre-saved plaintext."""
from pathlib import Path
import os,sys,json,subprocess,time,hashlib,datetime,msvcrt
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
PY=Path(r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe')
EXE=Path(r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe')
RUN='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
role=sys.argv[1];assert role in {'main','checker','adjudication'}
G=ROOT/'native'/('checker' if role=='checker' else 'generation')
prompt_file=ROOT/'input'/({'main':'MAIN_DISPATCH_001.md','checker':'CHECKER_DISPATCH_002.md','adjudication':'MAIN_ADJUDICATION_001.md'}[role])
OUT=R/role;OUT.mkdir(exist_ok=True);clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert not (OUT/'DISPATCH.json').exists(),'No duplicate dispatch'
prompt=prompt_file.read_bytes();sha=hashlib.sha256(prompt).hexdigest()
put(OUT/'PROMPT_MANIFEST.json',{'saved_before_dispatch_at_utc':now(),'file':str(prompt_file),'bytes':len(prompt),'sha256':sha,'stdin_exact_bytes':True})
lock=(R/'DISPATCH.lock').open('a+b');lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_LOCK,1)
try:
 gate=json.loads((R/'DISPATCH_GATE.json').read_text(encoding='utf-8'))
 assert gate['status']=='OPEN_RECOVERY_REVIEW' and time.time()<clock['hard_end_epoch']-300
 assert not (R/'WATCHDOG_ERROR.json').exists() and not (R/'WATCHDOG_FINISHED.json').exists()
 guardian=json.loads((R/'WATCHDOG_ARMED.json').read_text(encoding='utf-8'))
 probe=subprocess.run(['powershell','-NoProfile','-Command',"Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(guardian['pid'])+"' | Select-Object ProcessId,CommandLine | ConvertTo-Json -Compress"],capture_output=True,timeout=10)
 assert probe.returncode==0 and 'production_watchdog.py' in probe.stdout.decode(errors='replace')
 state=subprocess.check_output(['powershell','-NoProfile','-Command',"$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(os.getpid())+"'; [pscustomobject]@{pid=$p.ProcessId;created=$p.CreationDate.ToUniversalTime().ToString('o');command=$p.CommandLine} | ConvertTo-Json -Compress"])
 own=json.loads(state.decode('utf-8-sig'));own.update(role=role,registered_at_utc=now())
 put(R/'owned'/f'{role}.json',own)
 cmd=[str(EXE),'exec','--ignore-user-config','--skip-git-repo-check','--json','-C',str(G),'-m','gpt-6-astra','-c','model_reasoning_effort="ultra"','-c','approval_policy="on-request"','-c','approvals_reviewer="auto_review"','-c','default_permissions=":workspace"','-c','windows.sandbox="unelevated"','-c','features.multi_agent=false','-c','mcp_servers.reasoning_agent.command='+json.dumps(str(PY).replace('\\','/')),'-c','mcp_servers.reasoning_agent.args=['+json.dumps(str(G/'mcp/server.py').replace('\\','/'))+']','-c','mcp_servers.reasoning_agent.cwd='+json.dumps(str(G).replace('\\','/')),'-o',str(OUT/'FINAL.md')]
 if role!='checker':cmd+=['resume',RUN,'-']
 else:cmd+=['-']
 env=os.environ.copy();env.update(PYTHONIOENCODING='utf-8',VERIFY_PROOF_URL='http://127.0.0.1:1/verification-disabled-for-postmortem',CODEX_TIMEOUT_SECONDS=str(int(clock['hard_end_epoch']-time.time())))
 put(OUT/'DISPATCH.json',{'at_utc':now(),'argv':cmd,'role':role,'prompt_sha256':sha,'expected_main':RUN if role!='checker' else None,'model':'gpt-6-astra','effort':'ultra','goal_resume':False,'recovery_deadline':clock['hard_end_utc'],'other_model_roles_allowed':False})
 out=(OUT/'events.jsonl').open('xb');err=(OUT/'stderr.log').open('xb')
 proc=subprocess.Popen(cmd,cwd=G,env=env,stdin=subprocess.PIPE,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
 put(OUT/'PROCESS.json',{'pid':proc.pid,'runner_pid':os.getpid(),'at_utc':now(),'role':role})
 proc.stdin.write(prompt);proc.stdin.close()
finally:
 lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
try:
 while proc.poll() is None and time.time()<clock['hard_end_epoch']:
  if (R/'WATCHDOG_ERROR.json').exists() or json.loads((R/'DISPATCH_GATE.json').read_text(encoding='utf-8'))['status']!='OPEN_RECOVERY_REVIEW':break
  time.sleep(.5)
 if proc.poll() is None:
  s=subprocess.run(['taskkill','/PID',str(proc.pid),'/T','/F'],capture_output=True)
  put(OUT/'FALLBACK_STOP.json',{'at_utc':now(),'returncode':s.returncode,'stdout':s.stdout.decode(errors='replace'),'stderr':s.stderr.decode(errors='replace')})
  proc.wait(timeout=10)
 put(OUT/'COMPLETION.json',{'at_utc':now(),'exit_code':proc.returncode,'final_exists':(OUT/'FINAL.md').exists(),'historical_window_resumed':False})
finally:
 out.close();err.close()
