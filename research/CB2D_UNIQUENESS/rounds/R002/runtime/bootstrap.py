import hashlib,json,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path

R=Path(__file__).resolve().parent
ROUND=R.parent
REPO=ROUND.parents[3]
OLD=REPO/'research/CB2D_UNIQUENESS/rounds/R001'
FIXED='8da5b32783817210103ffea8e2ec253fa61604ff'
BASE='ce7d35d53c1c7ead4963a728ad03423a3107dbb8'
INST=Path(r'C:\Users\dell\src\Rethlas\agents')
G=R/'native/generation'
V=R/'native/verification'
PID='cb2d/CB2D-R001-20261016'

def sha(b): return hashlib.sha256(b).hexdigest()
def raw(ref,path): return subprocess.check_output(['git','show',ref+':'+path],cwd=REPO)
def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def exact(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists() and path.read_bytes()!=data: raise RuntimeError('Different existing bytes: '+str(path))
    path.write_bytes(data)

if (R/'ACTIVATION_BINDING.json').exists(): raise SystemExit('Existing activation: inspect and reuse; do not bootstrap again.')
(ROUND/'input').mkdir(exist_ok=True)
(ROUND/'.gitattributes').write_bytes(b'* -text\n')
manifest_path='research/CB2D_UNIQUENESS/rounds/R002/MANIFEST.json'
mraw=raw(FIXED,manifest_path)
manifest=json.loads(mraw)
assert manifest['baseline']==BASE
checks=[]
for row in manifest['files']:
    data=raw(FIXED,row['path'])
    blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    assert len(data)==row['bytes'] and sha(data)==row['sha256'] and blob==row['git_blob_sha1'],row['path']
    # Checkout text conversion is not the original-byte authority; pinned blobs are.
    (REPO/row['path']).write_bytes(data)
    exact(ROUND/'input'/Path(row['path']).name,data)
    checks.append({**row,'verified':True})
(REPO/manifest_path).write_bytes(mraw)
exact(ROUND/'input/MANIFEST.original.json',mraw)
source_map=json.loads((ROUND/'input/SOURCE_MAP.json').read_text(encoding='utf-8'))
source_checks=[]
for row in source_map['sources']:
    data=raw(BASE,row['path'])
    blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    if 'git_blob_sha1' in row: assert blob==row['git_blob_sha1'],row['path']
    assert (REPO/row['path']).read_bytes()==data,row['path']
    source_checks.append({'path':row['path'],'bytes':len(data),'sha256':sha(data),'git_blob_sha1':blob,'declared_blob_match':blob==row.get('git_blob_sha1',blob),'acquisition_not_reading':True})
write(R/'INPUT_VERIFICATION.json',{'task':'CB2D-R002-20261016','fixed_commit':FIXED,'baseline':BASE,'checked_at_utc':datetime.now(timezone.utc).isoformat(),'all_passed':True,'manifest_sha256':sha(mraw),'files':checks,'source_map_checks':source_checks})

oldfiles=[]
for p in sorted(OLD.rglob('*')):
    if p.is_file():
        b=p.read_bytes();oldfiles.append({'path':p.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
write(R/'R001_IMMUTABILITY_BASELINE.json',{'observed_at_utc':datetime.now(timezone.utc).isoformat(),'files':oldfiles})

for role,dest in [('generation',G),('verification',V)]:
    dest.mkdir(parents=True,exist_ok=True)
    exact(dest/'AGENTS.md',(INST/role/'AGENTS.md').read_bytes())
    for name in ['.agents','mcp']+(['api','schemas','scripts'] if role=='verification' else []):
        if (INST/role/name).exists(): shutil.copytree(INST/role/name,dest/name,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    (dest/'.codex').mkdir(exist_ok=True)
    if (INST/role/'.codex/agents').exists(): shutil.copytree(INST/role/'.codex/agents',dest/'.codex/agents',dirs_exist_ok=True)
    config=(INST/role/'.codex/config.toml').read_text(encoding='utf-8-sig')
    config=config.replace('max_threads = 10','max_threads = 4').replace('max_depth = 3','max_depth = 1')
    config=config.replace(str(INST/role).replace('\\','/'),str(dest).replace('\\','/'))
    config=config.replace(str(dest/'.venv-win/Scripts/python.exe').replace('\\','/'),str(INST/role/'.venv-win/Scripts/python.exe').replace('\\','/'))
    (dest/'.codex/config.toml').write_text(config,encoding='utf-8')

# Reuse the exact mathematical problem and its existing native memory identity.
problem=raw(BASE,'research/CB2D_UNIQUENESS/PROBLEM.md')
exact(G/'data'/f'{PID}.md',problem)
refs=G/'data'/f'{PID}.refs'
refs.mkdir(parents=True,exist_ok=True)
for p in (ROUND/'input').iterdir():
    if p.is_file(): exact(refs/'R002'/p.name,p.read_bytes())
shutil.copytree(OLD/'runtime/native/generation/memory'/PID,G/'memory'/PID,dirs_exist_ok=False)
copied_memory=[]
for p in sorted((G/'memory'/PID).glob('*')):
    if p.is_file(): copied_memory.append({'file':p.name,'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())})
write(R/'MEMORY_CONTINUITY.json',{'same_native_problem_id':PID,'source':'R001/runtime/native/generation/memory/'+PID,'destination':'R002/runtime/native/generation/memory/'+PID,'meaning':'Exact continuation snapshot; original R001 memory stays immutable; no replacement mathematical problem','files':copied_memory})

needed={'delivery/REPORT.md','results/RESULT.md','results/CASE_COVERAGE.md','results/DEPENDENCIES.md','results/RESUME.md','results/reviews/ROOT_ADJUDICATION.md','results/TRANSFER_LEDGER.md','results/QUANTIFIER_AND_LITERATURE.md'}
needed.update(p.relative_to(OLD).as_posix() for p in (OLD/'results/math').rglob('*.md') if p.name!='PROMPT.md')
baseline_index=[]
for rel in sorted(needed):
    repository_path='research/CB2D_UNIQUENESS/rounds/R001/'+rel
    b=raw(BASE,repository_path)
    dest=refs/'R001'/rel
    exact(dest,b)
    baseline_index.append({'baseline_commit':BASE,'repository_path':repository_path,'local_reference':dest.relative_to(G).as_posix(),'bytes':len(b),'sha256':sha(b),'status':'ACQUIRED_NOT_READ'})
write(refs/'BASELINE_INDEX.json',{'scope':'Only selected bearing R001 proofs, final scope and dependency records; no bulk old history or raw private logs','files':baseline_index})
for filename in ['SOURCE_CATALOG.json','SOURCE_ADDITIONS.jsonl']:
    exact(refs/filename,(OLD/'runtime/native/generation/data'/f'{PID}.refs'/filename).read_bytes())

goal=json.loads((R/'GOAL_RESUME_OBSERVATION.json').read_text(encoding='utf-8'))['actual_get_goal_response']['goal']
assert goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b' and goal['status']=='active'
t0=goal['updatedAt']
assert t0>1792124141
clock={'round':'CB2D-R002-20261016','T0_source':'actual get_goal after user resume, goal.updatedAt; distinct from R001 createdAt','T0_unix':t0,'T0_utc':datetime.fromtimestamp(t0,timezone.utc).isoformat(),'HARD_END_unix':t0+21600,'HARD_END_utc':datetime.fromtimestamp(t0+21600,timezone.utc).isoformat(),'freeze_priority_unix':t0+16200,'no_new_long_tasks_after_unix':t0+19800,'total_limit_seconds':21600,'reset_forbidden':True}
exact(R/'RUN_CLOCK.json',(json.dumps(clock,ensure_ascii=False,indent=2)+'\n').encode())
exact(refs/'RUN_CLOCK.json',(R/'RUN_CLOCK.json').read_bytes())
exact(refs/'INPUT_VERIFICATION.json',(R/'INPUT_VERIFICATION.json').read_bytes())
native_hashes=[]
for role,dest in [('generation',G),('verification',V)]:
    for p in sorted(dest.rglob('*')):
        rel=p.relative_to(dest)
        if p.is_file() and (rel.parts[0] in ['mcp','api','schemas','scripts','.agents','.codex'] or p.name=='AGENTS.md'):
            native_hashes.append({'role':role,'path':rel.as_posix(),'sha256':sha(p.read_bytes())})
write(R/'NATIVE_SOURCE_HASHES.json',{'current_native_copies':native_hashes,'shared_installations_modified':False})
print(json.dumps({'verified_inputs':len(checks)+1,'source_map_entries':len(source_checks),'R001_snapshot_files':len(oldfiles),'selected_baseline_files':len(baseline_index),'clock':clock,'same_problem_id':PID},ensure_ascii=False))
