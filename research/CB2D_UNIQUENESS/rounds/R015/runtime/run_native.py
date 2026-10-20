"""Registered native R015 role. Stdin prompt is frozen before launch; no nested roles."""
from pathlib import Path
import os,sys,json,subprocess,time,hashlib,datetime,msvcrt
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';C=R
PY=Path(r'C:\Users\dell\src\Rethlas\agents\generation\.venv-win\Scripts\python.exe')
EXE=Path(r'C:\Users\dell\AppData\Roaming\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe')
MAIN='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
role,stage=sys.argv[1:3];assert role in {'main','P','C','R','R1','R2'} and stage.replace('_','').isalnum()
G=ROOT/'native'/('generation' if role=='main' else role);OUT=R/'dispatches'/stage;OUT.mkdir(parents=True,exist_ok=True)
prompt_file=ROOT/'input/prompts'/f'{stage}.md';clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def observe(pid):
 s=subprocess.check_output(['powershell','-NoProfile','-Command',"$p=Get-CimInstance Win32_Process -Filter 'ProcessId = "+str(pid)+"'; if($p){[pscustomobject]@{pid=$p.ProcessId;created=$p.CreationDate.ToUniversalTime().ToString('o');command=$p.CommandLine} | ConvertTo-Json -Compress}"])
 return json.loads(s.decode('utf-8-sig')) if s.strip() else None
assert not (OUT/'DISPATCH.json').exists(),'No duplicate dispatch'
prompt=prompt_file.read_bytes();sha=hashlib.sha256(prompt).hexdigest()
put(OUT/'PROMPT_MANIFEST.json',{'saved_before_dispatch_at_utc':now(),'file':str(prompt_file),'bytes':len(prompt),'sha256':sha,'stdin_exact_bytes':True})
lock=(C/'DISPATCH.lock').open('a+b')
lock_deadline=min(time.time()+60,clock['hard_end_epoch']-1800)
while True:
 lock.seek(0)
 try:
  msvcrt.locking(lock.fileno(),msvcrt.LK_NBLCK,1);break
 except OSError:
  if time.time()>=lock_deadline:raise
  time.sleep(.1)

try:
 assert json.loads((C/'DISPATCH_GATE.json').read_text(encoding='utf-8'))['status']=='OPEN_R015'
 assert time.time()<clock['hard_end_epoch']-1800,'No new long model requests during final 30 minutes'
 assert not (C/'WATCHDOG_ERROR.json').exists() and not (C/'WATCHDOG_FINISHED.json').exists()
 watchdog=observe(json.loads((C/'WATCHDOG_ARMED.json').read_text(encoding='utf-8'))['pid']);assert watchdog and 'production_watchdog.py' in watchdog['command']
 live=[]
 for f in (R/'owned').glob('*.json'):
  q=json.loads(f.read_text(encoding='utf-8'));s=observe(q['pid'])
  if s and s['created']==q['created']:live.append(q)
 assert len(live)<4 and all(x['role']!=role for x in live),'Capacity/role already in flight'
 own=observe(os.getpid());own.update(role=role,stage=stage,registered_at_utc=now());put(R/'owned'/f'{stage}.json',own)
 session_file=R/'sessions'/f'{role}.json';resume=MAIN if role=='main' else (json.loads(session_file.read_text())['thread_id'] if session_file.exists() else None)
 cmd=[str(EXE),'exec','--ignore-user-config','--skip-git-repo-check','--json','-C',str(G),'-m','gpt-6-astra','-c','model_reasoning_effort="ultra"','-c','approval_policy="on-request"','-c','approvals_reviewer="auto_review"','-c','default_permissions=":workspace"','-c','windows.sandbox="unelevated"','-c','features.multi_agent=false','-c','mcp_servers.reasoning_agent.command='+json.dumps(str(PY).replace('\\','/')),'-c','mcp_servers.reasoning_agent.args=['+json.dumps(str(G/'mcp/server.py').replace('\\','/'))+']','-c','mcp_servers.reasoning_agent.cwd='+json.dumps(str(G).replace('\\','/')),'-o',str(OUT/'FINAL.md')]
 cmd+=['resume',resume,'-'] if resume else ['-']
 env=os.environ.copy();env.update(PYTHONIOENCODING='utf-8',VERIFY_PROOF_URL='http://127.0.0.1:8092/verify',CODEX_TIMEOUT_SECONDS=str(int(clock['hard_end_epoch']-time.time())))
 put(OUT/'DISPATCH.json',{'at_utc':now(),'argv':cmd,'role':role,'stage':stage,'prompt_sha256':sha,'resume_thread':resume,'model':'gpt-6-astra','effort':'ultra','deadline':clock['hard_end_utc'],'additional_model_spawning_allowed':False,'whole_problem_verifier_gate':'only a complete original U/B candidate with actual supported service and approvals; health recorded separately'})
 out=(OUT/'events.jsonl').open('xb');err=(OUT/'stderr.log').open('xb')
 proc=subprocess.Popen(cmd,cwd=G,env=env,stdin=subprocess.PIPE,stdout=out,stderr=err,creationflags=subprocess.CREATE_NO_WINDOW)
 put(OUT/'PROCESS.json',{'pid':proc.pid,'runner_pid':os.getpid(),'at_utc':now(),'role':role,'stage':stage})
 proc.stdin.write(prompt);proc.stdin.close()
finally:lock.seek(0);msvcrt.locking(lock.fileno(),msvcrt.LK_UNLCK,1);lock.close()
try:
 while proc.poll() is None and time.time()<clock['hard_end_epoch']:
  if (C/'WATCHDOG_ERROR.json').exists() or json.loads((C/'DISPATCH_GATE.json').read_text(encoding='utf-8'))['status']!='OPEN_R015':break
  time.sleep(.5)
 if proc.poll() is None:
  x=subprocess.run(['taskkill','/PID',str(proc.pid),'/T','/F'],capture_output=True)
  put(OUT/'FALLBACK_STOP.json',{'at_utc':now(),'returncode':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')});proc.wait(timeout=10)
 put(OUT/'COMPLETION.json',{'at_utc':now(),'exit_code':proc.returncode,'final_exists':(OUT/'FINAL.md').exists(),'old_window_resumed':False})
finally:out.close();err.close()
for line in (OUT/'events.jsonl').read_text(encoding='utf-8').splitlines():
 try:e=json.loads(line)
 except ValueError:continue
 if e.get('type')=='thread.started':
  if resume:assert e['thread_id']==resume
  if not session_file.exists():put(session_file,{'role':role,'thread_id':e['thread_id'],'first_stage':stage,'actual_interface':'native CLI thread.started'})
  break
