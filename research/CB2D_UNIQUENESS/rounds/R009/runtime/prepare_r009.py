from pathlib import Path
import subprocess,json,hashlib,datetime,uuid
ROOT=Path(__file__).resolve().parents[1]; R=ROOT/'runtime'; REPO=ROOT.parents[3]; OLD=ROOT.parent/'R008'
BASE='a1d964c5e2ee721773036874f0d5c653997bcc5d'; TASK='73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'RUN_CLOCK.json').exists(),'Do not reset an existing R009 clock'
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--cached','--name-only').strip()
(R/'ENTRY_GIT_STATUS.txt').write_bytes(git('status','--porcelain=v1','-uall'))
prefix=ROOT.relative_to(REPO).as_posix()+'/'
manifest=json.loads(git('show',TASK+':'+prefix+'MANIFEST.json'))
checks=[]
for name in ['TASK.md','MATH_AND_SOURCES.md','MANIFEST.json']:
 b=git('show',TASK+':'+prefix+name); (ROOT/name).write_bytes(b)
 item={'path':prefix+name,'bytes':len(b),'sha256':sha(b),'blob':git('rev-parse',TASK+':'+prefix+name).decode().strip()}
 if name!='MANIFEST.json':
  m=next(x for x in manifest['files'] if x['path']==name)
  assert len(b)==m['bytes'] and sha(b)==m['sha256'] and item['blob']==m['git_blob_sha1']
 checks.append(item)
assert manifest['baseline']==BASE
put(R/'TASK_VERIFICATION.json',{'at_utc':now(),'status':'PASS','fixed_task_commit':TASK,'fixed_math_baseline':BASE,'checks':checks,'manifest_self_hash_excluded':True})
user=(ROOT/'input/USER_INSTRUCTION.md').read_bytes()
put(ROOT/'input/USER_INSTRUCTION_BINDING.json',{'at_utc':now(),'bytes':len(user),'sha256':sha(user),'source':'latest complete human R009 instruction, UTF-8 LF with final newline','fixed_task_commit':TASK})
roots=[ROOT.parent/f'R00{n}' for n in range(1,9)]+[REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01']
old=[]
for root in roots:
 for p in root.rglob('*'):
  if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(root).parts):
   b=p.read_bytes();old.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
put(R/'PROTECTED_ENTRY_BASELINE.json',{'at_utc':now(),'basis':'actual R009 entry including all pre-existing dirt and missing recovery helper; never restore/adopt it','files':old})
branch='root/cb2d-r009-20261019';assert not git('branch','--list',branch).strip()
cmd=['git','switch','-c',branch,BASE];put(R/'BRANCH_REQUEST.json',{'at_utc':now(),'argv':cmd})
x=subprocess.run(cmd,cwd=REPO,capture_output=True);put(R/'BRANCH_RETURN.json',{'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')});x.check_returncode()
(ROOT/'.gitattributes').write_bytes(b'* -text\n')
names=['control_rpc.py','production_watchdog.py','activate_existing_goal.py','check_environment_readonly.py','observe_native.py','progress.py','freeze_stage.py','deliver_stage_to_main.py','publication.py']
for name in names:
 s=(OLD/'runtime'/name).read_text(encoding='utf-8').replace('R008','R009').replace('r008','r009')
 if name=='publication.py':s=s.replace('range(1,8)','range(1,9)')
 (R/name).write_text(s,encoding='utf-8')
s=(OLD/'runtime/run_native_resumed_003.py').read_text(encoding='utf-8').replace('R008','R009').replace('r008','r009').replace("C=R/'resumption_001'","C=R").replace('production_watchdog_resumed_001.py','production_watchdog.py')
(R/'run_native.py').write_text(s,encoding='utf-8')
t0=datetime.datetime.now(datetime.timezone.utc);end=t0+datetime.timedelta(hours=6);act='CB2D-R009-'+t0.strftime('%Y%m%dT%H%M%SZ')+'-'+str(uuid.uuid4())[:8]
put(R/'RUN_CLOCK.json',{'activation_id':act,'activation_id_basis':'new R009 local activation, not a native identity','round':'CB2D-R009','t0_utc':t0.isoformat(),'t0_epoch':t0.timestamp(),'hard_end_utc':end.isoformat(),'hard_end_epoch':end.timestamp(),'max_seconds':21600,'old_windows_resumed':False,'quota_consumption_target':None})
put(R/'DISPATCH_GATE.json',{'status':'PREPARING','at_utc':now(),'activation_id':act})
print(json.dumps({'verification':'PASS','activation':act,'T0':t0.isoformat(),'hard_end':end.isoformat(),'branch':branch,'protected_files':len(old)}))
