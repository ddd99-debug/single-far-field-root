from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R009';OG=OLD/'native/generation'
BASE='921098754f8c262631d4b9f9b69273fa2c3ca8cd';TASK='2dadde7567c946ce3b5871f07f2351ea62312097';GEOM='ce7d35d53c1c7ead4963a728ad03423a3107dbb8';PID='cb2d/CB2D-R001-20261016'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,v):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'NATIVE_PREPARATION.json').exists()
assert json.loads((R/'GOAL_ACTIVATION_READBACK.json').read_text(encoding='utf-8'))['after']['goal']['status']=='active'
problem=git('show',BASE+':research/CB2D_UNIQUENESS/PROBLEM.md');assert sha(problem)=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
binding={'activation_id':clock['activation_id'],'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':PID,'goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','T0_utc':clock['t0_utc'],'HARD_END_utc':clock['hard_end_utc'],'baseline':BASE,'fixed_task_commit':TASK,'branch':'root/cb2d-r010-20261019','problem_sha256':sha(problem),'new_main_or_goal_created':False,'R001_original_binding':'runtime/ORIGINAL_PROJECT_BINDING_READ.json'}
put(R/'ACTIVATION_BINDING.json',binding);put(ROOT/'INPUT_BINDING.json',binding)
r001=['DEPENDENCIES.md','math/C/ACTIVE_FILLED_CELLS.md','math/ROOT_TWO_PHASE_CONTACT_001.md','math/ROOT_ERRATA_001.md','reviews/ROOT_ADJUDICATION.md','math/C/STREAM_VORTEX_PROPOSITION.md','math/B/BOUNDARY_JET_PROOF_001.md','math/C/EXPOSED_GEOMETRY_DRAFT.md','math/C/BOUNDARY_ORDER_AND_TRANSFER.md','math/ROOT_FULL_SOURCE_RADIATION_001.md','reviews/pde_review/FIRST_REPORT.md','reviews/physics_review/FIRST_REPORT.md']
r009=['REPORT.md','REPORT_SCOPE_NOTE_001.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md','DEPENDENCIES.md','RESUME.md','results/frozen/MAIN_004/PERSONAL_CONFLUENCE_004.md','results/frozen/MAIN_002/ACTUAL_OVAL_COVARIANCE_002.md','results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md','results/frozen/C_001/PERSONAL_DERIVATION_001.md']
entries=[]
for p in r001:entries.append((GEOM,'research/CB2D_UNIQUENESS/rounds/R001/results/'+p,'R001/'+p))
entries.append((GEOM,'research/CB2D_UNIQUENESS/rounds/R001/PLANAR_STARTING_IDENTITIES.md','R001/PLANAR_STARTING_IDENTITIES.md'))
for p in r009:entries.append((BASE,'research/CB2D_UNIQUENESS/rounds/R009/'+p,'R009/'+p))
entries.append((BASE,'research/CB2D_UNIQUENESS/rounds/R008/results/frozen/C_001/DIRECT_N2X2_001.md','R008/DIRECT_N2X2_001.md'))
blobs={};checks=[]
for ref,p,rel in entries:
 b=git('show',ref+':'+p);assert (REPO/p).read_bytes()==b,p
 blobs[rel]=b;checks.append({'path':p,'reference_path':rel,'bytes':len(b),'sha256':sha(b),'fixed_commit':ref,'blob':git('rev-parse',ref+':'+p).decode().strip()})
