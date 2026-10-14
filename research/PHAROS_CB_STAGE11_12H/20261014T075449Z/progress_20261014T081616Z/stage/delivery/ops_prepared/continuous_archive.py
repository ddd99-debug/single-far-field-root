"""Stage11 nonmodel two-hour/mature-object archival; never launches a model."""
from pathlib import Path
import datetime as dt,hashlib,json,subprocess,sys,time,fcntl,os
O=Path(__file__).resolve().parent
cfg=json.loads((O/'stage.json').read_text());S=Path(cfg['stage_dir'])
T0=dt.datetime.fromisoformat(cfg['t0_utc']).timestamp()
DEADLINE=dt.datetime.fromisoformat(cfg['hard_deadline_utc']).timestamp()
def stopped():return any((O/n).exists() for n in ['STOP_REQUESTED.json','STOPPED.json','WATCHDOG_DONE'])
def stamp():return dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
def digest():
 rows=[]
 for dn in ['math-main','author','authors','independent','comparison','delivery','results']:
  for p in sorted((S/dn).rglob('*.md')):
   if p.name in {'TASK.md','FOLLOWUP.md'} or not p.is_file() or p.is_symlink() or 'C064' in p.name.upper():continue
   b=p.read_bytes();rows.append((str(p.relative_to(S)),hashlib.sha256(b).hexdigest()))
 return hashlib.sha256(json.dumps(rows).encode()).hexdigest(),rows
def run(args):
 result=subprocess.run([sys.executable,*map(str,args)],cwd=O.parent.parent.parent,capture_output=True,text=True)
 if result.returncode:
  private=O/'archive-private';private.mkdir(exist_ok=True)
  (private/(stamp()+'_failure.json')).write_text(json.dumps({'argv':list(map(str,args)),'returncode':result.returncode,'stdout':result.stdout,'stderr':result.stderr},ensure_ascii=False))
  result.check_returncode()
 return result
def requests():
 return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (S/'control').glob('PUBLISH_REQUEST*.json') if p.is_file()}
def accepted():
 return {p.stem for p in (Path(cfg['project_dir'])/'fact_graph/facts').glob('*.md')}
with (O/'continuous-archive.lock').open('a') as lock:
 try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 except BlockingIOError:sys.exit(0)
 (O/'continuous-archive.pid').write_text(str(os.getpid()))
 previous,rows=digest();last_requests={};last_accepted=accepted()
 boundary=int(max(0,time.time()-T0)//7200)+1
 (O/'CONTINUOUS_ARCHIVE_READY.json').write_text(json.dumps({'at':dt.datetime.now(dt.timezone.utc).isoformat(),'pid':os.getpid(),'interval_seconds':7200,'anchored_t0':cfg['t0_utc'],'mature_trigger':'PUBLISH_REQUEST*.json or actual new graph fact','models_started':0},indent=2))
 while not stopped() and time.time()<DEADLINE:
  time.sleep(5)
  due=time.time()>=T0+7200*boundary
  rq=requests();ids=accepted();trigger=rq!=last_requests or ids!=last_accepted
  if not due and not trigger:continue
  try:
   current,rows=digest()
   label='CONTINUOUS_'+stamp()
   quota=json.loads((O/'QUOTA_LATEST.json').read_text()) if (O/'QUOTA_LATEST.json').exists() else {}
   state=json.loads((O/'stage.json').read_text())
   summary=O/(label+'_SUMMARY.md')
   summary.write_text('# Mechanical incremental preservation of existing Stage11 objects\n\nNo model was called by this publisher. Existing mathematical judgments remain in delivery/PROGRESS.md, delivery/RESULT.md, COVERAGE_LIVE.md and role manuscripts; read their exact author/accepted state.\n\nActivation '+state['stage_id']+'; immutable T0 '+state['t0_utc']+'; hard stop '+state['hard_deadline_utc']+'. General CB is not declared proved by this archival operation. Local theorem completion does not end this stage.\n\nObserved quota windows: '+json.dumps(quota.get('windows','UNKNOWN'))+'.\n\nSOURCE_COVERAGE.json binds each current object to this payload or a prior fixed commit. Unchanged mathematical objects are referenced, not copied.\n')
   if stopped():break
   run([O/'freeze_progress.py','--summary',summary,'--label',label])
   freeze=json.loads((O/(label+'_FREEZE.json')).read_text())
   run([O/'publish_progress.py','publish','--relative',freeze['relative'],'--label',label,'--message','Preserve Stage11 changed mathematics and exact status'])
   run([O/'publish_receipt.py','--payload-label',label,'--label',label+'_RECEIPT'])
   previous=current;last_requests=rq;last_accepted=ids
   if due:boundary=int(max(0,time.time()-T0)//7200)+1
   with (O/'continuous-archive-events.jsonl').open('a') as f:f.write(json.dumps({'at':dt.datetime.now(dt.timezone.utc).isoformat(),'label':label,'status':'authenticated_readback_complete'})+'\n')
  except Exception as e:
   (O/'CONTINUOUS_ARCHIVE_NEEDS_INSPECTION.json').write_text(json.dumps({'at':dt.datetime.now(dt.timezone.utc).isoformat(),'error_type':type(e).__name__,'label':locals().get('label'),'research_continues_until_authorized_stop':True}))
   break
 (O/'CONTINUOUS_ARCHIVE_EXIT.json').write_text(json.dumps({'at':dt.datetime.now(dt.timezone.utc).isoformat(),'pid':os.getpid(),'stop_observed':stopped()}))
