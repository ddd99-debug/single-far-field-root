"""Model-free, exact-project W7 stage stop control. Never touches other projects."""
from pathlib import Path
import argparse,datetime,json,os,select,signal,sqlite3,subprocess,time
ROOT=Path('/home/ddd/src/Pharos')
PROJECT=ROOT/'runtime/projects/cb-w7-plus-q-20261026'
SESSION='pharos-v3-w7plus'
STAGE='PHAROS_CB_W7_ACTUAL_PLUS_Q_COLLAR_001'
CONTROL=PROJECT/'control'
REASONS={'HALF_RESPONSE_PAID_REENTRY_OPEN','SECOND_HALF_AND_REENTRY','NEW_ACTUAL_CARRYING_ESTIMATE','SCOPED_MECHANISM_OBSTRUCTION','NO_NEW_CARRYING_ESTIMATE','EXECUTION_BLOCKED','USER_PAUSED'}
PY=ROOT/'runtime/venv/bin/python'
BIN=ROOT/'runtime/codex-npm/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex'

def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def dump(p,v):
 p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n');tmp.replace(p)
def processes():
 found=[]
 for dp in Path('/proc').iterdir():
  if not dp.name.isdigit() or int(dp.name)==os.getpid():continue
  try:
   argv=[v.decode(errors='replace') for v in (dp/'cmdline').read_bytes().split(b'\0') if v]
   if not argv or Path(argv[0]).name in {'tmux','tmux: server','tmux: client'}:continue
   cwd=os.readlink(dp/'cwd');env=(dp/'environ').read_bytes().split(b'\0');ch=next((v.decode(errors='replace').split('=',1)[1] for v in env if v.startswith(b'CODEX_HOME=')),'');st=(dp/'stat').read_text().rsplit(') ',1)[1].split()
  except (OSError,ValueError):continue
  if cwd==str(PROJECT) or cwd.startswith(str(PROJECT)+'/') or ch.startswith(str(PROJECT)+'/'):
   found.append({'pid':int(dp.name),'start_ticks':st[19],'cwd':cwd,'codex_home':ch,'argv':argv})
 return found

def pause_goals():
 db=PROJECT/'.codex-home/goals_1.sqlite'
 if not db.exists():return []
 c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)
 threads=[v[0] for v in c.execute("select thread_id from thread_goals where status='active'")];c.close()
 if not threads:return []
 env=os.environ.copy();env['CODEX_HOME']=str(PROJECT/'.codex-home')
 err=(CONTROL/'STOP_NATIVE_GOAL.stderr').open('wb')
 p=subprocess.Popen([str(BIN),'app-server','--stdio'],cwd=PROJECT,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err)
 buf=b''
 def send(v):p.stdin.write((json.dumps(v)+'\n').encode());p.stdin.flush()
 def reply(i):
  nonlocal buf
  limit=time.monotonic()+25
  while time.monotonic()<limit:
   while b'\n' in buf:
    line,buf=buf.split(b'\n',1)
    try:v=json.loads(line)
    except json.JSONDecodeError:continue
    if v.get('id')==i:
     if 'error' in v:raise RuntimeError(v['error'])
     return v['result']
   if p.poll() is not None:raise RuntimeError('native server exited')
   if select.select([p.stdout],[],[],max(0,limit-time.monotonic()))[0]:buf+=os.read(p.stdout.fileno(),65536)
  raise TimeoutError('native goal pause timeout')
 rec=[]
 try:
  send({'id':1,'method':'initialize','params':{'clientInfo':{'name':'pharos_w7_authorized_stop','version':'1.0'},'capabilities':{'experimentalApi':True,'requestAttestation':False}}});init=reply(1)
  assert Path(init['codexHome']).resolve()==(PROJECT/'.codex-home').resolve();send({'method':'initialized'})
  n=2
  for thread in threads:
   send({'id':n,'method':'thread/goal/get','params':{'threadId':thread}});before=reply(n);n+=1
   send({'id':n,'method':'thread/goal/set','params':{'threadId':thread,'status':'paused'}});reply(n);n+=1
   send({'id':n,'method':'thread/goal/get','params':{'threadId':thread}});after=reply(n);n+=1
   assert after['goal']['status']=='paused'
   for k in ['objective','threadId','createdAt','tokenBudget']:assert before['goal'].get(k)==after['goal'].get(k)
   rec.append({'thread_id':thread,'before':before,'after':after,'native_api_only':True,'no_model_request':True})
 finally:
  p.terminate()
  try:p.wait(timeout=3)
  except subprocess.TimeoutExpired:p.kill();p.wait()
  err.close()
 return rec

