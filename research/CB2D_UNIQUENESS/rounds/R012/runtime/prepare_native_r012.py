from pathlib import Path
import json,hashlib,datetime,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';REPO=ROOT.parents[3];OLD=ROOT.parent/'R011';OG=OLD/'native/generation'
BASE='936a76dabc63b4c4e1a66aed47b15b711a17011d';TASK='78ddd8bcad0c70746ac9fc31b3eea945fd646f8f';GEOM='ce7d35d53c1c7ead4963a728ad03423a3107dbb8';PID='cb2d/CB2D-R001-20261016'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,v):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
def git(*a):return subprocess.check_output(['git',*a],cwd=REPO)
assert not (R/'NATIVE_PREPARATION.json').exists()
assert json.loads((R/'GOAL_ACTIVATION_READBACK.json').read_text(encoding='utf-8'))['after']['goal']['status']=='active'
rb=json.loads((ROOT/'delivery/INPUT_FIXED_001_REMOTE_READBACK.json').read_text(encoding='utf-8'));assert rb['all_equal']
problem=git('show',BASE+':research/CB2D_UNIQUENESS/PROBLEM.md');assert sha(problem)=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
binding={'activation_id':clock['activation_id'],'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':PID,'goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','T0_utc':clock['t0_utc'],'HARD_END_utc':clock['hard_end_utc'],'baseline':BASE,'fixed_task_commit':TASK,'input_fixed_commit':rb['commit'],'branch':'root/cb2d-r012-20261019','problem_sha256':sha(problem),'new_main_or_goal_created':False,'R001_original_binding':'runtime/ORIGINAL_PROJECT_BINDING_READ.json'}
put(R/'ACTIVATION_BINDING.json',binding);put(ROOT/'INPUT_BINDING.json',binding)
common011=['REPORT.md','PROOF_INVENTORY.md','REVIEW_SCOPE.md','CONTROL_AND_DELIVERY.md','results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md']
extra011=['results/frozen/A_001/PERSONAL_DERIVATION_001.md','results/frozen/R1_002/FIRST_REPORT_002.md','results/frozen/R1_002/RECONSTRUCTION_002.md','results/frozen/R1_002/REVIEW_SCOPE_002.json','results/frozen/MAIN_003/ROOT_ADJUDICATION_003.md','results/frozen/B_001/PERSONAL_DERIVATION_001.md','results/frozen/C_001/PERSONAL_DERIVATION_001.md','results/frozen/C_002/PERSONAL_DERIVATION_002.md','results/frozen/C_002/CROSS_CHALLENGE_002.md','results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md','results/frozen/MAIN_002/PERSONAL_DERIVATION_002.md']
geom=['DEPENDENCIES.md','math/C/ACTIVE_FILLED_CELLS.md','math/C/EXPOSED_GEOMETRY_DRAFT.md','math/C/BOUNDARY_ORDER_AND_TRANSFER.md','math/ROOT_TWO_PHASE_CONTACT_001.md','math/ROOT_ERRATA_001.md','math/ROOT_FULL_SOURCE_RADIATION_001.md','reviews/ROOT_ADJUDICATION.md']
entries=[(BASE,'research/CB2D_UNIQUENESS/rounds/R011/'+p,'R011/'+p) for p in common011+extra011]+[(GEOM,'research/CB2D_UNIQUENESS/rounds/R001/results/'+p,'R001/'+p) for p in geom]
blobs={};checks=[]
for ref,p,rel in entries:
 b=git('show',ref+':'+p);assert (REPO/p).read_bytes()==b,p
 blobs[rel]=b;checks.append({'path':p,'reference_path':rel,'bytes':len(b),'sha256':sha(b),'fixed_commit':ref,'blob':git('rev-parse',ref+':'+p).decode().strip()})
