"""Prepare a round-scoped native workspace continuing the SAME problem/main."""
import hashlib,json,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent; ROUND=R.parent; REPO=R.parents[4]
OLD=ROUND.parent/'R003'; BASE='bc186502cd5b1e35e47640b0dc34d61cc6199ba6'
TASK='d3c06eb9eb2349042485f9e02015217bec8db181'
INST=Path(r'C:\Users\dell\src\Rethlas\agents')
G=R/'native/generation'; V=R/'native/verification'; PID='cb2d/CB2D-R001-20261016'
def sha(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.now(timezone.utc).isoformat()
def write(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def exact(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists() and p.read_bytes()!=b:raise RuntimeError('Existing bytes differ: '+str(p))
    p.write_bytes(b)
def raw(path,commit=BASE):return subprocess.check_output(['git','show',commit+':'+path],cwd=REPO)
assert not G.exists(),'Existing native workspace: inspect; never reset.'
goal=json.loads((R/'GOAL_RESUME_OBSERVATION.json').read_text(encoding='utf-8'))['actual_get_goal_response']['goal']
assert goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b' and goal['status']=='active'
assert json.loads((R/'PREFLIGHT_REMOTE_READBACK.json').read_text())['all_byte_equal']
for role,dest in [('generation',G),('verification',V)]:
    dest.mkdir(parents=True)
    exact(dest/'AGENTS.md',(INST/role/'AGENTS.md').read_bytes())
    for name in ['.agents','mcp']+(['api','schemas','scripts'] if role=='verification' else []):
        if (INST/role/name).exists():shutil.copytree(INST/role/name,dest/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    (dest/'.codex').mkdir(exist_ok=True)
    if (INST/role/'.codex/agents').exists():shutil.copytree(INST/role/'.codex/agents',dest/'.codex/agents')
    config=(INST/role/'.codex/config.toml').read_text(encoding='utf-8-sig')
    config=config.replace('max_threads = 10','max_threads = 4').replace('max_depth = 3','max_depth = 1')
    config=config.replace(str(INST/role).replace('\\','/'),str(dest).replace('\\','/'))
    config=config.replace(str(dest/'.venv-win/Scripts/python.exe').replace('\\','/'),str(INST/role/'.venv-win/Scripts/python.exe').replace('\\','/'))
    (dest/'.codex/config.toml').write_text(config,encoding='utf-8')
    (dest/'runtime').mkdir(exist_ok=True)
problem=raw('research/CB2D_UNIQUENESS/PROBLEM.md')
exact(G/'data'/f'{PID}.md',problem)
refs=G/'data'/f'{PID}.refs';refs.mkdir(parents=True)
for name in ['TASK.md','NEW_PROBE.md','MANIFEST.json']:
    p='research/CB2D_UNIQUENESS/rounds/R004/'+name;b=raw(p,TASK)
    assert (REPO/p).read_bytes()==b
    exact(refs/'R004'/name,b)
exact(refs/'R004/HUMAN_REQUEST.md',(ROUND/'input/HUMAN_REQUEST.md').read_bytes())
exact(refs/'RUN_CLOCK.json',(R/'RUN_CLOCK.json').read_bytes())
exact(G/'runtime/RUN_CLOCK.json',(R/'RUN_CLOCK.json').read_bytes())
shutil.copytree(OLD/'runtime/native/generation/memory'/PID,G/'memory'/PID)
memory=[{'file':p.relative_to(G/'memory'/PID).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted((G/'memory'/PID).rglob('*')) if p.is_file()]
write(R/'MEMORY_CONTINUITY.json',{'same_native_problem_id':PID,'source':'R003/runtime/native/generation/memory/'+PID,'destination':'R004/runtime/native/generation/memory/'+PID,'meaning':'Exact continuation snapshot; no old-round mutation or new problem identity','files':memory})
need3=['RESULT.md','NEW_RELATION.md','DEPENDENCIES.md','RESUME.md','CASE_COVERAGE.md','TRANSFER_LEDGER.md','reviews/ROOT_ADJUDICATION.md',
 'math/M_ANGULAR_ARRIVALS_001.md','math/M_GENERIC_SOURCE_ARRIVALS_003.md','math/M_HARMONIC_DEFECT_006.md','math/M_ISOLATED_SOURCE_BARRIER_007.md','math/M_ACTION_DECK_COCYCLE_002.md','math/M_MIXED_COLLAR_004.md','math/M_CORNER_ORIENTATION_005_v2.md','math/FAILED_COMMON_SOURCE_FACTOR_008.md','math/FAILED_ENDPOINT_JET_BRIDGE_009.md',
 'lanes/B/SOURCE_ACTION_002.md','lanes/B/DECK_COCYCLE_005.md','lanes/A/MIXED_COLLAR_BRIDGE_004.md','reviews/joined_scope/R2/FIRST_REPORT.md',
 'reviews/final_source_scope/frozen/MANIFEST.json','reviews/final_source_scope/frozen/M_CORNER_ORIENTATION_005_v2.md','reviews/final_source_scope/frozen/M_HARMONIC_DEFECT_006.md','reviews/final_source_scope/frozen/M_ISOLATED_SOURCE_BARRIER_007.md','reviews/final_source_scope/R2/FIRST_REPORT.md','reviews/final_source_scope/R3/FIRST_REPORT.md']
need2=['math/M_GLOBAL_LOG_LIFT_004.md','lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md','lanes/I/INTERFACE_CHECK.md','lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md','math/M_DIAGONAL_CORNER_BARRIER_008.md']
need1=['math/ROOT_FULL_SOURCE_RADIATION_001.md','math/ROOT_ERRATA_001.md','math/B/MONODROMY_SOURCE_PAIRING_001.md','math/ROOT_TWO_PHASE_CONTACT_001.md','math/B/BOUNDARY_JET_PROOF_001.md']
index=[]
for rid,paths in [('R003',need3),('R002',need2),('R001',need1)]:
    for rel in paths:
        source='research/CB2D_UNIQUENESS/rounds/'+rid+'/results/'+rel;b=raw(source)
        assert (REPO/source).read_bytes()==b,source
        dest=refs/rid/'results'/rel;exact(dest,b)
        index.append({'baseline_commit':BASE,'repository_path':source,'local_reference':dest.relative_to(G).as_posix(),'bytes':len(b),'sha256':sha(b),'status':'ACQUIRED_NOT_READ'})
source='research/CB2D_UNIQUENESS/rounds/R003/delivery/REPORT.md';b=raw(source);dest=refs/'R003/delivery/REPORT.md';exact(dest,b)
index.append({'baseline_commit':BASE,'repository_path':source,'local_reference':dest.relative_to(G).as_posix(),'bytes':len(b),'sha256':sha(b),'status':'ACQUIRED_NOT_READ'})
write(refs/'BASELINE_INDEX.json',{'scope':'Targeted bearing bodies and exact review scopes only; acquisition is not reading. Ask supervisor for other exact bodies when needed.','files':index})
inventory=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,'--','research/CB2D_UNIQUENESS/rounds/R003/results','research/CB2D_UNIQUENESS/rounds/R002/results','research/CB2D_UNIQUENESS/rounds/R001/results'],cwd=REPO)
exact(refs/'BASELINE_PATH_INDEX.txt',inventory)
hashes=[]
for role,dest in [('generation',G),('verification',V)]:
    for p in sorted(dest.rglob('*')):
        rel=p.relative_to(dest)
        if p.is_file() and (rel.parts[0] in ['mcp','api','schemas','scripts','.agents','.codex'] or p.name=='AGENTS.md'):
            hashes.append({'role':role,'path':rel.as_posix(),'sha256':sha(p.read_bytes())})
write(R/'NATIVE_SOURCE_HASHES.json',{'prepared_at_utc':now(),'current_native_copies':hashes,'shared_installations_modified':False,'config_adaptations':'Only workspace paths and max_threads=4, max_depth=1; runtime sandbox is explicitly workspace-write.'})
write(R/'BOOTSTRAP_VERIFICATION.json',{'round':'CB2D-R004','fixed_task_commit':TASK,'mathematical_baseline':BASE,'same_problem_id':PID,'problem_bytes':len(problem),'problem_sha256':sha(problem),'all_selected_baseline_bytes_match':True,'source_map_entries':len(index),'memory_files':len(memory)})
print(json.dumps({'same_problem_id':PID,'baseline_files':len(index),'memory_files':len(memory),'native_source_files':len(hashes)}))
