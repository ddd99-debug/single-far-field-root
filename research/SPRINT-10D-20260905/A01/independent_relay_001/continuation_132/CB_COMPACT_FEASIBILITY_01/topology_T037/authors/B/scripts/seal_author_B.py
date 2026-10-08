"""Administrative author-only scope/hash seal. No mathematical computation."""
from pathlib import Path
import hashlib, json
from datetime import datetime, timezone

base=Path(__file__).resolve().parents[1]
workspace=base.parents[4]
assert (workspace/'data/c018_topology/T037.md').is_file()
assert base.relative_to(workspace).as_posix()=='results/c018_topology/T037/authors/B'
now=datetime.now(timezone.utc).isoformat()
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,obj):
    path=base/name
    if path.exists(): raise RuntimeError('append-only collision: '+name)
    path.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
binding=json.loads((workspace/'data/c018_topology/T037.refs/INPUT_BINDING.json').read_text(encoding='utf-8-sig'))
reads=[]
for f in ['data/c018_topology/T037.md','data/c018_topology/T037.refs/INPUT_BINDING.json']:
    p=workspace/f
    reads.append(dict(path=f,scope='FULL',sha256=digest(p),bytes=p.stat().st_size))
for ref in binding['refs']:
    f='data/c018_topology/T037.refs/'+ref['reference_path'];p=workspace/f
    actual=digest(p)
    assert actual==ref['sha256']
    reads.append(dict(path=f,scope='FULL',sha256=actual,bytes=p.stat().st_size,binding_match=True))
more=[
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 '.agents/skills/construct-counterexamples/SKILL.md',
 '.agents/skills/search-math-results/SKILL.md',
 'results/c018_topology/T035/lead/M002_RADIAL_SERIES_PROOF.md',
 'results/c018_topology/T035/review_packet002/PROOF.md',
 'results/c018_topology/T035/review_packet002/DEPENDENCIES.md',
 'results/c018_topology/T037/calculations/LOW_JACOBIAN_001.json',
 'results/c018_topology/T037/scripts/low_jacobian001.py',
 'results/c018_topology/T037/calculations/ACTUAL_NEWTON_002.json',
 'results/c018_topology/T037/lead/M001_ACTUAL_NEWTON_COST.md',
 'results/c018_topology/T037/lead/M002_ANTIPODAL_ENVELOPE_TEST.md',
 'results/c018_topology/T037/authors/A/A003_FIXED_BAND_AND_GROWING_BAND.md',
 'results/c018_topology/T037/lead/M003_WEIGHTED_SOURCE_TAYLOR_GAIN.md',
 'results/c018_topology/T037/lead/M004_COMPLETE_COMPARISON_REMAINDER.md']
for f in more:
    p=workspace/f
    reads.append(dict(path=f,scope='FULL',sha256=digest(p),bytes=p.stat().st_size))
for label,f in [('A003_READ_SNAPSHOT.md',more[-3]),('M003_READ_SNAPSHOT.md',more[-2]),('M004_READ_SNAPSHOT.md',more[-1])]:
    dest=base/'sources'/label
    if dest.exists(): raise RuntimeError('snapshot exists')
    dest.write_bytes((workspace/f).read_bytes())
requests=[]
for p in sorted((base/'raw_requests').glob('B_*_ARGS.json')):
    requests.append(dict(path=p.relative_to(base).as_posix(),sha256=digest(p),scope='FULL_VISIBLE_REQUEST',direction='received',return_path=p.name.replace('_ARGS','_RETURN')))