put(R/'INPUT_VERIFICATION.json',{'at_utc':now(),'status':'PASS','fixed_sources':checks,'source_scope':'targeted baseline files, no claim of independent reacceptance'})
failure='''# R010 已执行路线与持久化边界
R009主链没有排除任何实际类，M/N2/X2/原题均未证。指定合法反射路径可识别物理芽，但D-W=2U_phys和零壁上的W=D不使g=p+W为零。即使额外给全环域单值齐次继续，原源配对是 integral f I=0、integral f g=C；不得删除p或把g与I混同。两套源单层等值给双源变量张量，不能delta收缩成单源矩K=0。此机制冻结为默认路线，只有明确新输入才可重开。
两相局部有理角、gcd>=2、有限完整Jordan胞腔、本征重数>=2、流函数强制涡点均为旧必要性，不排除原同数据对。所有隐藏共同流体保留两套不同实际场。Theta非恒定不等于非零degree；不能假定相位单调或所有隐藏交点有限。ph带完整体强迫；正resolvent能量、支撑指数下界和丢弃全源正则项均已有失败诊断。抽象压力测试不等于物理同数据反例。
R008 main最终native memory追加缺失；R009 main/A/B memory以及main search存在自动审批拒绝，理由原样保留在旧日志。本轮从固定文件恢复，不重试这些拒绝动作、不换模型/通道/直接写库绕过、不伪造补写成功。不要调用memory_init/memory_append/memory_search/branch_update/search_arxiv_theorems去补旧操作；逐步保存本轮可见数学文件和read ledger。必要外部定理请先说明具体缺源并请求协调者供应，不让检索失败替代推导。
'''
overlay='''
## CB2D-R010 current user contract (takes precedence for this bounded round)
Continue the SAME existing problem and main/Goal; never create replacement identities. The user explicitly requires UNIQUENESS_ONLY, no auxiliary physical illumination or matching search. Work only in the own R010 results directory stated in the visible prompt. The current user requires file-based recovery, preserving denied memory/search actions and missing receipts. Do not retry/replay those actions or bypass approval; save visible mathematical artifacts locally, without writing memory storage directly. No nested models, agents, service/control changes, Git changes, or verifier calls for partial results. At the stated six-hour deadline stop even without a proof; checkpoint is legitimate. Only a complete original whole-problem blueprint may reach whole-problem verification through coordinator approval. Existing upstream mathematical rigor and workspace boundary remain in effect. Read input/FAILURE_AND_PERSISTENCE_LIMITS.md and actual current task.
'''
prepared=[]
for role in ['generation','A','B','C']:
 G=ROOT/'native'/role;G.mkdir(parents=True,exist_ok=True)
 (G/'AGENTS.md').write_bytes((OG/'AGENTS.md').read_bytes()+overlay.encode())
 for name in ['.agents','mcp']:
  shutil.copytree(OG/name,G/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'),dirs_exist_ok=True)
 if role=='generation':shutil.copytree(OG/'memory',G/'memory',ignore=shutil.ignore_patterns('__pycache__','*.pyc'),dirs_exist_ok=True)
 refs=G/'data'/f'{PID}.refs';refs.mkdir(parents=True,exist_ok=True)
 (G/'input').mkdir(exist_ok=True);(G/'runtime').mkdir(exist_ok=True)
 selected=[]
 for rel,b in blobs.items():
  if role in ['A','B'] and not rel.startswith('R001/'):continue
  if role=='C' and rel.startswith('R009/') and rel not in ['R009/results/frozen/C_001/PERSONAL_DERIVATION_001.md','R009/REPORT.md','R009/REPORT_SCOPE_NOTE_001.md','R009/REVIEW_SCOPE.md','R009/DEPENDENCIES.md']:continue
  q=refs/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);selected.append(rel)
 for src in [ROOT/'TASK.md',ROOT/'REVIEW_AND_SOURCES.md',ROOT/'MANIFEST.json',ROOT/'input/USER_INSTRUCTION.md',ROOT/'input/USER_INSTRUCTION_BINDING.json',R/'RUN_CLOCK.json',R/'TASK_VERIFICATION.json',R/'ENVIRONMENT_READONLY.json',R/'HEALTH_COMPLETION_001.json']:(G/'input'/src.name).write_bytes(src.read_bytes())
 (G/'input/FAILURE_AND_PERSISTENCE_LIMITS.md').write_text(failure,encoding='utf-8')
 (G/'data'/f'{PID}.md').write_bytes(problem)
 put(G/'input/PROJECT_BINDING.json',binding)
 put(G/'input/EXACT_INPUTS.json',{'files':[c for c in checks if c['reference_path'] in selected],'fresh_author_context':role in ['A','B','C'],'old_round_memory_copied':role=='generation'})
 prepared.append({'role':role,'workspace':str(G),'reference_files':len(selected),'fresh_context':role!='generation'})
put(R/'NATIVE_PREPARATION.json',{'at_utc':now(),'same_problem':PID,'roles':prepared,'original_main_continuity':True,'memory_search_denials_not_replayed':True})
(R/'DISPATCH_GATE.json').write_text(json.dumps({'status':'OPEN_R010','at_utc':now(),'activation_id':clock['activation_id']})+'\n',encoding='utf-8')
print(json.dumps({'prepared':prepared,'fixed_sources':len(checks),'same_problem_sha256':sha(problem)}))
