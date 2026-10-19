from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R010';OG=OLD/'native/generation'
BASE='e09834271dda414b5171718e181b43a9f15e1150';GEOM='ce7d35d53c1c7ead4963a728ad03423a3107dbb8';PID='cb2d/CB2D-R001-20261016'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,v):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'NATIVE_PREPARATION.json').exists()
assert json.loads((R/'GOAL_ACTIVATION_READBACK.json').read_text(encoding='utf-8'))['after']['goal']['status']=='active'
assert json.loads((ROOT/'delivery/INPUT_FIXED_001_REMOTE_READBACK.json').read_text(encoding='utf-8'))['all_equal']
problem=git('show',BASE+':research/CB2D_UNIQUENESS/PROBLEM.md');assert sha(problem)=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
binding={'activation_id':clock['activation_id'],'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':PID,'goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','T0_utc':clock['t0_utc'],'HARD_END_utc':clock['hard_end_utc'],'baseline':BASE,'input_fixed_commit':'79dec955f01279bcd64cba53484ee8696015ff23','branch':'root/cb2d-r011-20261019','problem_sha256':sha(problem),'new_main_or_goal_created':False,'R001_original_binding':'runtime/ORIGINAL_PROJECT_BINDING_READ.json'}
put(R/'ACTIVATION_BINDING.json',binding);put(ROOT/'INPUT_BINDING.json',binding)
r001=['DEPENDENCIES.md','math/C/ACTIVE_FILLED_CELLS.md','math/ROOT_TWO_PHASE_CONTACT_001.md','math/ROOT_ERRATA_001.md','reviews/ROOT_ADJUDICATION.md','math/C/STREAM_VORTEX_PROPOSITION.md','math/B/BOUNDARY_JET_PROOF_001.md','math/C/EXPOSED_GEOMETRY_DRAFT.md','math/C/BOUNDARY_ORDER_AND_TRANSFER.md','math/ROOT_FULL_SOURCE_RADIATION_001.md','reviews/pde_review/FIRST_REPORT.md','reviews/physics_review/FIRST_REPORT.md']
r010=['REPORT.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md','DEPENDENCIES.md','MAIN_CONFLUENCE.md','results/frozen/A_001/PERSONAL_DERIVATION_001.md','results/frozen/R1_002/FIRST_REPORT_002.md','results/frozen/R1_002/RECONSTRUCTION_002.md','results/frozen/R1_002/REVIEW_SCOPE_002.json','results/frozen/B_002/PERSONAL_DERIVATION_002.md','results/frozen/C_002/PERSONAL_DERIVATION_002.md','results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md','results/frozen/MAIN_003/SCOPED_ADJUDICATION_003.md']
entries=[(GEOM,'research/CB2D_UNIQUENESS/rounds/R001/results/'+p,'R001/'+p) for p in r001]
entries.append((GEOM,'research/CB2D_UNIQUENESS/rounds/R001/PLANAR_STARTING_IDENTITIES.md','R001/PLANAR_STARTING_IDENTITIES.md'))
entries += [(BASE,'research/CB2D_UNIQUENESS/rounds/R010/'+p,'R010/'+p) for p in r010]
blobs={};checks=[]
for ref,p,rel in entries:
 b=git('show',ref+':'+p);assert (REPO/p).read_bytes()==b,p
 blobs[rel]=b;checks.append({'path':p,'reference_path':rel,'bytes':len(b),'sha256':sha(b),'fixed_commit':ref,'blob':git('rev-parse',ref+':'+p).decode().strip()})