write('READ_SCOPE.json',dict(at=now,problem_id='c018_topology/T037',role='B',read_scope=reads,public_sources=[dict(path='sources/WEB_SEARCH_001.json',scope='PARTIAL_PUBLIC_SEARCH_EXTRACT',used_as_theorem=False),dict(path='sources/WEB_PDF_RETURN_002.json',scope='UNREAD_PAPER_FETCH_FAILED',used_as_theorem=False)],not_read=[dict(item='C033 full original',scope='UNREAD_NOT_USED'),dict(item='Lead actual_newton002.py',scope='UNREAD_NOT_RERUN'),dict(item='T035 underlying spheroidal calculation corpus',scope='UNREAD_NOT_IMPORTED'),dict(item='A003 complete high-band inverse proof beyond displayed source',scope='NOT_INDEPENDENTLY_COMPLETED')],outside_workspace_files_inspected=False,old_verdict_used_as_premise=False))
write('REQUEST_AND_RUNTIME_STATUS.json',dict(at=now,role='AUTHOR_B',agent_id='01a11bc8-3564-7e52-a869-bba92d86e0cf',nickname='Herschel',requested_model='gpt-6-astra',requested_reasoning_effort='ultra',fork_context=False,backend='UNKNOWN',RH_MODE='RETHLAS_ONLY',history_visibility='HISTORY_AWARE_TARGETED_FULL_INPUTS',same_parent_goal='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',received_requests=requests,owned_descendants=[],owned_pending_requests=[],status='SAVED_READY_TO_RETURN_NORMALLY',self_close_attempted=False,goal_actions=False,global_legacy_pending='UNKNOWN_UNTOUCHED',memory='NOT_INITIALIZED_NO_RETRY',verifier='NOT_SUBMITTED',lean='NOT_FORMALIZED'))
write('STATE_DELTA.json',dict(at=now,terminal_verdict='CHECKPOINT',role='AUTHOR_B',primary_result='B007_HIGH_BAND_COMPLETE_NONLINEAR_BUDGET.md',primary_sha256=digest(base/'B007_HIGH_BAND_COMPLETE_NONLINEAR_BUDGET.md'),reconstruction='B008_M004_AUTHOR_RECONSTRUCTION_AND_CURRENT_SCOPE.md',reconstruction_sha256=digest(base/'B008_M004_AUTHOR_RECONSTRUCTION_AND_CURRENT_SCOPE.md'),contribution='Explicit source-aligned Hessian and complete fourth-order comparison/fifth-order whole-wall outgoing remainder for the fixed high-band four-real-control family.',whole_wall_bound='3 a C_* Z^5 in actual surface H1',full_FF4_error_bound='600 pi a^2 C_* Z^5 dimensionless',scaled_low_error_bound='1000 C_* a^3 Z^5',first_open_arrow='Bind the actual high-band real inverse and sufficient a threshold to the nonlinear constants, then freeze the whole finite degree0/1 Brouwer proof.',CB='UNRESOLVED',SC='UNRESOLVED',full_farfield_root=False,increasing_N_protected_feasibility=False,non_author_review=False,verifier='NOT_SUBMITTED',formalization='NOT_FORMALIZED',canonical_changes=False,goal_changes=False))
events=[dict(at=now,event='primary_module_saved',file='B007_HIGH_BAND_COMPLETE_NONLINEAR_BUDGET.md',status='AUTHOR_RESEARCH'),dict(at=now,event='M004_module_reconstructed',file='B008_M004_AUTHOR_RECONSTRUCTION_AND_CURRENT_SCOPE.md',first_unsupported_line_in_module='NONE_FOUND_BY_AUTHOR',not_final_audit=True),dict(at=now,event='resource_boundary',action='NORMAL_RETURN_AFTER_SCOPE_AND_HASH_SAVE',owned_pending=[])]
path=base/'LOCAL_EVENTS.jsonl'
if path.exists(): raise RuntimeError('events exists')
path.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in events),encoding='utf-8')
write('FINAL_STATUS.json',dict(at=now,verdict='CHECKPOINT',primary='B007_HIGH_BAND_COMPLETE_NONLINEAR_BUDGET.md',sha256=digest(base/'B007_HIGH_BAND_COMPLETE_NONLINEAR_BUDGET.md'),author_status='COMPLETE_BOUNDED_MODULE_READY_NORMAL_RETURN',independent_nonauthor_status='NOT_PERFORMED_BY_B',pending_owned_requests=[],unfinished_author_assembly='High-band inverse/threshold and whole finite existence proof not independently completed by B; passed to lead/A.',automatic_continuation=False))
excluded={'CHECKSUMS.sha256','CHECKSUMS.json','SEAL.stdout.txt','SEAL.stderr.txt'}
files=[]
for p in sorted(base.rglob('*')):
    if p.is_file() and p.name not in excluded:
        files.append(dict(path=p.relative_to(base).as_posix(),sha256=digest(p),bytes=p.stat().st_size))
write('CHECKSUMS.json',dict(at=now,files=files,excluded=sorted(excluded),note='Checksums bind bytes; they are not mathematical acceptance. Seal stdout/stderr are administrative and excluded to avoid a running-output hash.'))
(base/'CHECKSUMS.sha256').write_text(''.join(x['sha256']+'  '+x['path']+'\n' for x in files),encoding='utf-8')
print(json.dumps(dict(at=now,primary_sha256=digest(base/'B007_HIGH_BAND_COMPLETE_NONLINEAR_BUDGET.md'),files_bound=len(files),read_entries=len(reads),request_count=len(requests),pending_owned_requests=[],status='SAVED_READY_NORMAL_RETURN'),indent=2))
