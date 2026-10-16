"""Prepare the next immutable round workspace for the SAME native problem/main."""
import hashlib,json,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;ROUND=R.parent;REPO=R.parents[4]
OLD=ROUND.parent/'R002';BASE='8f32bc33759f9a789e597ddb8c09102970ae1e89'
INST=Path(r'C:\Users\dell\src\Rethlas\agents')
G=R/'native/generation';V=R/'native/verification';PID='cb2d/CB2D-R001-20261016'
def sha(b):return hashlib.sha256(b).hexdigest()
def now():return datetime.now(timezone.utc).isoformat()
def write(p,obj):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def exact(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists() and p.read_bytes()!=b:raise RuntimeError('Existing bytes differ: '+str(p))
    p.write_bytes(b)
def raw(path):return subprocess.check_output(['git','show',BASE+':'+path],cwd=REPO)
assert not G.exists(),'Existing native preparation: inspect; never reset or duplicate.'
goal=json.loads((R/'GOAL_RESUME_OBSERVATION.json').read_text(encoding='utf-8'))['actual_get_goal_response']['goal']
assert goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b' and goal['status']=='active'
pub=json.loads((R/'INPUT_PUBLICATION.json').read_text(encoding='utf-8'))
assert json.loads((R/'INPUT_REMOTE_READBACK.json').read_text())['all_byte_equal']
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
for source in (ROUND/'input').iterdir():
    if source.is_file():exact(refs/'R003'/source.name,source.read_bytes())
exact(refs/'RUN_CLOCK.json',(R/'RUN_CLOCK.json').read_bytes())
exact(G/'runtime/RUN_CLOCK.json',(R/'RUN_CLOCK.json').read_bytes())
shutil.copytree(OLD/'runtime/native/generation/memory'/PID,G/'memory'/PID)
memory=[{'file':p.name,'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted((G/'memory'/PID).glob('*')) if p.is_file()]
write(R/'MEMORY_CONTINUITY.json',{'same_native_problem_id':PID,'source':'R002/runtime/native/generation/memory/'+PID,'destination':'R003/runtime/native/generation/memory/'+PID,'meaning':'Exact continuation snapshot; old R001/R002 unchanged, same native identity','files':memory})
needed2=[
 'RESULT.md','DEPENDENCIES.md','RESUME.md','CASE_COVERAGE.md','TRANSFER_LEDGER.md','FIRST_OPEN_ARROW.md','reviews/ROOT_ADJUDICATION.md',
 'math/M_GLOBAL_LOG_LIFT_004.md','lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md','lanes/I/INTERFACE_CHECK.md',
 'lanes/L/FIRST_REPORT.md','lanes/L/FIRST_REPORT_BINDING.json','lanes/L/ISOLATED_END_ADDENDUM.md',
 'lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md','math/M_DIAGONAL_CORNER_BARRIER_008.md',
 'reviews/source_scope/frozen/ACTUAL_SOURCE_HARDY_SPLIT_001.md','reviews/source_scope/frozen/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md',
 'reviews/source_scope/FIRST_REPORT.md','math/M_FULL_CLASS_ZERO_COMPONENT_012.md','math/M_HIDDEN_CROSS_BARRIER_013.md','math/M_CROSS_PERRON_REPAIR_014.md',
 'lanes/X2/ACTUAL_BRANCH_COCYCLE_001.md','lanes/X2/RESULT.md','lanes/X1/RESULT.md']
needed1=[
 'RESULT.md','DEPENDENCIES.md','CASE_COVERAGE.md','TRANSFER_LEDGER.md',
 'math/ROOT_FULL_SOURCE_RADIATION_001.md','math/ROOT_ERRATA_001.md',
 'math/B/MONODROMY_SOURCE_PAIRING_001.md','math/ROOT_TWO_PHASE_CONTACT_001.md',
 'math/C/EXPOSED_GEOMETRY_DRAFT.md','math/C/ACTIVE_FILLED_CELLS.md','math/B/BOUNDARY_JET_PROOF_001.md']
index=[]
for round_id,files in [('R002',needed2),('R001',needed1)]:
    for rel in files:
        repo_path='research/CB2D_UNIQUENESS/rounds/'+round_id+'/results/'+rel
        b=raw(repo_path);dest=refs/round_id/'results'/rel;exact(dest,b)
        assert (REPO/repo_path).read_bytes()==b,repo_path
        index.append({'baseline_commit':BASE,'repository_path':repo_path,'local_reference':dest.relative_to(G).as_posix(),'bytes':len(b),'sha256':sha(b),'status':'ACQUIRED_NOT_READ'})
extra='research/CB2D_UNIQUENESS/rounds/R002/REVIEW_AND_MATHEMATICAL_START.md'
b=raw(extra);exact(refs/'R002/REVIEW_AND_MATHEMATICAL_START.md',b)
index.append({'baseline_commit':BASE,'repository_path':extra,'local_reference':(refs/'R002/REVIEW_AND_MATHEMATICAL_START.md').relative_to(G).as_posix(),'bytes':len(b),'sha256':sha(b),'status':'ACQUIRED_NOT_READ'})
write(refs/'BASELINE_INDEX.json',{'scope':'Only task-specific bearing files and dependency/scope indexes. Acquisition is not proof reading. Request additional exact baseline bodies only when needed.','files':index})
inventory=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,'--','research/CB2D_UNIQUENESS/rounds/R002/results','research/CB2D_UNIQUENESS/rounds/R001/results'],cwd=REPO)
exact(refs/'BASELINE_PATH_INDEX.txt',inventory)
for filename in ['SOURCE_CATALOG.json','SOURCE_ADDITIONS.jsonl','R002_SOURCE_ADDITIONS.jsonl']:
    p=OLD/'runtime/native/generation/data'/f'{PID}.refs'/filename
    if p.is_file():exact(refs/filename,p.read_bytes())
hashes=[]
for role,dest in [('generation',G),('verification',V)]:
    for p in sorted(dest.rglob('*')):
        rel=p.relative_to(dest)
        if p.is_file() and (rel.parts[0] in ['mcp','api','schemas','scripts','.agents','.codex'] or p.name=='AGENTS.md'):
            hashes.append({'role':role,'path':rel.as_posix(),'sha256':sha(p.read_bytes())})
write(R/'NATIVE_SOURCE_HASHES.json',{'prepared_at_utc':now(),'current_native_copies':hashes,'shared_installations_modified':False})
verification={'round':'CB2D-R003-20261016','input_commit':pub['input_commit'],'mathematical_baseline':BASE,'task_sha256':pub['task_sha256'],'problem_bytes':len(problem),'problem_sha256':sha(problem),'all_selected_baseline_bytes_match':True,'source_map_entries':len(index),'manifest_sha256':sha((ROUND/'input/MANIFEST.json').read_bytes())}
write(R/'INPUT_VERIFICATION.json',verification);write(refs/'INPUT_VERIFICATION.json',verification)
print(json.dumps({'same_problem_id':PID,'baseline_files':len(index),'memory_files':len(memory),'native_source_files':len(hashes),'input_commit':pub['input_commit']}))
