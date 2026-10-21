from pathlib import Path
import subprocess,json,hashlib,datetime,uuid,concurrent.futures
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R016'
BASE='43412bc6f74a28d98507c17b6289978d88bbb53f';TASK='7b4cbd72500ee42ee8daee88a6dbb8aa696ebb1b';BRANCH='root/cb2d-r017-20261021'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,v):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'RUN_CLOCK.json').exists()
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--cached','--name-only').strip()
t0=datetime.datetime.fromisoformat('2026-10-21T07:38:20+00:00');end=t0+datetime.timedelta(hours=6)
act='CB2D-R017-'+t0.strftime('%Y%m%dT%H%M%SZ')+'-'+str(uuid.uuid4())[:8]
put(R/'RUN_CLOCK.json',{'activation_id':act,'round':'CB2D-R017','mode':'TERMINAL_DUAL_TRACK','t0_utc':t0.isoformat(),'t0_epoch':t0.timestamp(),'t0_basis':'First actual R017 clock tool read; preparation included; no reset','hard_end_utc':end.isoformat(),'hard_end_epoch':end.timestamp(),'max_seconds':21600,'old_windows_resumed':False,'quota_consumption_target':None})
put(R/'DISPATCH_GATE.json',{'status':'PREPARING','at_utc':now(),'activation_id':act})
(R/'ENTRY_GIT_STATUS.txt').write_bytes(git('status','--porcelain=v1','-uall'))
roots=[ROOT.parent/f'R{n:03d}' for n in range(1,17)]+[REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01']
old=[]
for root in roots:
 for p in root.rglob('*'):
  if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(root).parts):
   b=p.read_bytes();old.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
put(R/'PROTECTED_ENTRY_BASELINE.json',{'at_utc':now(),'basis':'Actual R017 entry BEFORE branch switch; all R001-R016 and recovery including pre-existing dirty files and missing helper preserved','files':old})
prefix=ROOT.relative_to(REPO).as_posix()+'/'
names=['TASK.md','MATH_TARGETS.md','SOURCE_MAP.json','MANIFEST.json']
assert set(git('diff','--name-only',BASE,TASK).decode().splitlines())=={prefix+n for n in names}
x=subprocess.run(['git','switch','-c',BRANCH,TASK],cwd=REPO,capture_output=True)
put(R/'BRANCH_CREATION.json',{'at_utc':now(),'argv':['git','switch','-c',BRANCH,TASK],'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')});x.check_returncode()
bad=[e['path'] for e in old if not (REPO/e['path']).is_file() or sha((REPO/e['path']).read_bytes())!=e['sha256']]
put(R/'POST_SWITCH_PROTECTION.json',{'at_utc':now(),'checked':len(old),'changed':bad});assert not bad,bad
helpers=['control_rpc.py','production_watchdog.py','activate_existing_goal.py','check_environment_readonly.py','observe_native.py','progress.py','freeze_stage.py','deliver_stage_to_main.py','publication.py','run_native.py','audit_frozen_deliverables.py','audit_public_calls.py','record_health_completion_001.py','entry_checks.py','arm_control.py','deliver_scoped.py','publish_checkpoint.py','record_model_closure.py','request_early_close.py']
for name in helpers:
 s=(OLD/'runtime'/name).read_text(encoding='utf-8').replace('R016','R017').replace('r016','r017')
 if name=='publication.py':s=s.replace('range(1,16)','range(1,17)')
 if name=='entry_checks.py':s=s.replace('c2d3e65c704bf5fc94597bcf433f31768c12d313',BASE)
 (R/name).write_text(s,encoding='utf-8')
for n in ['owned','sessions','dispatches']:(R/n).mkdir()
for n in ['delivery','results','input/prompts']:(ROOT/n).mkdir(parents=True,exist_ok=True)
(ROOT/'.gitattributes').write_bytes(b'* -text\n')
blobs={n:git('show',TASK+':'+prefix+n) for n in names};manifest=json.loads(blobs['MANIFEST.json']);checks=[];corrections=[]
assert manifest['baseline']==BASE and manifest['mode']=='TERMINAL_DUAL_TRACK'
for e in manifest['files']:
 b=blobs[e['path']];blob=git('rev-parse',TASK+':'+prefix+e['path']).decode().strip()
 assert len(b)==e['bytes'] and sha(b)==e['sha256'] and blob==e['git_blob_sha1']
 checks.append({'path':e['path'],'bytes':len(b),'sha256':sha(b),'blob':blob,'manifest_equal':True})
for n,b in blobs.items():
 checkout=(ROOT/n).read_bytes()
 if checkout!=b:
  p=ROOT/'input/INITIAL_CHECKOUT_BYTES'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(checkout)
  assert checkout.replace(b'\r\n',b'\n')==b
  (ROOT/n).write_bytes(b);corrections.append({'path':n,'only_CRLF':True,'before':sha(checkout),'after':sha(b)})
put(R/'PREPARATION_CHECKOUT_CORRECTION.json',{'at_utc':now(),'files':corrections,'only_R017':True})
def remote(n):
 args=['wsl','-e','gh','api','-H','Accept: application/vnd.github.raw+json','repos/ddd99-debug/single-far-field-root/contents/'+prefix+n+'?ref='+TASK];attempts=[]
 for a in range(1,3):
  try:
   x=subprocess.run(args,capture_output=True,timeout=45);row={'attempt':a,'code':x.returncode,'bytes':len(x.stdout),'sha256':sha(x.stdout),'byte_equal':x.returncode==0 and x.stdout==blobs[n],'stderr':x.stderr.decode(errors='replace')}
  except subprocess.TimeoutExpired as e:row={'attempt':a,'byte_equal':False,'error':repr(e)}
  attempts.append(row)
  if row['byte_equal']:break
 return {'path':n,'attempts':attempts,'byte_equal':attempts[-1]['byte_equal']}
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(remote,names))
put(R/'FIXED_TASK_VERIFICATION.json',{'at_utc':now(),'task_commit':TASK,'mathematical_baseline':BASE,'manifest_checks':checks,'manifest_self_hash':sha(blobs['MANIFEST.json']),'remote_raw_fixed_commit':rows,'all_equal':all(x['byte_equal'] for x in rows),'status':'Byte verification only, not mathematical acceptance'})
assert all(x['byte_equal'] for x in rows)
u=(ROOT/'input/USER_REQUEST.md').read_bytes()
put(ROOT/'input/INPUT_BINDING.json',{'at_utc':now(),'task_commit':TASK,'baseline':BASE,'mode':'TERMINAL_DUAL_TRACK','user_request':{'path':'input/USER_REQUEST.md','bytes':len(u),'sha256':sha(u),'encoding':'Visible message UTF-8, not original transport bytes'},'frozen_task_files':checks,'manifest':{'path':'MANIFEST.json','bytes':len(blobs['MANIFEST.json']),'sha256':sha(blobs['MANIFEST.json'])},'math_targets_status':'UNREVIEWED_STANDARD_INTERFACES','branch':BRANCH,'branch_action_evidence':'runtime/BRANCH_CREATION.json'})
print(json.dumps({'PASS':True,'activation':act,'T0':t0.isoformat(),'hard_end':end.isoformat(),'protected_files':len(old),'all_fixed_inputs_equal':True}))
