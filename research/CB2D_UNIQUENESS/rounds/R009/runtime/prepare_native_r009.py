from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R008';OG=OLD/'native/generation'
BASE='a1d964c5e2ee721773036874f0d5c653997bcc5d';TASK='73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0';PID='cb2d/CB2D-R001-20261016'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,v):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def ext(p):return Path('\\\\?\\'+str(p.resolve()))
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'NATIVE_PREPARATION.json').exists()
assert json.loads((R/'GOAL_ACTIVATION_READBACK.json').read_text(encoding='utf-8'))['after']['goal']['status']=='active'
problem=git('show',BASE+':research/CB2D_UNIQUENESS/PROBLEM.md');assert sha(problem)=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
binding={'activation_id':clock['activation_id'],'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':PID,'goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','T0_utc':clock['t0_utc'],'HARD_END_utc':clock['hard_end_utc'],'baseline':BASE,'fixed_task_commit':TASK,'branch':'root/cb2d-r009-20261019','problem_sha256':sha(problem),'new_main_or_goal_created':False}
put(R/'ACTIVATION_BINDING.json',binding)
names=['REPORT.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md','DEPENDENCIES.md','RESUME.md']
stages={'MAIN_001','MAIN_002','MAIN_003','MAIN_004','MAIN_005','A_RESUME_003','B_001','B_SINGULAR_002','C_001','C_CORNER_REVIEW_002','R1_FINITE_REVIEW_005','R2_PZERO_REVIEW_004','R1_MU_REVIEW_RESUME_004','R2_AUDIT_CLOSE_003'}
prefix='research/CB2D_UNIQUENESS/rounds/R008/'
allpaths=git('ls-tree','-r','--name-only',BASE,'--',prefix).decode().splitlines()
paths=[]
for p in allpaths:
 rel=p[len(prefix):];parts=rel.split('/')
 if rel in names or (len(parts)>3 and parts[:2]==['results','frozen'] and parts[2] in stages):paths.append(p)
raw=subprocess.check_output(['git','cat-file','--batch'],input=('\n'.join(BASE+':'+p for p in paths)+'\n').encode(),cwd=REPO)
offset=0;blobs={};checks=[]
for p in paths:
 e=raw.index(b'\n',offset);head=raw[offset:e].decode().split();assert head[1]=='blob'
 size=int(head[2]);b=raw[e+1:e+1+size];offset=e+size+2;rel=p[len(prefix):]
 assert (OLD/rel).read_bytes()==b,rel
 blobs[rel]=b;checks.append({'path':'R008/'+rel,'bytes':len(b),'sha256':sha(b),'fixed_commit':BASE})
put(R/'INPUT_VERIFICATION.json',{'at_utc':now(),'status':'PASS','baseline':BASE,'fixed_task_commit':TASK,'same_problem':PID,'R008_exact_blob_checks':checks,'old_scope_unchanged':True})
memory=[{'path':p.relative_to(OG/'memory'/PID).as_posix(),'sha256':sha(p.read_bytes())} for p in sorted((OG/'memory'/PID).rglob('*')) if p.is_file()]
prepared=[]
warning='R008 MAIN005 的最终 verification_reports memory_append 曾被自动审批拒绝，尚无成功回执。此处原 memory 可能滞后。数学状态采用固定 R008 REPORT、MAIN005 最终裁决/ledger及准确冻结稿；不得通过换通道、换模型、直接写库或重试替代旧失败。本轮不恢复该行政追加，也不为其开恢复轮。新 R009 工作仅走原获准接口，拒绝保留一次并停止该动作。\n'
for role in ['generation','A','B','C']:
 G=ROOT/'native'/role;G.mkdir(parents=True,exist_ok=True)
 (G/'AGENTS.md').write_bytes((OG/'AGENTS.md').read_bytes())
 for name in ['.agents','mcp','data','memory']:
  shutil.copytree(ext(OG/name),ext(G/name),ignore=shutil.ignore_patterns('__pycache__','*.pyc'),dirs_exist_ok=True)
 refs=G/'data'/f'{PID}.refs';(G/'input').mkdir(exist_ok=True);(G/'runtime').mkdir(exist_ok=True)
 for rel,b in blobs.items():
  q=refs/'R008'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
 for src in [ROOT/'TASK.md',ROOT/'MATH_AND_SOURCES.md',ROOT/'MANIFEST.json',ROOT/'input/USER_INSTRUCTION.md',ROOT/'input/USER_INSTRUCTION_BINDING.json',R/'RUN_CLOCK.json',R/'INPUT_VERIFICATION.json',R/'TASK_VERIFICATION.json']:(G/'input'/src.name).write_bytes(src.read_bytes())
 if (R/'ENVIRONMENT_READONLY.json').exists():(G/'input/ENVIRONMENT_READONLY.json').write_bytes((R/'ENVIRONMENT_READONLY.json').read_bytes())
 (G/'input/MEMORY_CONTINUITY_LIMIT.md').write_text(warning,encoding='utf-8')
 (G/'data'/f'{PID}.md').write_bytes(problem)
 put(G/'input/PROJECT_BINDING.json',binding)
 put(G/'input/R008_EXACT_INPUTS.json',{'baseline':BASE,'files':checks})
 prepared.append({'role':role,'workspace':str(G),'R008_input_count':len(checks)})
put(R/'NATIVE_MEMORY_CONTINUITY.json',{'same_problem_id':PID,'source':str(OG/'memory'/PID),'source_round':'R008 original main with explicitly incomplete final append','files':memory,'no_bypass_or_replay_of_denied_append':True})
put(R/'NATIVE_PREPARATION.json',{'at_utc':now(),'same_problem':PID,'roles':prepared,'original_main_continuity':True})
(R/'DISPATCH_GATE.json').write_text(json.dumps({'status':'OPEN_R009','at_utc':now(),'activation_id':clock['activation_id']})+'\n',encoding='utf-8')
print(json.dumps({'prepared':prepared,'problem_sha256':sha(problem),'exact_R008_inputs':len(checks)}))
