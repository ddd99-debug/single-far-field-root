"""Round-local native continuation; preserve original main/problem and all old bytes."""
import hashlib,json,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent; ROUND=R.parent; REPO=R.parents[4]
OLD=ROUND.parent/'R004'; BASE='c66cf34a1c866971627fbbf57b34439e2fb70628'
TASK='3211eaaa6a287d20c820cb15e80181d4aa9da02c'; PID='cb2d/CB2D-R001-20261016'
INST=Path(r'C:\Users\dell\src\Rethlas\agents'); G=R/'native/generation'; V=R/'native/verification'
def sha(b):return hashlib.sha256(b).hexdigest()
def write(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def exact(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():assert p.read_bytes()==b,str(p)
    else:p.write_bytes(b)
def raw(p,commit=BASE):return subprocess.check_output(['git','show',commit+':'+p],cwd=REPO)
assert not G.exists(),'Existing native workspace: inspect, never replace.'
binding=json.loads((R/'INPUT_BINDING.json').read_text(encoding='utf-8'))
assert binding['RUN_ID']=='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
assert json.loads((R/'GOAL_RESUME_OBSERVATION.json').read_text(encoding='utf-8'))['actual_get_goal_response']['goal']['status']=='active'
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
problem=raw('research/CB2D_UNIQUENESS/PROBLEM.md');exact(G/'data'/f'{PID}.md',problem)
refs=G/'data'/f'{PID}.refs';refs.mkdir(parents=True)
for name in ['TASK.md','MATHEMATICAL_TARGETS.md','MANIFEST.json']:
    b=raw('research/CB2D_UNIQUENESS/rounds/R005/'+name,TASK)
    assert b==(ROUND/name).read_bytes();exact(refs/'R005'/name,b)
exact(refs/'R005/HUMAN_REQUEST.md',(ROUND/'input/HUMAN_REQUEST.md').read_bytes())
for dest in [refs/'RUN_CLOCK.json',G/'runtime/RUN_CLOCK.json']:exact(dest,(R/'RUN_CLOCK.json').read_bytes())
shutil.copytree(OLD/'runtime/native/generation/memory'/PID,G/'memory'/PID)
memory=[{'file':p.relative_to(G/'memory'/PID).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted((G/'memory'/PID).rglob('*')) if p.is_file()]
write(R/'MEMORY_CONTINUITY.json',{'same_native_problem_id':PID,'source':'R004/runtime/native/generation/memory/'+PID,'destination':'R005/runtime/native/generation/memory/'+PID,'meaning':'Exact same-problem continuation snapshot, no reset and no old-round write','files':memory})
prior=json.loads((OLD/'runtime/native/generation/data'/f'{PID}.refs/BASELINE_INDEX.json').read_text(encoding='utf-8'))
paths={row['repository_path'] for row in prior['files']}
r4=['RESULT.md','SYNTHESIS_001.md','DEPENDENCIES.md','RESUME.md','CASE_COVERAGE.md','TRANSFER_LEDGER.md','NEW_RELATION.md','reviews/ROOT_ADJUDICATION.md',
'math/M_ACTUAL_MODAL_OFFSET_001_v2.md','math/M_NO_AFFINE_COMMON_COMPONENT_002_v2.md','math/M_CURVED_REFLECTION_DEFECT_003.md','math/M_FAILED_PHYSICAL_JET_TRANSFER_004.md',
'lanes/B/MIXED_CAUCHY_REMAINDER_002.md','lanes/B/MIXED_ACTION_FULL_SOURCE_001.md','lanes/B/LOCALIZED_ANGULAR_ACTION_003.md','lanes/B/RESULT.md',
'lanes/R004_A_SOURCE_CONSTANT/SIGNED_FORM_001.md','lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md','lanes/R004_A_SOURCE_CONSTANT/GLOBAL_PHASE_RESONANCE_004.md','lanes/R004_A_SOURCE_CONSTANT/SOURCE_SYMMETRY_LIMIT_005.md','lanes/R004_A_SOURCE_CONSTANT/NO_REAL_LINE_002.md',
'reviews/source_affine/FROZEN_MANIFEST.json','reviews/source_affine/frozen/M001_v2.md','reviews/source_affine/frozen/M002_v2.md','reviews/source_affine/R1/FIRST_REPORT.md','reviews/source_affine/R1/FIRST_REPORT_FREEZE.json','reviews/source_affine/R2/FIRST_REPORT.md','reviews/source_affine/R2/FIRST_REPORT_FREEZE.json']
paths.update('research/CB2D_UNIQUENESS/rounds/R004/results/'+rel for rel in r4)
paths.update(['research/CB2D_UNIQUENESS/rounds/R004/delivery/REPORT.md','research/CB2D_UNIQUENESS/rounds/R004/NEW_PROBE.md'])
paths.update('research/CB2D_UNIQUENESS/rounds/R001/results/'+rel for rel in ['math/C/ACTIVE_FILLED_CELLS.md','math/C/BOUNDARY_ORDER_AND_TRANSFER.md','math/C/EXPOSED_GEOMETRY_DRAFT.md','math/ROOT_SCOPED_PACKAGE.md','reviews/ROOT_ADJUDICATION.md','RESULT.md'])
index=[]
prefix='research/CB2D_UNIQUENESS/rounds/'
for source in sorted(paths):
    b=raw(source);assert (REPO/source).read_bytes()==b,source
    dest=refs/source[len(prefix):];exact(dest,b)
    index.append({'baseline_commit':BASE,'repository_path':source,'local_reference':dest.relative_to(G).as_posix(),'bytes':len(b),'sha256':sha(b),'status':'ACQUIRED_NOT_READ'})
write(refs/'BASELINE_INDEX.json',{'scope':'Targeted exact bodies and review bounds. Acquisition is not proof reading. Request further exact sources when bearing.','files':index})
inventory=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,'--','research/CB2D_UNIQUENESS/rounds/R001/results','research/CB2D_UNIQUENESS/rounds/R002/results','research/CB2D_UNIQUENESS/rounds/R003/results','research/CB2D_UNIQUENESS/rounds/R004/results'],cwd=REPO)
exact(refs/'BASELINE_PATH_INDEX.txt',inventory)
hashes=[]
for role,dest in [('generation',G),('verification',V)]:
    for p in sorted(dest.rglob('*')):
        rel=p.relative_to(dest)
        if p.is_file() and (rel.parts[0] in ['mcp','api','schemas','scripts','.agents','.codex'] or p.name=='AGENTS.md'):
            hashes.append({'role':role,'path':rel.as_posix(),'sha256':sha(p.read_bytes())})
write(R/'NATIVE_SOURCE_HASHES.json',{'prepared_at_utc':datetime.now(timezone.utc).isoformat(),'current_native_copies':hashes,'shared_installations_modified':False,'config_adaptations':'Only round-local workspace paths and capacity max_threads=4, max_depth=1.'})
write(R/'BOOTSTRAP_VERIFICATION.json',{'round':'CB2D-R005','fixed_task_commit':TASK,'mathematical_baseline':BASE,'same_problem_id':PID,'problem_bytes':len(problem),'problem_sha256':sha(problem),'all_selected_baseline_bytes_match':True,'source_map_entries':len(index),'memory_files':len(memory)})
print(json.dumps({'same_problem_id':PID,'baseline_files':len(index),'memory_files':len(memory),'native_source_files':len(hashes)}))
