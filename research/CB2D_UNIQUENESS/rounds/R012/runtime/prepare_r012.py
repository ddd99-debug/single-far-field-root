from pathlib import Path
import subprocess,json,hashlib,datetime,uuid,concurrent.futures
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R011'
BASE='936a76dabc63b4c4e1a66aed47b15b711a17011d';TASK='78ddd8bcad0c70746ac9fc31b3eea945fd646f8f'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'RUN_CLOCK.json').exists(),'Never reset an existing R012 activation'
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--cached','--name-only').strip()
prefix=ROOT.relative_to(REPO).as_posix()+'/'
names=['TASK.md','MATH_AND_SOURCES.md','MANIFEST.json']
changed=git('diff','--name-only',BASE,TASK).decode().splitlines();assert set(changed)=={prefix+n for n in names},changed
blobs={n:git('show',TASK+':'+prefix+n) for n in names};m=json.loads(blobs['MANIFEST.json'])
assert m['baseline']==BASE and m['mode']=='UNIQUENESS_ONLY' and m['max_minutes']==360
checks=[]
for e in m['files']:
 b=blobs[e['path']];blob=git('rev-parse',TASK+':'+prefix+e['path']).decode().strip()
 assert len(b)==e['bytes'] and sha(b)==e['sha256'] and blob==e['git_blob_sha1'],e['path']
 checks.append({'path':e['path'],'bytes':len(b),'sha256':sha(b),'blob':blob,'manifest_equal':True})
def remote(n):
 args=['wsl','-e','gh','api','-H','Accept: application/vnd.github.raw+json','repos/ddd99-debug/single-far-field-root/contents/'+prefix+n+'?ref='+TASK]
 x=subprocess.run(args,capture_output=True,timeout=55)
 return {'path':n,'code':x.returncode,'bytes':len(x.stdout),'sha256':sha(x.stdout),'byte_equal':x.returncode==0 and x.stdout==blobs[n],'stderr':x.stderr.decode(errors='replace')}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:remote_rows=list(pool.map(remote,names))
put(R/'FIXED_TASK_VERIFICATION.json',{'at_utc':now(),'task_commit':TASK,'mathematical_baseline':BASE,'manifest_checks':checks,'manifest_self_hash':sha(blobs['MANIFEST.json']),'remote_raw_fixed_commit':remote_rows,'all_equal':all(x['byte_equal'] for x in remote_rows),'status':'PREPARED bytes verified; not mathematical acceptance'})
assert all(x['byte_equal'] for x in remote_rows)
(R/'ENTRY_GIT_STATUS.txt').write_bytes(git('status','--porcelain=v1','-uall'))
roots=[ROOT.parent/f'R{n:03d}' for n in range(1,12)]+[REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01'];old=[]
for root in roots:
 for p in root.rglob('*'):
  if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(root).parts):
   b=p.read_bytes();old.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
put(R/'PROTECTED_ENTRY_BASELINE.json',{'at_utc':now(),'basis':'actual R012 entry, including pre-existing recovery helper deletion and untracked prior receipts; no restoration/adoption','files':old})
branch='root/cb2d-r012-20261019';assert not git('branch','--list',branch).strip()
argv=['git','switch','-c',branch,TASK];put(R/'BRANCH_REQUEST.json',{'at_utc':now(),'argv':argv})
x=subprocess.run(argv,cwd=REPO,capture_output=True);put(R/'BRANCH_RETURN.json',{'at_utc':now(),'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')});x.check_returncode()
for n,b in blobs.items():assert (ROOT/n).read_bytes()==b
(ROOT/'.gitattributes').write_bytes(b'* -text\n')
helpers=['control_rpc.py','production_watchdog.py','activate_existing_goal.py','check_environment_readonly.py','observe_native.py','progress.py','freeze_stage.py','deliver_stage_to_main.py','publication.py','run_native.py','audit_frozen_deliverables.py','audit_public_calls.py','record_health_completion_001.py','entry_checks.py']
for name in helpers:
 s=(OLD/'runtime'/name).read_text(encoding='utf-8').replace('R011','R012').replace('r011','r012')
 if name=='publication.py':s=s.replace('range(1,11)','range(1,12)')
 if name=='entry_checks.py':s=s.replace('e09834271dda414b5171718e181b43a9f15e1150',BASE).replace("shutil.copyfile(ROOT.parent/'R010/runtime/record_health_completion_001.py',R/'record_health_completion_001.py')",'')
 if name=='record_health_completion_001.py':s=s.replace('read-only native health/version completion; empty prior HORIZON_DOCTOR.txt retained','R012 read-only native health/version check; no inherited health result')
 (R/name).write_text(s,encoding='utf-8')
for n in ['owned','sessions','dispatches']:(R/n).mkdir()
for n in ['delivery','results','input/prompts']:(ROOT/n).mkdir(parents=True,exist_ok=True)
t0=datetime.datetime.fromisoformat('2026-10-19T13:25:42+00:00');end=t0+datetime.timedelta(hours=6);act='CB2D-R012-'+t0.strftime('%Y%m%dT%H%M%SZ')+'-'+str(uuid.uuid4())[:8]
put(R/'RUN_CLOCK.json',{'activation_id':act,'activation_id_basis':'new R012 activation only, not new native identity','round':'CB2D-R012','t0_utc':t0.isoformat(),'t0_epoch':t0.timestamp(),'t0_basis':'Actual first R012 clock read and preparatory work, included in cap','hard_end_utc':end.isoformat(),'hard_end_epoch':end.timestamp(),'max_seconds':21600,'old_windows_resumed':False,'quota_consumption_target':None})
put(R/'DISPATCH_GATE.json',{'status':'PREPARING','at_utc':now(),'activation_id':act})
b=(ROOT/'input/USER_REQUEST.md').read_bytes()
put(ROOT/'input/INPUT_BINDING.json',{'at_utc':now(),'task_commit':TASK,'baseline':BASE,'user_text':{'path':'input/USER_REQUEST.md','bytes':len(b),'sha256':sha(b),'encoding':'Visible user body saved UTF-8 LF with final newline, not a claim about transport bytes'},'frozen_task_files':checks,'manifest':{'path':'MANIFEST.json','bytes':len(blobs['MANIFEST.json']),'sha256':sha(blobs['MANIFEST.json'])},'probe_status':'UNREVIEWED_STANDARD_REFORMULATION_NOT_NEW_EXCLUSION','prior_attachment_E_TASK_adopted':False})
print(json.dumps({'PASS':True,'task_commit':TASK,'activation':act,'T0':t0.isoformat(),'hard_end':end.isoformat(),'branch':branch,'protected_files':len(old)}))
