from pathlib import Path
import json,hashlib,datetime,shutil,subprocess,os
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3]
REC=REPO/'research/CB2D_UNIQUENESS/recovery/R006_REVIEW_RECOVERY_01';OG=REC/'native/generation'
BASE='e4dbeae4ff28f0e7932890a87d65a255498d63f6';PID='cb2d/CB2D-R001-20261016'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def ext(p):return Path('\\\\?\\'+str(p.resolve()))
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'NATIVE_PREPARATION.json').exists()
assert json.loads((R/'GOAL_ACTIVATION_READBACK.json').read_text(encoding='utf-8'))['after']['goal']['status']=='active'
problem=git('show',BASE+':research/CB2D_UNIQUENESS/PROBLEM.md')
memory=[{'path':p.relative_to(OG/'memory'/PID).as_posix(),'sha256':sha(p.read_bytes())} for p in sorted((OG/'memory'/PID).rglob('*')) if p.is_file()]
prepared=[]
for role in ['generation','A','B','C']:
 G=ROOT/'native'/role
 assert not list((R/'dispatches').glob('*/DISPATCH.json')),'Preparation cannot overwrite dispatched role data'
 G.mkdir(parents=True,exist_ok=True)
 for name in ['AGENTS.md']:(G/name).write_bytes((OG/name).read_bytes())
 for name in ['.agents','mcp','data','memory']:
  shutil.copytree(ext(OG/name),ext(G/name),ignore=shutil.ignore_patterns('__pycache__','*.pyc'),dirs_exist_ok=True)
 refs=G/'data'/f'{PID}.refs';(G/'input').mkdir(exist_ok=True);(G/'runtime').mkdir(exist_ok=True)
 for part in ['delivery','reviews/frozen_author','reviews/frozen_checker','reviews/final_author_response']:
  for src in (REC/part).glob('*'):
   if src.is_file() and src.suffix in {'.md','.json','.mmd','.sha256'}:
    dest=refs/'RECOVERY'/part/src.name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(src.read_bytes())
 for name in ['TASK.md','MATH_START.md','SOURCES.json','MANIFEST.json']:
  (G/'input'/name).write_bytes((ROOT/name).read_bytes())
 for src in [ROOT/'input/USER_REQUEST.md',R/'RUN_CLOCK.json',R/'INPUT_VERIFICATION.json']:(G/'input'/src.name).write_bytes(src.read_bytes())
 (G/'data'/f'{PID}.md').write_bytes(problem)
 catalog=[{'file':p.relative_to(ext(refs)).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes()),'read_status':'ACQUIRED_NOT_READ'} for p in sorted(ext(refs).rglob('*')) if p.is_file()]
 # Normalize extended paths for the index only.
 for x in catalog:x['file']=x['file'].replace('\\','/')
 put(G/'input/REFERENCE_CATALOG.json',{'baseline':BASE,'files':catalog})
 prepared.append({'role':role,'workspace':str(G),'reference_count':len(catalog)})
put(R/'NATIVE_MEMORY_CONTINUITY.json',{'same_problem_id':PID,'source':str(OG/'memory'/PID),'destinations':[str(ROOT/'native'/x/'memory'/PID) for x in ['generation','A','B','C']],'historical_recovery_memory_only':True,'files':memory})
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
binding={'activation_id':clock['activation_id'],'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':PID,'goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','T0_utc':clock['t0_utc'],'HARD_END_utc':clock['hard_end_utc'],'baseline':BASE,'fixed_task_commit':'8ccd9e6453c15edc5b2ea77d1bc20fc185bc2533','branch':git('branch','--show-current').decode().strip(),'problem_sha256':sha(problem),'new_main_or_goal_created':False,'roles_are_isolated_registered_native_cli_children':True}
put(R/'ACTIVATION_BINDING.json',binding)
for row in prepared:put(Path(row['workspace'])/'input/PROJECT_BINDING.json',binding)
put(R/'NATIVE_PREPARATION.json',{'at_utc':now(),'same_problem':PID,'roles':prepared,'original_main_continuity':True})
put(R/'DISPATCH_GATE.json',{'status':'OPEN_R007','at_utc':now(),'activation_id':clock['activation_id']})
print(json.dumps({'prepared':prepared,'problem_sha256':sha(problem)}))
