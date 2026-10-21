from pathlib import Path
import json,hashlib,datetime,shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';OLD=ROOT.parent/'R016';PID='cb2d/CB2D-R001-20261016'
BASE='43412bc6f74a28d98507c17b6289978d88bbb53f';TASK='7b4cbd72500ee42ee8daee88a6dbb8aa696ebb1b'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def put(p,v):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
assert not (R/'NATIVE_PREPARATION.json').exists()
assert json.loads((R/'GOAL_ACTIVATION_READBACK.json').read_text())['after']['goal']['status']=='active'
rb=json.loads((ROOT/'delivery/INPUT_FIXED_001_REMOTE_READBACK.json').read_text());assert rb['all_equal']
problem=(ROOT/'input/references/CB2D_PROBLEM.md').read_bytes();assert sha(problem)=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
clock=json.loads((R/'RUN_CLOCK.json').read_text())
binding={'activation_id':clock['activation_id'],'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':PID,'goal_thread_id':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','T0_utc':clock['t0_utc'],'HARD_END_utc':clock['hard_end_utc'],'baseline':BASE,'fixed_task_commit':TASK,'input_fixed_commit':rb['commit'],'branch':'root/cb2d-r017-20261021','problem_sha256':sha(problem),'new_main_or_goal_created':False,'mode':'TERMINAL_DUAL_TRACK','original_binding':'runtime/ORIGINAL_PROJECT_BINDING_READ.json'}
put(R/'ACTIVATION_BINDING.json',binding);put(ROOT/'INPUT_BINDING.json',binding)
full={e['id']:e for e in json.loads((R/'FIXED_HISTORY_MANIFEST.json').read_text())['sources']}
base_agents=Path(r'C:\Users\dell\src\Rethlas\agents\generation\AGENTS.md').read_text(encoding='utf-8')
overlay='''
## CB2D-R017 explicit current user contract overrides older direction and unlimited workflow
TERMINAL_DUAL_TRACK: complete original uniqueness U and exact original-plane counterpair B are authorized. This supersedes ONLY the old UNIQUENESS_ONLY direction restriction in the frozen problem; all physical hypotheses and quantifiers remain. No auxiliary physical incidence, manuscript, old finiteness reproof, quota target or paid upgrade.
First read data/cb2d/CB2D-R001-20261016.md and input/USER_REQUEST.md, TASK.md, MATH_TARGETS.md, SOURCE_MAP.json, MANIFEST.json, PROJECT_BINDING.json and RUN_CLOCK.json. GL(2,R) equivalence is an unreviewed standard endpoint interface, not new source exclusion or inverse/existence. Preserve original k,d, coefficient-one p, both real phases, all walls, every actual source/normal zero/kernel/tail and hidden fluid.
Read only within this cwd. Write only your results directory given by prompt. No Git, Goal, services, global settings, permission changes, other project/round edits, role spawning or nested model calls. Original main resumes its original identity. P/C/R start fresh current-round contexts; first substantive P/C drafts independent before exchange. Requested gpt-6-astra/ultra; backend weights UNKNOWN. Keep existing on-request/auto_review workspace unelevated approvals. Preserve denials. Fixed files replace previously refused memory/search: do not call/retry memory_init/memory_append/memory_search/search_arxiv_theorems/branch_update or edit stores. Do not claim missing persistence succeeded. Supported primary-source web research is permitted; any theorem actually carried needs its exact assumptions and proof inspected.
Priority N2[2]: arbitrary LEGAL strictly nested smooth Jordan materials, COMPLETE real annular kernel exactly dimension two. No symmetry, star shape, low spectral index, analyticity, nonzero q or nonzero normal-pair assumptions. This is an intermediate gate, not a reduction of general N2. Higher multiplicity and X2 remain. Stronger original U/B or complete general branches take priority. P remains an independent proof researcher; never default to reviewing C's seed. C must choose actual geometry, check cheap full-spectrum/geometry/source obstructions, and recompute BOTH actual original far fields. R front-screens and attacks, retains a genuinely different direct probe. Main personally derives and cross-connects mathematics.
Freeze R016 C4 family, NN scanning and source-point-zero certification as default routes. Breaking symmetry, q zero or a matching winding integer is not a near-root. Source norm decrease is not physical far-field decrease. Complete-source GL2 matching permits common zeros and high order zeros; no division by normal/source without treating zero loci. At multiplicity above two preserve the full 2-by-m coefficient system. Keep all kernels, body forcing, full wall conormal and off-root transport. At fixed geometry changing representation coefficients cannot alter actual physical response. Exact double resonance is not two numerically selected modes. Strict nonlinear existence is allowed, but full residual/tails/real correction/cumulative geometry cost/separation/reach/support/different legal C-infinity endpoints must be paid.
R016 MAIN004 new H0/deformation parts remain AUTHOR; C003 source-zero certificate remains AUTHOR with independent full replay MISSING after EPERM before launch. Do not retry through another launcher/role/permission path or mislabel failure as acceptance/refutation. Revisit only if a new mainline truly depends on it for an explicit terminal purpose. Historical C023/R013 finite fibre retained, not re-proved. R005 C retains same actual source, same S, same original mu and review scope.
First obstruction must lead to genuinely different substantive attack or cross-combination, not renamed frozen tools. Do not wait for external formulas. Do not add two Taylor coefficients or another symmetry family as default main delivery. No whole-problem verification without a complete original blueprint. Mature complete N2[2]/general/U/B needs two fresh nonauthor full-chain rebuilds organized by coordinator. Reviewer-authored repairs are not self-accepted. Preserve actual visible prompts, files and failures; no fake service/Lean/memory success.
Each stage writes RESULT.md, STATE_DELTA.json, DEPENDENCY_GRAPH.mmd, full personal derivation, read ledger, and SHA256 manifest; retain numerical scripts/raw outputs and error classification. Use CHECKPOINT unless terminal contract met. Report N2[2], U, B, near-root, general N2/X2/X0/M separately. Stage return is not round completion. Unique T0 is 2026-10-21 07:38:20 UTC, hard end 13:38:20 UTC. Preparation included; six-hour maximum, no reset. Stop research at hard end; no automatic R018. Coordinator owns independent shutdown/publication. Stage prompts can impose earlier return times.
'''
common=['R016_REPORT','R016_REVIEW_SCOPE','R016_PROOF_INVENTORY','R001_FULL_SOURCE','R001_ERRATA']
specific={'generation':['R016_C001','R016_C002','R016_MAIN002','R016_MAIN003','R016_MAIN004','R016_P001','R016_P002','R016_R003','R016_R004','R016_R005','R016_SOURCE_FLOOR','R016_EVENT_LOCK','R015_MAIN004','R001_GEOMETRY','R001_ACTIVE_CELLS','R001_BOUNDARY_ORDER','R013_MAIN002'],
'P':['R016_C001','R016_P001','R016_P002','R016_MAIN003','R001_GEOMETRY','R001_ACTIVE_CELLS','R001_BOUNDARY_ORDER','R013_MAIN002','R013_REVIEW_SCOPE'],
'C':['R016_C001','R016_C002','R016_MAIN003','R016_MAIN004','R016_R004','R016_SOURCE_FLOOR','R016_EVENT_LOCK','R015_MAIN004'],
'R':['R016_C001','R016_MAIN003','R016_R004','R016_R005','R016_SOURCE_FLOOR','R015_MAIN004','R016_P002','R001_GEOMETRY','R001_BOUNDARY_ORDER']}
prepared=[];hashes=[]
for role in ['generation','P','C','R']:
 G=ROOT/'native'/role;G.mkdir(parents=True);(G/'AGENTS.md').write_text(base_agents+overlay,encoding='utf-8')
 for name in ['.agents','mcp']:shutil.copytree(OLD/'native/generation'/name,G/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
 refs=G/'data'/f'{PID}.refs';refs.mkdir(parents=True);(G/'input').mkdir();(G/'runtime').mkdir()
 ids=list(dict.fromkeys(common+specific[role]))
 for ident in ids:
  e=full[ident];(refs/Path(e['local']).name).write_bytes((ROOT/e['local']).read_bytes())
 for src in [ROOT/'TASK.md',ROOT/'MATH_TARGETS.md',ROOT/'SOURCE_MAP.json',ROOT/'MANIFEST.json',ROOT/'input/USER_REQUEST.md',ROOT/'input/INPUT_BINDING.json',R/'RUN_CLOCK.json',R/'ENVIRONMENT_READONLY.json',R/'HEALTH_COMPLETION_001.json']:(G/'input'/src.name).write_bytes(src.read_bytes())
 (G/'data'/f'{PID}.md').write_bytes(problem);put(G/'input/PROJECT_BINDING.json',binding)
 put(G/'input/EXACT_INPUTS.json',{'files':[full[s] for s in ids],'fresh_author_context':role!='generation','old_memory_payload_copied':False,'no_other_current_author_drafts_supplied_initially':True})
 for p in [G/'AGENTS.md',*sorted((G/'.agents').rglob('*')),*sorted((G/'mcp').rglob('*'))]:
  if p.is_file():hashes.append({'role':role,'path':p.relative_to(G).as_posix(),'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size})
 prepared.append({'role':role,'workspace':str(G),'reference_files':len(ids),'fresh_context':role!='generation','old_memory_payload_copied':False})
put(R/'NATIVE_CONTEXT_MANIFEST.json',{'at_utc':now(),'installed_base_agents_sha256':sha(base_agents.encode()),'isolated_runtime_origin':str(OLD/'native/generation'),'files':hashes})
put(R/'NATIVE_PREPARATION.json',{'at_utc':now(),'same_problem':PID,'roles':prepared,'original_main_continuity':True,'mode':'TERMINAL_DUAL_TRACK','memory_search_denials_not_replayed':True})
(R/'DISPATCH_GATE.json').write_text(json.dumps({'status':'OPEN_R017','at_utc':now(),'activation_id':clock['activation_id']})+'\n',encoding='utf-8')
print(json.dumps({'prepared':prepared,'input_commit':rb['commit']}))