def stop(request):
 assert PROJECT.resolve()==Path('/home/ddd/src/Pharos/runtime/projects/cb-w7-plus-q-20261026')
 before=processes();events=[];goal_error=None
 try:goals=pause_goals()
 except Exception as e:goals=[];goal_error=str(e)
 z=subprocess.run(['tmux','display-message','-p','-t',SESSION,'#{pane_current_path}'],capture_output=True,text=True)
 if z.returncode==0:
  assert z.stdout.strip()==str(PROJECT)
  subprocess.run(['tmux','capture-pane','-p','-t',SESSION,'-S','-100'],stdout=(CONTROL/'MAIN_LAST_PANE.txt').open('w'))
  subprocess.run(['tmux','kill-session','-t','='+SESSION],check=True)
 for argv in [['stop',PROJECT.name,'--force'],['verify','down',PROJECT.name],['index','down',PROJECT.name],['monitor','down',PROJECT.name]]:
  z=subprocess.run([str(ROOT/'runtime/venv/bin/pharos')]+argv,capture_output=True,text=True,timeout=30);events.append({'argv':argv,'returncode':z.returncode,'stdout':z.stdout,'stderr':z.stderr})
 for sig in [signal.SIGTERM,signal.SIGKILL]:
  for old in processes():
   cur=next((v for v in processes() if v['pid']==old['pid'] and v['start_ticks']==old['start_ticks']),None)
   if cur:
    try:os.kill(cur['pid'],sig);events.append({'pid':cur['pid'],'signal':sig.name})
    except ProcessLookupError:pass
  time.sleep(1)
 remaining=processes();receipt={'at_utc':now(),'stage':STAGE,'project':PROJECT.name,'request':request,'before':before,'native_goal_pause':goals,'native_goal_pause_error':goal_error,'events':events,'remaining_owned_processes':remaining,'all_local_stage_processes_stopped':not remaining,'other_projects_untouched':True,'research_files_deleted':False}
 dump(CONTROL/'STOPPED.json',receipt);print(json.dumps({'stopped':not remaining,'goal_pause_error':goal_error,'receipt':str(CONTROL/'STOPPED.json')}),flush=True)
 if not remaining and not goal_error:
  archive_log=(Path(__file__).parent/'archive_after_stop.log').open('ab')
  archive_env=os.environ.copy();archive_env.pop('CODEX_HOME',None)
  archive=subprocess.Popen([str(PY),'-B',str(Path(__file__).parent/'archive_stage.py')],cwd=Path(__file__).parent,env=archive_env,stdout=archive_log,stderr=subprocess.STDOUT,start_new_session=True)
  dump(CONTROL/'ARCHIVE_STARTED.json',{'at_utc':now(),'pid':archive.pid,'scope':'authorized private archive only, after real research stop','log':str(Path(__file__).parent/'archive_after_stop.log'),'model_calls':0})
 return 0 if not remaining and not goal_error else 2

def main():
 a=argparse.ArgumentParser();a.add_argument('action',choices=['status','request-stop','guard']);a.add_argument('--reason',choices=sorted(REASONS),default='USER_PAUSED');v=a.parse_args()
 if v.action=='status':print(json.dumps({'project':PROJECT.name,'owned_processes':processes(),'stop_requested':(CONTROL/'STOP_REQUEST.json').exists(),'stopped_receipt_exists':(CONTROL/'STOPPED.json').exists()},ensure_ascii=False));return
 if v.action=='request-stop':
  request={'stage':STAGE,'project':PROJECT.name,'reason':v.reason,'requested_at_utc':now(),'source':'explicit authorized local stop control'};dump(CONTROL/'STOP_REQUEST.json',request);print('Stop requested for '+PROJECT.name);return
 dump(CONTROL/'STOP_GUARD_READY.json',{'stage':STAGE,'project':PROJECT.name,'pid':os.getpid(),'started_at_utc':now(),'model_requests':0,'stop_file':str(CONTROL/'STOP_REQUEST.json'),'allowed_reasons':sorted(REASONS)})
 while True:
  f=CONTROL/'STOP_REQUEST.json'
  if f.exists():
   try:request=json.loads(f.read_text())
   except (OSError,json.JSONDecodeError):time.sleep(1);continue
   if request.get('stage')==STAGE and request.get('project')==PROJECT.name and request.get('reason') in REASONS:return stop(request)
   dump(CONTROL/'INVALID_STOP_REQUEST.json',{'at':now(),'note':'ignored invalid or out-of-scope stop request'})
  time.sleep(3)
if __name__=='__main__':raise SystemExit(main())