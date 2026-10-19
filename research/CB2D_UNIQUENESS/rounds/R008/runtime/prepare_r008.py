from pathlib import Path
import json,hashlib,datetime,uuid,subprocess,shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R007'
BASE='0f0373ac5c6011950026b861ad393df52f81283c'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'RUN_CLOCK.json').exists(),'Existing activation: do not reset clock'
t0=datetime.datetime.fromisoformat('2026-10-19T01:20:24.343136+00:00');end=t0+datetime.timedelta(hours=6)
act='CB2D-R008-'+t0.strftime('%Y%m%dT%H%M%SZ')+'-'+str(uuid.uuid4())[:8]
put(R/'RUN_CLOCK.json',{'activation_id':act,'activation_id_basis':'new R008 local activation, not a fabricated native thread or Goal id','round':'CB2D-R008','t0_utc':t0.isoformat(),'t0_epoch':t0.timestamp(),'hard_end_utc':end.isoformat(),'hard_end_epoch':end.timestamp(),'max_seconds':21600,'old_windows_resumed':False,'quota_consumption_target':None})
put(R/'DISPATCH_GATE.json',{'status':'PREPARING','at_utc':now(),'activation_id':act})
b=(ROOT/'input/NEXT_TASK.md').read_bytes()
put(ROOT/'input/NEXT_TASK_BINDING.json',{'source':'latest human user message saved as adopted UTF-8 task text with LF and terminal newline; no claimed pre-existing web copy','bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'saved_before_dispatch':True,'fixed_math_baseline':BASE})
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--cached','--name-only').strip()
(R/'ENTRY_GIT_STATUS.txt').write_bytes(git('status','--porcelain=v1','-uall'))
for name in ['control_rpc.py','production_watchdog.py','run_native.py','activate_existing_goal.py']:
 s=(OLD/'runtime'/name).read_text(encoding='utf-8').replace('R007','R008').replace('r007','r008')
 (R/name).write_text(s,encoding='utf-8')
s=(OLD/'runtime/publication.py').read_text(encoding='utf-8').replace('R007','R008').replace('r007-20261018','r008-20261019').replace('range(1,7)','range(1,8)')
(R/'publication.py').write_text(s,encoding='utf-8')
old=[]
roots=[ROOT.parent/f'R00{n}' for n in range(1,8)]+[REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01']
for root in roots:
 for p in root.rglob('*'):
  if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(root).parts):
   b=p.read_bytes();old.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
put(R/'PROTECTED_ENTRY_BASELINE.json',{'at_utc':now(),'basis':'actual R008 entry; preserve all pre-existing dirty/untracked/deleted files','files':old})
branch='root/cb2d-r008-20261019'
assert not git('branch','--list',branch).strip()
cmd=['git','switch','-c',branch,BASE];put(R/'BRANCH_REQUEST.json',{'at_utc':now(),'argv':cmd})
x=subprocess.run(cmd,cwd=REPO,capture_output=True);put(R/'BRANCH_RETURN.json',{'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')});x.check_returncode()
(ROOT/'.gitattributes').write_bytes(b'* -text\n')
print(json.dumps({'activation':act,'T0_utc':t0.isoformat(),'Tstop_utc':end.isoformat(),'branch':branch,'protected_file_count':len(old)}))

