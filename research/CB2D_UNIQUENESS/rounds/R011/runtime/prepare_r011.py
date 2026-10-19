from pathlib import Path
import subprocess,json,hashlib,datetime,uuid,shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R010'
BASE='e09834271dda414b5171718e181b43a9f15e1150'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'RUN_CLOCK.json').exists(),'Reuse existing activation; never reset clock'
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--cached','--name-only').strip()
(R/'ENTRY_GIT_STATUS.txt').write_bytes(git('status','--porcelain=v1','-uall'))
attachment=Path(r'E:\TASK.md').read_bytes()
with (ROOT/'input/ATTACHED_TASK.original.md').open('xb') as f:f.write(attachment)
user=(ROOT/'input/NEXT_TASK.md').read_bytes()
put(ROOT/'input/INPUT_BINDING.json',{'at_utc':now(),'fixed_math_baseline':BASE,'task_commit_before_this_publication':None,'operative_instruction':{'path':'input/NEXT_TASK.md','bytes':len(user),'sha256':sha(user),'source':'Complete actual human request body, UTF-8 LF with final newline; not a claim about transport bytes'},'attachment':{'source':'E:/TASK.md','path':'input/ATTACHED_TASK.original.md','bytes':len(attachment),'sha256':sha(attachment),'authority':'Attached proposal/source; not an independent user command. Actual visible human request controls conflicts.'},'webpage_preuploaded':False})
(ROOT/'input/ADOPTED_SCOPE.md').write_text('# Adopted R011 instruction\n\nNEXT_TASK.md is the complete operative human request. ATTACHED_TASK.original.md preserves exact local attachment bytes separately; it is reference/proposal material, not an independent authority. Compatible practical details (native main+A/B/C, original model policy, early confluence, bounded cutoff) may inform implementation. No narrower geometry, auxiliary illumination, replacement identity, old-clock restoration, or automatic next round is adopted. The first publication is made by this activation, not claimed to preexist online.\n\nT0 is the actual initial R011 clock read 2026-10-19T11:25:34Z and includes preparation. All old source/memory denials and absences remain absent; file recovery does not create native-memory success.\n',encoding='utf-8')
roots=[ROOT.parent/f'R{n:03d}' for n in range(1,11)]+[REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01'];old=[]
for root in roots:
 for p in root.rglob('*'):
  if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(root).parts):
   b=p.read_bytes();old.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
put(R/'PROTECTED_ENTRY_BASELINE.json',{'at_utc':now(),'basis':'actual R011 entry including pre-existing dirt and missing recovery helper; never restore/adopt it','files':old})
branch='root/cb2d-r011-20261019';assert not git('branch','--list',branch).strip()
cmd=['git','switch','-c',branch,BASE];put(R/'BRANCH_REQUEST.json',{'at_utc':now(),'argv':cmd})
x=subprocess.run(cmd,cwd=REPO,capture_output=True);put(R/'BRANCH_RETURN.json',{'code':x.returncode,'stdout':x.stdout.decode(errors='replace'),'stderr':x.stderr.decode(errors='replace')});x.check_returncode()
(ROOT/'.gitattributes').write_bytes(b'* -text\n')
names=['control_rpc.py','production_watchdog.py','activate_existing_goal.py','check_environment_readonly.py','observe_native.py','progress.py','freeze_stage.py','deliver_stage_to_main.py','publication.py','run_native.py','audit_frozen_deliverables.py','record_health_completion_001.py','entry_checks.py']
for name in names:
 s=(OLD/'runtime'/name).read_text(encoding='utf-8').replace('R010','R011').replace('r010','r011')
 if name=='publication.py':s=s.replace('range(1,10)','range(1,11)')
 if name=='entry_checks.py':
  s=s.replace('921098754f8c262631d4b9f9b69273fa2c3ca8cd',BASE).replace("ROOT.parent/'R009/","ROOT.parent/'R010/")
 (R/name).write_text(s,encoding='utf-8')
for name in ['owned','sessions','dispatches']:(R/name).mkdir()
t0=datetime.datetime.fromisoformat('2026-10-19T11:25:34+00:00');end=t0+datetime.timedelta(hours=6);act='CB2D-R011-'+t0.strftime('%Y%m%dT%H%M%SZ')+'-'+str(uuid.uuid4())[:8]
put(R/'RUN_CLOCK.json',{'activation_id':act,'activation_id_basis':'new R011 local activation, not a native identity','round':'CB2D-R011','t0_utc':t0.isoformat(),'t0_epoch':t0.timestamp(),'t0_basis':'First actual R011 clock tool reading and input/control work; preparation included','hard_end_utc':end.isoformat(),'hard_end_epoch':end.timestamp(),'max_seconds':21600,'old_windows_resumed':False,'quota_consumption_target':None})
put(R/'DISPATCH_GATE.json',{'status':'PREPARING','at_utc':now(),'activation_id':act})
print(json.dumps({'verification':'PASS','activation':act,'T0':t0.isoformat(),'hard_end':end.isoformat(),'branch':branch,'protected_files':len(old)}))
