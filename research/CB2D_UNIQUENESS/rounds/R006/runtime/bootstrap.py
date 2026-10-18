"""Same native problem continuation with fixed source bodies and no old writes."""
import hashlib,json,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;ROUND=R.parent;REPO=R.parents[4]
OLD=ROUND.parent/'R005';OG=OLD/'runtime/native/generation'
BASE='54f7103bc5fbc3c21ac86265a8fd97f708f2b705';MATH='f5b186aa48bf1b36d50439b5116a1755068e265f'
TASK='c1a8552dfc72addae57bdc91335dfcf1fbbaa20c';PID='cb2d/CB2D-R001-20261016'
INST=Path(r'C:\Users\dell\src\Rethlas\agents');G=R/'native/generation';V=R/'native/verification'
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def write(p,o):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def exact(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():assert p.read_bytes()==b,str(p)
    else:p.write_bytes(b)
def raw(p,commit=BASE):return subprocess.check_output(['git','show',commit+':'+p],cwd=REPO)
assert not G.exists(), 'Existing R006 native workspace: inspect rather than replace.'
assert read(R/'INPUT_BINDING.json')['RUN_ID']=='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
assert read(R/'GOAL_RESUME_OBSERVATION.json')['actual_get_goal_response']['goal']['status']=='active'
for role,dest in [('generation',G),('verification',V)]:
    dest.mkdir(parents=True);exact(dest/'AGENTS.md',(INST/role/'AGENTS.md').read_bytes())
    for name in ['.agents','mcp']+(['api','schemas','scripts'] if role=='verification' else []):
        if (INST/role/name).exists():shutil.copytree(INST/role/name,dest/name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    (dest/'.codex').mkdir(exist_ok=True)
    if (INST/role/'.codex/agents').exists():shutil.copytree(INST/role/'.codex/agents',dest/'.codex/agents')
    config=(INST/role/'.codex/config.toml').read_text(encoding='utf-8-sig')
    config=config.replace('max_threads = 10','max_threads = 4').replace('max_depth = 3','max_depth = 1')
    config=config.replace(str(INST/role).replace('\\','/'),str(dest).replace('\\','/'))
    config=config.replace(str(dest/'.venv-win/Scripts/python.exe').replace('\\','/'),str(INST/role/'.venv-win/Scripts/python.exe').replace('\\','/'))
    (dest/'.codex/config.toml').write_text(config,encoding='utf-8');(dest/'runtime').mkdir(exist_ok=True)
problem=raw('research/CB2D_UNIQUENESS/PROBLEM.md');assert sha(problem)=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
exact(G/'data'/f'{PID}.md',problem)
refs=G/'data'/f'{PID}.refs';refs.mkdir(parents=True)
for name in ['TASK.md','REVIEW_AND_TARGET.md','MANIFEST.json']:
    b=raw('research/CB2D_UNIQUENESS/rounds/R006/'+name,TASK)
    assert b==(ROUND/name).read_bytes();exact(refs/'R006'/name,b)
exact(refs/'R006/HUMAN_REQUEST.md',(ROUND/'input/HUMAN_REQUEST.md').read_bytes())
for dest in [refs/'RUN_CLOCK.json',G/'runtime/RUN_CLOCK.json']:exact(dest,(R/'RUN_CLOCK.json').read_bytes())
shutil.copytree(OG/'memory'/PID,G/'memory'/PID)
memory=[{'file':p.relative_to(G/'memory'/PID).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted((G/'memory'/PID).rglob('*')) if p.is_file()]
write(R/'MEMORY_CONTINUITY.json',{'same_native_problem_id':PID,'source':'R005/runtime/native/generation/memory/'+PID,'destination':'R006/runtime/native/generation/memory/'+PID,'meaning':'Exact same-problem snapshot; old append-only channels retained, no reset or old writes.','files':memory})
oldrefs=OG/'data'/f'{PID}.refs'
paths={row['repository_path'] for row in read(oldrefs/'BASELINE_INDEX.json')['files']}
for add in sorted(oldrefs.glob('ADDITIONAL_SOURCE_INDEX_*.json')):
    data=read(add)
    for row in data.get('files',data.get('records',[])):
        if row.get('repository_path'):paths.add(row['repository_path'])
r5=['RESULT.md','RESUME.md','SYNTHESIS_001.md','SYNTHESIS_002.md','DEPENDENCIES.md','CASE_COVERAGE.md','FIRST_OPEN_ARROW.md','NEW_RELATION.md','PROOF.md','ORIGINAL_PROBLEM.md',
 'reviews/corner_scope/ROOT_ADJUDICATION.md','reviews/corner_scope/frozen/FROZEN_MANIFEST.json','reviews/corner_scope/frozen/DEPENDENCIES.md','reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md',
 'reviews/corner_scope/R1/FIRST_REPORT.md','reviews/corner_scope/R2/FIRST_REPORT.md',
 'lanes/A/MIXED_BOUNDARY_SYMBOL_001.md','lanes/A/PHASE_AND_CURRENT_PROBE_002.md','lanes/A/MIXED_FINITE_FIBERS_003.md','lanes/A/FULL_SOURCE_PRODUCT_AND_CYCLE_004.md','lanes/A/PRODUCT_JUMPS_AND_GLOBAL_AVERAGING_005.md','lanes/A/INTERIOR_ALL_MODE_INTERCHANGE_006.md','lanes/A/ACTUAL_SOURCE_COLLAR_HARDY_007.md','lanes/A/FULL_ACTION_PRIMITIVE_REMAINDERS_008.md',
 'lanes/B/M006_MIXED_HIGH_SHEET_COMPACTNESS.md','lanes/B/M007_ACTUAL_INCOMING_RANGE.md','lanes/B/M008_TIME_REVERSAL_AND_SOURCE_TESTS.md','lanes/B/M009_TEMPERED_EXTENSION_AND_FLUX.md','lanes/B/M010_COMPLEX_ANNIHILATOR_INVERSE.md',
 'lanes/C/FINITE_DISK_COMPARISON_AND_ROUTE_DECISION_015.md','lanes/C/FULL_JUMP_CYCLE_PERIOD_010.md','lanes/C/ANNIHILATOR_CURRENT_AND_PERIOD_011.md','lanes/C/CURVED_OVAL_REFLECTION_REMAINDER_012.md','lanes/C/HARDY_REFLECTION_TRANSFER_013.md','lanes/C/EXPLICIT_HARDY_MEASURE_TRANSFER_TEST_014.md','lanes/C/ACTION_MULTIPLIER_CRITERION_009.md','lanes/C/OVAL_DEGREE_AND_SOURCE_PERIOD_008.md',
 'math/M_LOCAL_HARDY_GLOBAL_TRANSFER_010.md','math/M_PLANE_ANNIHILATED_CURRENT_007.md','math/M_FULL_REFLECTION_DEFECT_009.md','math/M_UNITARY_ATOM_STRESS_006.md','math/M_ATOMIC_COORDINATE_BALANCE_001.md']
# Use the actual fixed tree, not guessed source filenames.
tree=raw('research/CB2D_UNIQUENESS/rounds/R005/results/MANIFEST.json',MATH)
fixed_names=set(subprocess.check_output(['git','ls-tree','-r','--name-only',MATH,'--','research/CB2D_UNIQUENESS/rounds/R005/results'],cwd=REPO).decode().splitlines())
requested=['research/CB2D_UNIQUENESS/rounds/R005/results/'+x for x in r5]
missing=[x for x in requested if x not in fixed_names]
assert not missing, missing
paths.update(requested);paths.add('research/CB2D_UNIQUENESS/rounds/R005/delivery/REPORT.md')
index=[];prefix='research/CB2D_UNIQUENESS/rounds/'
for source in sorted(paths):
    commit=MATH if source.startswith('research/CB2D_UNIQUENESS/rounds/R005/results/') else BASE
    b=raw(source,commit);assert (REPO/source).read_bytes()==b,source
    dest=refs/source[len(prefix):];exact(dest,b)
    index.append({'baseline_commit':commit,'repository_path':source,'local_reference':dest.relative_to(G).as_posix(),'bytes':len(b),'sha256':sha(b),'status':'ACQUIRED_NOT_READ'})
write(refs/'BASELINE_INDEX.json',{'scope':'Targeted exact references; acquisition is not reading. Do not execute old round task instructions.','files':index})
frozen=read(OG/'results'/PID/'reviews/corner_scope/frozen/FROZEN_MANIFEST.json')
restored=[]
for row in frozen['entries']:
    src=OG/row['path'];assert src.resolve().is_relative_to(OG.resolve())
    b=src.read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256']
    dest=refs/'R005/frozen_c_inputs'/row['path'];exact(dest,b)
    restored.append(dict(row,restored_reference=dest.relative_to(G).as_posix(),status='EXACT_FROZEN_BYTES_RESTORED_NOT_NEW_REVIEW'))
assert len(restored)==19
write(refs/'R005/C_FROZEN_19_RESTORATION.json',{'original_frozen_manifest':'R005/results/reviews/corner_scope/frozen/FROZEN_MANIFEST.json','entries':restored,'scope':'Original frozen 19 inputs including the two actual primary-source returns. C review remains scoped; no new acceptance is inferred.'})
inventory=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,'--',*[f'research/CB2D_UNIQUENESS/rounds/R{i:03d}/results' for i in range(1,6)]],cwd=REPO)
exact(refs/'BASELINE_PATH_INDEX.txt',inventory)
hashes=[]
for role,dest in [('generation',G),('verification',V)]:
    for p in sorted(dest.rglob('*')):
        rel=p.relative_to(dest)
        if p.is_file() and (rel.parts[0] in ['mcp','api','schemas','scripts','.agents','.codex'] or p.name=='AGENTS.md'):
            hashes.append({'role':role,'path':rel.as_posix(),'sha256':sha(p.read_bytes())})
write(R/'NATIVE_SOURCE_HASHES.json',{'prepared_at_utc':datetime.now(timezone.utc).isoformat(),'current_native_copies':hashes,'shared_installations_modified':False,'config_adaptations':'Round-local workspace paths and max_threads=4/max_depth=1 only.'})
write(R/'BOOTSTRAP_VERIFICATION.json',{'round':'CB2D-R006','fixed_task_commit':TASK,'sealed_baseline':BASE,'mathematical_baseline':MATH,'same_problem_id':PID,'problem_bytes':len(problem),'problem_sha256':sha(problem),'source_map_entries':len(index),'frozen_C_inputs':len(restored),'memory_files':len(memory)})
print(json.dumps({'same_problem_id':PID,'baseline_files':len(index),'frozen_C_inputs':len(restored),'memory_files':len(memory),'native_source_files':len(hashes)}))