put(R/'INPUT_VERIFICATION.json',{'at_utc':now(),'status':'PASS','fixed_sources':checks,'source_scope':'Targeted immutable sources, role-specific packets; hash binding is not proof reading or renewed acceptance'})
failure=(OG/'input/FAILURE_AND_PERSISTENCE_LIMITS.md').read_text(encoding='utf-8')+'''\n\n# R012 current boundary
R011 accepted only the A001 §§5–7 exact spectral/area violating family at AUDIT_FINDING_ONLY after one fresh scoped reconstruction. Full X0/X2/N2/M/original unproved. Its full exterior zero-response and clamped-source calculations did not kill positive interior energy. Standard exposed-interface gluing in R012 MATH_AND_SOURCES is unreviewed calibration, not a new exclusion; original own-wall qj may be recovered by forward uniqueness only after complete exposed matching, never chosen freely. Aim for original q* simultaneous full normal-trace incompatibility, not finite-dimensionality/projection definition or circular separation. R009 reflection route remains frozen. Preserve earlier memory/search refusals/absences: no API retry, direct storage bypass, or manufactured success. R012 copies no old native memory payload; actual math comes from fixed files and preserved main identity/history, not a newly initialized problem.
'''
base_agents=Path(r'C:\Users\dell\src\Rethlas\agents\generation\AGENTS.md').read_text(encoding='utf-8')
overlay='''\n## CB2D-R012 current human contract (takes precedence for this bounded round)
Continue SAME problem and native main/Goal. Read input/USER_REQUEST.md and frozen TASK.md/MATH_AND_SOURCES.md/MANIFEST.json. UNIQUENESS_ONLY; no auxiliary physical illumination/matching or free actual density search. Complete X0 preferred; X2/N2/M/original remain separate. Work only in own R012 results directory specified by visible prompt. Keep original k,d, coefficient-one p, both phases, all walls/sources/normal zeros/full resonance kernels/hidden fluid. Preserve denied memory/search and missing persistence: do not call or retry memory/search APIs or directly write their stores; fixed files are authorized mathematical state. No replacement identity, nested models, other roles, Git, configuration, permission, service or Goal operations. Native configuration remains Astra/ultra with existing approvals; no bypass. A complete branch needs TWO fresh nonauthor full reconstructions via coordinator; whole verifier only complete exact original blueprint. A bounded CHECKPOINT after actual distinct attacks and nonleading challenge is allowed; hard deadline always stops mathematical/model work, no quota target or automatic R013. Save full proofs/failures/dependencies and honest exact reading ledgers. Standard gluing is brief calibration, not primary output. Actual new constraint must independently connect to fixed q*, not abstract separation after assuming its nonmembership.\n'''
prepared=[]
for role in ['generation','A','B','C']:
 G=ROOT/'native'/role;G.mkdir(parents=True,exist_ok=True)
 (G/'AGENTS.md').write_text(base_agents+overlay,encoding='utf-8')
 for name in ['.agents','mcp']:shutil.copytree(OG/name,G/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'),dirs_exist_ok=True)
 refs=G/'data'/f'{PID}.refs';refs.mkdir(parents=True,exist_ok=True)
 (G/'input').mkdir(exist_ok=True);(G/'runtime').mkdir(exist_ok=True)
 selected=[]
 for rel,b in blobs.items():
  if role in ['A','B'] and any(x in rel for x in ['R1_002/','C_001/','C_002/','MAIN_001/']):continue
  if role=='A' and 'B_001/' in rel:continue
  if role=='C' and any(x in rel for x in ['R1_002/RECONSTRUCTION','A_001/','B_001/','BOUNDARY_ORDER_AND_TRANSFER']):continue
  q=refs/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);selected.append(rel)
 for src in [ROOT/'TASK.md',ROOT/'MATH_AND_SOURCES.md',ROOT/'MANIFEST.json',ROOT/'input/USER_REQUEST.md',ROOT/'input/INPUT_BINDING.json',R/'RUN_CLOCK.json',R/'ENVIRONMENT_READONLY.json',R/'HEALTH_COMPLETION_001.json']:(G/'input'/src.name).write_bytes(src.read_bytes())
 (G/'input/FAILURE_AND_PERSISTENCE_LIMITS.md').write_text(failure,encoding='utf-8')
 (G/'data'/f'{PID}.md').write_bytes(problem)
 put(G/'input/PROJECT_BINDING.json',binding)
 put(G/'input/EXACT_INPUTS.json',{'files':[c for c in checks if c['reference_path'] in selected],'fresh_author_context':role in ['A','B','C'],'old_round_memory_payload_copied':False})
 prepared.append({'role':role,'workspace':str(G),'reference_files':len(selected),'fresh_context':role!='generation','old_memory_payload_copied':False})
put(R/'NATIVE_PREPARATION.json',{'at_utc':now(),'same_problem':PID,'roles':prepared,'original_main_continuity':True,'memory_search_denials_not_replayed':True})
(R/'DISPATCH_GATE.json').write_text(json.dumps({'status':'OPEN_R012','at_utc':now(),'activation_id':clock['activation_id']})+'\n',encoding='utf-8')
print(json.dumps({'prepared':prepared,'fixed_sources':len(checks),'same_problem_sha256':sha(problem)}))