put(R/'INPUT_VERIFICATION.json',{'at_utc':now(),'status':'PASS','fixed_sources':checks,'source_scope':'targeted baseline sources; hash verification is not a claim of actual proof reading or renewed acceptance'})
failure=(OG/'input/FAILURE_AND_PERSISTENCE_LIMITS.md').read_text(encoding='utf-8')+'\n\n# R011 current boundary\nR010 accepted only the specified exposed right-angle violation class in Cartesian graph parameters, reviewed by one nonauthor for A001 section 9. No complete X2/N2/M proof. B002 continuation, C002 full-kernel residual, MAIN003 synthesis are author-level calculations, not independently accepted. X0 (no bounded common fluid) removes the gluing obstruction only: material-intersection source still has nonzero original radiation and cannot be discarded. No default extra Taylor coefficients, rational-angle variants, source projection solvability, or renamed R009 reflection route. All original walls, nonzero body forcing for ph, resonance kernels, normal zeros, both phases and source remainders stay. No complete branch means no whole verification.\n'
base_agents=(OG/'AGENTS.md').read_text(encoding='utf-8').split('## CB2D-R010 current user contract')[0]
overlay='''\n## CB2D-R011 current human contract (takes precedence for this bounded round)
Continue SAME problem and native main/Goal, no replacement identities. Primary complete X0 is an intermediate target; X2/N2/M/original remain separate. UNIQUENESS_ONLY, no auxiliary physical illumination or matching search. Work only in the own R011 results directory named in the visible prompt. Read input/NEXT_TASK.md as operative actual human request; attached TASK is reference proposal only. Preserve file-recovered memory/search denials and absences; no retry/replay, direct memory storage writes, config/approval bypass, or invented success. Save visible mathematical artifacts and truthful read ledgers. No nested models, other roles, Git/service/control changes. Whole verifier only for complete exact original blueprint through coordinator; complete X0/general branch needs TWO fresh nonauthor reconstructions. Stop at hard deadline even without a theorem; honest CHECKPOINT allowed. Prefer substantive derivations; after first blocked attack attempt a materially different one, no time/token/file quota. Respect existing workspace boundary and mathematical rigor.\n'''
prepared=[]
for role in ['generation','A','B','C']:
 G=ROOT/'native'/role;G.mkdir(parents=True,exist_ok=True)
 (G/'AGENTS.md').write_text(base_agents+overlay,encoding='utf-8')
 for name in ['.agents','mcp']:shutil.copytree(OG/name,G/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'),dirs_exist_ok=True)
 if role=='generation':shutil.copytree(OG/'memory',G/'memory',ignore=shutil.ignore_patterns('__pycache__','*.pyc'),dirs_exist_ok=True)
 refs=G/'data'/f'{PID}.refs';refs.mkdir(parents=True,exist_ok=True)
 (G/'input').mkdir(exist_ok=True);(G/'runtime').mkdir(exist_ok=True)
 selected=[]
 for rel,b in blobs.items():
  if role=='A' and ('C_002/' in rel or 'MAIN_003/PERSONAL' in rel or rel.endswith('MAIN_CONFLUENCE.md')):continue
  if role=='B' and ('C_002/' in rel or 'STREAM_VORTEX' in rel):continue
  if role=='C' and ('R1_002/RECONSTRUCTION' in rel or 'A_001/' in rel or 'BOUNDARY_ORDER_AND_TRANSFER' in rel):continue
  q=refs/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);selected.append(rel)
 for src in [ROOT/'input/NEXT_TASK.md',ROOT/'input/ATTACHED_TASK.original.md',ROOT/'input/ADOPTED_SCOPE.md',ROOT/'input/INPUT_BINDING.json',R/'RUN_CLOCK.json',R/'ENVIRONMENT_READONLY.json',R/'HEALTH_COMPLETION_001.json']:(G/'input'/src.name).write_bytes(src.read_bytes())
 (G/'input/FAILURE_AND_PERSISTENCE_LIMITS.md').write_text(failure,encoding='utf-8')
 (G/'data'/f'{PID}.md').write_bytes(problem)
 put(G/'input/PROJECT_BINDING.json',binding)
 put(G/'input/EXACT_INPUTS.json',{'files':[c for c in checks if c['reference_path'] in selected],'fresh_author_context':role in ['A','B','C'],'old_round_memory_copied':role=='generation'})
 prepared.append({'role':role,'workspace':str(G),'reference_files':len(selected),'fresh_context':role!='generation'})
put(R/'NATIVE_PREPARATION.json',{'at_utc':now(),'same_problem':PID,'roles':prepared,'original_main_continuity':True,'memory_search_denials_not_replayed':True})
(R/'DISPATCH_GATE.json').write_text(json.dumps({'status':'OPEN_R011','at_utc':now(),'activation_id':clock['activation_id']})+'\n',encoding='utf-8')
print(json.dumps({'prepared':prepared,'fixed_sources':len(checks),'same_problem_sha256':sha(problem)}))
