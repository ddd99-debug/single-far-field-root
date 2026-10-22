"""Stage11 non-model subscription guard. Read-only native quota API; no model, login, credit/reset purchase."""
from pathlib import Path
import datetime as dt,decimal,json,os,select,subprocess,time,sys,fcntl
OPS=Path(__file__).resolve().parent
state=json.loads((OPS/'stage.json').read_text());P=Path(state['project_dir']);S=Path(state['stage_dir'])
assert state['stage_number']==11 and state['task_commit']=='bbbeeaa447a7e291404a203bec96ceb1c7b72dd1'
BINARY='/home/ddd/src/Pharos/runtime/codex-npm/lib/node_modules/@openai/codex/node_modules/@openai/codex-linux-x64/vendor/x86_64-unknown-linux-musl/bin/codex'
DEADLINE=dt.datetime.fromisoformat(state['hard_deadline_utc']).timestamp()
OUT=S/'control'/'USAGE';OUT.mkdir(parents=True,exist_ok=True)
def stamp():return dt.datetime.now(dt.timezone.utc).isoformat()
def write(p,v):
 tmp=p.with_suffix(p.suffix+'.tmp');tmp.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n');tmp.replace(p)
def fetch():
 env=os.environ.copy();env['CODEX_HOME']=str(P/'.codex-home')
 for k in ['OPENAI_API_KEY','CODEX_API_BASE_URL']:env.pop(k,None)
 proc=subprocess.Popen([BINARY,'app-server','--stdio'],cwd=P,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
 buf=b''
 def send(x):proc.stdin.write((json.dumps(x)+'\n').encode());proc.stdin.flush()
 def response(i):
  nonlocal buf
  until=time.monotonic()+12
  while time.monotonic()<until:
   while b'\n' in buf:
    line,buf=buf.split(b'\n',1)
    try:x=json.loads(line)
    except Exception:continue
    if x.get('id')==i:
     if 'error' in x:raise RuntimeError(json.dumps(x['error']))
     return x['result']
   if proc.poll() is not None:raise RuntimeError('native quota app-server exited')
   if select.select([proc.stdout],[],[],max(0,until-time.monotonic()))[0]:
    chunk=os.read(proc.stdout.fileno(),65536)
    if not chunk:raise RuntimeError('native quota stdout closed')
    buf+=chunk
  raise TimeoutError('native quota API 12-second timeout')
 try:
  send({'id':1,'method':'initialize','params':{'clientInfo':{'name':'pharos_stage11_quota_guard','title':'Subscription-only stage11 guard','version':'1'},'capabilities':{'experimentalApi':True,'requestAttestation':False}}})
  init=response(1)
  if Path(init['codexHome']).resolve()!=(P/'.codex-home').resolve():raise RuntimeError('wrong Codex home')
  send({'method':'initialized'})
  send({'id':2,'method':'account/rateLimits/read','params':{}})
  return response(2)
 finally:
  proc.terminate()
  try:proc.wait(timeout=2)
  except subprocess.TimeoutExpired:proc.kill();proc.wait()
def summarize(raw):
 limits=raw.get('rateLimitsByLimitId')
 rows=list(limits.values()) if isinstance(limits,dict) and limits else [raw.get('rateLimits',{})]
 remaining=[];balances=[];hard=[]
 for row in rows:
  if not isinstance(row,dict):continue
  for key in ['primary','secondary']:
   w=row.get(key)
   if isinstance(w,dict) and isinstance(w.get('usedPercent'),(int,float)):
    remaining.append({'limitId':row.get('limitId'),'window':key,'windowDurationMins':w.get('windowDurationMins'),'remainingPercent':max(0,min(100,100-w['usedPercent']))})
  cr=row.get('credits')
  if isinstance(cr,dict) and cr.get('balance') is not None:
   try:balances.append(decimal.Decimal(str(cr['balance'])))
   except decimal.InvalidOperation:pass
  if row.get('rateLimitReachedType'):hard.append(str(row['rateLimitReachedType']))
  if row.get('spendControlReached') is True:hard.append('spendControlReached')
 return remaining,balances,hard
def finish(reason):
 write(OPS/'QUOTA_GUARD_STOP_REQUEST.json',{'at':stamp(),'reason':reason,'no_reset_or_paid_fallback':True})
 subprocess.Popen([sys.executable,str(OPS/'stage_control.py'),'finish',reason],cwd=OPS.parent.parent.parent,stdin=subprocess.DEVNULL,stdout=open(OPS/'quota-stop.log','ab'),stderr=subprocess.STDOUT,start_new_session=True)
lock=open(OPS/'quota-watch.lock','w')
try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
except BlockingIOError:raise SystemExit('quota watcher already running')
prior=json.loads((OPS/'QUOTA_LATEST.json').read_text()) if (OPS/'QUOTA_LATEST.json').exists() else {}
base=decimal.Decimal(prior['credits_initial_balance']) if prior.get('credits_initial_balance') else None;n=prior.get('sequence',0)
write(OPS/'QUOTA_WATCH_READY.json',{'pid':os.getpid(),'at':stamp(),'period_seconds':60,'period_seconds_when_remaining_le5':5,'threshold_remaining_percent':state['quota_stop_threshold_remaining_percent'],'supported_disable_paid_flag':'UNKNOWN/none found','account_level_credits_available':True,'automatic_paid_spillover_hardblock':'UNKNOWN','scope':'same subscription account; stop at actual visible subscription exhaustion; no paid or reset mutation'})
while time.time()<DEADLINE and not (OPS/'STOPPED.json').exists() and not (OPS/'STOP_REQUESTED.json').exists():
 start=time.monotonic();n+=1;poll_seconds=60
 try:
  raw=fetch();remaining,balances,hard=summarize(raw)
  current=min(balances) if balances else None
  if remaining and min(x['remainingPercent'] for x in remaining)<=5:poll_seconds=5
  if base is None and current is not None:base=current
  snap={'at':stamp(),'sequence':n,'backend':'native account/rateLimits/read','raw':raw,'windows':remaining,'credits_initial_balance':str(base) if base is not None else None,'credits_current_balance':str(current) if current is not None else None,'paid_spillover_hardblock':'UNKNOWN; no supported CLI disable-credit flag found','no_model_request':True}
  public=dict(snap)
  public['raw']={k:v for k,v in raw.items() if k in ['rateLimits','rateLimitsByLimitId']}
  public['redacted_metadata']='Account identity and unused reset-credit identifiers omitted; all measured limit and credit-balance fields retained.'
  private=OPS/'quota-private';private.mkdir(exist_ok=True)
  write(private/f'quota_{n:03d}.json',snap)
  write(OUT/f'quota_{n:03d}.json',public);write(OPS/'QUOTA_LATEST.json',snap)
  reason=None
  if hard:reason='native hard or rate limit: '+','.join(hard)
  elif remaining and min(x['remainingPercent'] for x in remaining)<=state['quota_stop_threshold_remaining_percent']:reason='subscription-only reserve reached: no paid fallback authorized'
  elif base is not None and current is not None and current<base:reason='credit balance decreased; stop before any further model request'
  if reason:finish(reason);break
 except Exception as e:
  # No token, key or auth payload enters diagnostics.
  write(OUT/f'quota_{n:03d}_UNKNOWN.json',{'at':stamp(),'sequence':n,'state':'UNKNOWN','error_type':type(e).__name__,'error':str(e)[:300],'no_model_request':True})
 while time.monotonic()-start<poll_seconds:
  if time.time()>=DEADLINE or (OPS/'STOPPED.json').exists() or (OPS/'STOP_REQUESTED.json').exists():break
  time.sleep(max(0,min(1,poll_seconds-(time.monotonic()-start))))
write(OPS/'QUOTA_WATCH_DONE.json',{'at':stamp(),'pid':os.getpid(),'reads':n,'no_model_request':True})
