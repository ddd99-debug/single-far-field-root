from pathlib import Path
import json,hashlib,shutil,subprocess,datetime,os
ROOT=Path(__file__).resolve().parents[1];REPO=ROOT.parents[3];R=ROOT/'runtime'
OLD=REPO/'research/CB2D_UNIQUENESS/rounds/R006';OG=OLD/'runtime/native/generation';G=ROOT/'native/generation'
BASE='f2dca3b52dd6849c7c80390443edceaec896e717';PID='cb2d/CB2D-R001-20261016'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not G.exists(),'Do not recreate an existing activation'
assert git('rev-parse','HEAD').decode().strip()==BASE
assert not git('diff','--name-only','HEAD').strip()
assert json.loads((R/'stop_probe/RESULT.json').read_text())['status']=='PASS_LOCAL_CONTROL_TEST'
armed=json.loads((R/'WATCHDOG_ARMED.json').read_text(encoding='utf-8'));assert not (R/'WATCHDOG_ERROR.json').exists()
assert datetime.datetime.now(datetime.timezone.utc).timestamp()<armed['deadline_epoch']
old_files=[]
for oldroot in sorted((REPO/'research/CB2D_UNIQUENESS/rounds').glob('R00[1-6]')):
 for p in sorted(oldroot.rglob('*')):
  if p.is_file() and not any(v in {'.git','__pycache__'} for v in p.relative_to(oldroot).parts):
   b=p.read_bytes();old_files.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
put(R/'OLD_ROUNDS_BYTE_BASELINE.json',{'recorded_at_utc':now(),'files':old_files})
branch='root/cb2d-r006-review-recovery-01-20261018'
assert not git('branch','--list',branch).strip()
request=['git','switch','-c',branch,BASE];put(R/'BRANCH_REQUEST.json',{'at_utc':now(),'argv':request})
result=subprocess.run(request,cwd=REPO,capture_output=True);put(R/'BRANCH_RETURN.json',{'at_utc':now(),'code':result.returncode,'stdout':result.stdout.decode(errors='replace'),'stderr':result.stderr.decode(errors='replace')});result.check_returncode()
(ROOT/'.gitattributes').write_bytes(b'* -text\n')
INST=Path(r'C:\Users\dell\src\Rethlas\agents\generation')
G.mkdir(parents=True)
shutil.copy2(INST/'AGENTS.md',G/'AGENTS.md')
for name in ['.agents','mcp']:
 shutil.copytree(INST/name,G/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
(G/'runtime').mkdir();(G/'input').mkdir()
shutil.copytree(OG/'memory'/PID,G/'memory'/PID)
memory=[{'path':p.relative_to(G/'memory'/PID).as_posix(),'sha256':sha(p.read_bytes())} for p in sorted((G/'memory'/PID).rglob('*')) if p.is_file()]
put(R/'NATIVE_MEMORY_CONTINUITY.json',{'same_problem_id':PID,'source':str(OG/'memory'/PID),'destination':str(G/'memory'/PID),'source_unchanged':True,'files':memory})
refs=G/'data'/f'{PID}.refs';refs.mkdir(parents=True)
shutil.copytree(OG/'data'/f'{PID}.refs',refs,dirs_exist_ok=True)
inventory=json.loads((OLD/'results/PROOF_INVENTORY.json').read_text(encoding='utf-8'))
for entry in inventory['proofs']:
 rel='research/CB2D_UNIQUENESS/rounds/R006/'+entry['publication_path'];b=git('show',BASE+':'+rel)
 assert sha(b)==entry['sha256'] and len(b)==entry['bytes'] and b==(OLD/entry['publication_path']).read_bytes()
 p=refs/'R006'/entry['publication_path'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
for rel in ['results/RESULT.md','results/DEPENDENCIES.md','results/RESUME.md','results/PROOF_INVENTORY.json','delivery/FINAL_STATUS.md']:
 p=OLD/rel
 if p.exists():
  dest=refs/'R006'/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(p.read_bytes())
problem=git('show',BASE+':research/CB2D_UNIQUENESS/PROBLEM.md');(G/'data'/f'{PID}.md').write_bytes(problem)
(G/'input/USER_REQUEST.md').write_bytes((ROOT/'input/USER_REQUEST.md').read_bytes())
(G/'input/RUN_CLOCK.json').write_bytes((R/'RUN_CLOCK.json').read_bytes())
(G/'input/CONTROL_EVENT_REVIEW.md').write_bytes((ROOT/'control/CONTROL_EVENT_REVIEW.md').read_bytes())
catalog=[{'file':p.relative_to(refs).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes()),'status':'ACQUIRED_NOT_READ'} for p in sorted(refs.rglob('*')) if p.is_file()]
put(R/'INPUT_CATALOG.json',{'fixed_baseline':BASE,'seven_proofs':inventory['proofs'],'reference_files':catalog})
clock=json.loads((R/'RUN_CLOCK.json').read_text())
binding={'ACTIVATION_ID':'01a14f2a-efef-7ac0-be01-d48fecbc8943','ACTIVATION_ID_basis':'actual current outer read_thread turn ID','control_run_id':clock['activation_id'],'native_execution_turn_id':'NOT_STARTED','RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':PID,'goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','goal_kept_paused':True,'T0_utc':clock['t0_utc'],'HARD_END_utc':clock['hard_end_utc'],'fixed_baseline':BASE,'branch':branch,'workspace':str(G),'problem_sha256':sha(problem),'new_main_or_goal_created':False}
put(R/'ACTIVATION_BINDING.json',binding);put(G/'runtime/RECOVERY_BINDING.json',binding)
put(R/'CONTROL_GATE_PASS.json',{'at_utc':now(),'status':'PASS','evidence':['stop_probe/RESULT.json','APP_GOAL_AFTER_INDEPENDENT_PAUSE.json','WATCHDOG_ARMED.json'],'scope':'Finite review with original Goal kept paused; local-process stop, provider cancellation not attested'})
print(json.dumps({'old_files':len(old_files),'refs':len(catalog),'seven_proofs':len(inventory['proofs']),'branch':branch,'workspace':str(G)}))
