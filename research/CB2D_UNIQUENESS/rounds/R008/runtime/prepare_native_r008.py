from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R007';OG=OLD/'native/generation'
BASE='0f0373ac5c6011950026b861ad393df52f81283c';PID='cb2d/CB2D-R001-20261016'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def ext(p):return Path('\\\\?\\'+str(p.resolve()))
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'NATIVE_PREPARATION.json').exists()
assert json.loads((R/'GOAL_ACTIVATION_READBACK.json').read_text())['after']['goal']['status']=='active'
problem=git('show',BASE+':research/CB2D_UNIQUENESS/PROBLEM.md');assert sha(problem)=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
clock=json.loads((R/'RUN_CLOCK.json').read_text())
binding={'activation_id':clock['activation_id'],'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':PID,'goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','T0_utc':clock['t0_utc'],'HARD_END_utc':clock['hard_end_utc'],'baseline':BASE,'task_origin':'current human user message, fixed input/NEXT_TASK.md','branch':'root/cb2d-r008-20261019','problem_sha256':sha(problem),'new_main_or_goal_created':False}
put(R/'ACTIVATION_BINDING.json',binding)
srcs=['REPORT.md','PROOF_INVENTORY.md','PROOF_INVENTORY.json','REVIEW_SCOPE.md','DEPENDENCIES.md','RESUME.md']
stages=['MAIN_005','MAIN_004','B_002','B_SOURCE_CLASS_003','A_DEGENERATE_004','C_SOURCE_CLASS_005','R1_B_CONTINUATION_003','A_001','A_002','A_RESPONSE_003','C_SINGULAR_004','C_002','MAIN_002','MAIN_003']
prefix='research/CB2D_UNIQUENESS/rounds/R007/'
for stage in stages:
 for path in git('ls-tree','-r','--name-only',BASE,'--',prefix+'results/frozen/'+stage+'/').decode().splitlines():srcs.append(path[len(prefix):])
checks=[]
for rel in srcs:
 b=git('show',BASE+':research/CB2D_UNIQUENESS/rounds/R007/'+rel)
 assert (OLD/rel).read_bytes()==b,rel
 checks.append({'path':'R007/'+rel,'bytes':len(b),'sha256':sha(b),'fixed_commit':BASE})
put(R/'INPUT_VERIFICATION.json',{'at_utc':now(),'status':'PASS','task_is_current_user_input':True,'baseline':BASE,'same_problem':PID,'R007_exact_blob_checks':checks})
memory=[{'path':p.relative_to(OG/'memory'/PID).as_posix(),'sha256':sha(p.read_bytes())} for p in sorted((OG/'memory'/PID).rglob('*')) if p.is_file()]
prepared=[]
for role in ['generation','A','B','C']:
 G=ROOT/'native'/role;G.mkdir(parents=True,exist_ok=True)
 (G/'AGENTS.md').write_bytes((OG/'AGENTS.md').read_bytes())
 for name in ['.agents','mcp','data','memory']:
  shutil.copytree(ext(OG/name),ext(G/name),ignore=shutil.ignore_patterns('__pycache__','*.pyc'),dirs_exist_ok=True)
 refs=G/'data'/f'{PID}.refs';(G/'input').mkdir(exist_ok=True);(G/'runtime').mkdir(exist_ok=True)
 for rel in srcs:
  q=refs/'R007'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes((OLD/rel).read_bytes())
 for src in [ROOT/'input/NEXT_TASK.md',ROOT/'input/NEXT_TASK_BINDING.json',R/'RUN_CLOCK.json',R/'INPUT_VERIFICATION.json',R/'ENVIRONMENT_READONLY.json']:(G/'input'/src.name).write_bytes(src.read_bytes())
 (G/'data'/f'{PID}.md').write_bytes(problem)
 put(G/'input/PROJECT_BINDING.json',binding)
 put(G/'input/R007_EXACT_INPUTS.json',{'baseline':BASE,'files':checks})
 prepared.append({'role':role,'workspace':str(G),'R007_input_count':len(checks)})
put(R/'NATIVE_MEMORY_CONTINUITY.json',{'same_problem_id':PID,'source':str(OG/'memory'/PID),'source_round':'R007 completed original main','destinations':[str(ROOT/'native'/x/'memory'/PID) for x in ['generation','A','B','C']],'files':memory})
put(R/'NATIVE_PREPARATION.json',{'at_utc':now(),'same_problem':PID,'roles':prepared,'original_main_continuity':True})
put(R/'DISPATCH_GATE.json',{'status':'OPEN_R008','at_utc':now(),'activation_id':clock['activation_id']})
print(json.dumps({'prepared':prepared,'problem_sha256':sha(problem),'exact_R007_inputs':len(checks)}))

