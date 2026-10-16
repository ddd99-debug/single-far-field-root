"""Freeze an explicit public R003 snapshot after native research stops."""
import hashlib,json
from datetime import datetime,timezone
from pathlib import Path
R=Path(__file__).resolve().parent;ROUND=R.parent;REPO=R.parents[4]
G=R/'native/generation';RESULTS=G/'results/cb2d/CB2D-R001-20261016';DELIVERY=ROUND/'delivery'
PUBLIC={};COPIES=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def remember(p):
    b=p.read_bytes();PUBLIC[p.relative_to(REPO).as_posix()]={'bytes':len(b),'sha256':sha(b),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def copy(p,d):
    b=p.read_bytes();d.parent.mkdir(parents=True,exist_ok=True)
    if d.exists() and d.read_bytes()!=b:raise RuntimeError('Existing frozen copy differs; version explicitly: '+str(d))
    if p!=d:d.write_bytes(b)
    remember(d);COPIES.append({'source':p.relative_to(ROUND).as_posix(),'publication_path':d.relative_to(REPO).as_posix(),'sha256':sha(b)})
def write(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');remember(p)
assert (R/'NATIVE_PROCESS_STOP.json').is_file(),'Do not race ongoing research.'
assert (RESULTS/'RESULT.md').is_file(),'No completed native delivery.'
assert json.loads((R/'ISOLATION_AUDIT.json').read_text(encoding='utf-8'))['old_rounds_all_unchanged']
remember(ROUND/'.gitattributes')
for p in (ROUND/'input').rglob('*'):
    if p.is_file():remember(p)
for p in (G/'input').rglob('*'):
    if p.is_file():copy(p,ROUND/'input/native'/p.relative_to(G/'input'))
allowed={'.md','.json','.jsonl','.mmd','.sha256','.py','.ps1','.js','.cjs','.mjs','.tex','.txt'}
excluded_dirs={'raw','logs','downloads','references','search','papers','literature','__pycache__'}
# Add only observed own computational outputs here after inspecting them;
# never include a full external paper or raw retrieval page body by pattern.
approved_own_raw=set()
for p in sorted(RESULTS.rglob('*')):
    if not p.is_file():continue
    rel=p.relative_to(RESULTS)
    own_dispatch_return='logs' in rel.parts and p.name.startswith('dispatch_') and p.suffix=='.json'
    if any(part in excluded_dirs for part in rel.parts) and rel.as_posix() not in approved_own_raw and not own_dispatch_return:continue
    if (p.name.startswith(('READ_','DLMF_')) and not p.name.startswith('READ_LEDGER')) or p.name=='INITIAL_READ_RETURN.json':continue
    if 'input' not in rel.parts and (p.name.lower().startswith(('search_','web_')) or any(x in p.stem.lower() for x in ['_raw','_search_','_web_'])):continue
    if p.suffix.lower() in allowed:copy(p,ROUND/'results'/rel)
runtime_names={
 'INITIAL_GOAL_OBSERVATION.json','GOAL_RESUME_OBSERVATION.json','RUN_CLOCK.json','PRELAUNCH_PROCESS_CHECK.json',
 'OLD_ROUNDS_IMMUTABILITY_BASELINE.json','INPUT_PUBLICATION.json','INPUT_PUBLICATION_REQUEST.json','INPUT_GIT_RETURNS.json',
 'INPUT_PUSH_RECEIPT.json','INPUT_REMOTE_READBACK.json','INPUT_PUBLICATION_PATHS.txt','INPUT_VERIFICATION.json',
 'MEMORY_CONTINUITY.json','NATIVE_SOURCE_HASHES.json','ACTIVATION_BINDING.json','ACTIVATION_BINDING_INITIAL_LABEL_ERROR.json','ACTIVATION_BRANCH_LABEL_CORRECTION.json',
 'DISPATCH_LEDGER.jsonl','SUPERVISOR_DISPATCH_LEDGER.jsonl','NATIVE_MAIN_DISPATCH.json','NATIVE_MAIN_PROCESS.json','NATIVE_MAIN_FINAL.md',
 'DISPATCH_AUDIT_BEFORE_CHANNEL_CLASSIFICATION.json','DISPATCH_CHANNEL_CLASSIFICATION_NOTE.json',
 'NATIVE_MODEL_RECEIPTS.json','CHILD_MODEL_RECEIPTS.json','ROLE_LIFECYCLE_OBSERVED.json','NATIVE_PROCESS_STOP.json','NATIVE_RUNNER_WAIT_RETURN.json',
 'PRE_RESUME_PROCESS_CHECK.json','VERIFIER_PROCESS.json','VERIFIER_HEALTH.json','DISPATCH_AUDIT.json','DISPATCH_AUDIT_SCHEMA_NOTE.json','VISIBLE_TEXT_DIFFERENCE_CHECK.json','ISOLATION_AUDIT.json',
 'STOP_EVIDENCE.json','FINAL_PACKET_AUDIT.json','SUPERVISOR_READING_LEDGER.json','SUPERVISOR_FOLLOWUP_READING_LEDGER.jsonl','MATHLIB_REVISION_OBSERVATION.json','CONFLUENCE_80MIN_OBSERVATION.md',
 'HORIZON_DOCTOR_REQUEST.json','HORIZON_DOCTOR_RECEIPT.json','HORIZON_DOCTOR_ADAPTER.json','HORIZON_DOCTOR.txt',
 'HORIZON_EXPLICIT_CHECK_REQUEST.json','HORIZON_EXPLICIT_CHECK_FAILURE.json','HORIZON_EXPLICIT_CHECK_RECEIPTS.json','HORIZON_TOOLCHAIN_OBSERVATION.json',
 'freeze_input.py','bootstrap.py','run_native_resume.py','prepare_dispatch.py','notice_to_main.py','correct_branch_label.py',
 'observe_native.py','brief_status.py','audit_dispatches.py','audit_isolation.py','prepare_publication.py','remote_readback.py',
 'complete_horizon_health_observation.py','scoped_horizon_doctor.ps1','verify_final_packet.py','inspect_stop_state.py','publish_research.py','prepare_stop_publish_tools.py'
}
for p in sorted(R.iterdir()):
    if p.is_file() and (p.name in runtime_names or p.name.endswith('_ACTUAL_RETURN.json') or p.name.startswith(('GOAL_OBSERVATION_','SOURCE_REQUEST_BATCH_')) and p.suffix=='.json'):remember(p)
for p in sorted((G/'runtime').rglob('*')):
    if not p.is_file() or p.suffix not in {'.md','.json','.jsonl','.txt','.ps1','.py','.js','.cjs','.mjs'}:continue
    rel=p.relative_to(G/'runtime')
    if any(part in excluded_dirs for part in rel.parts):continue
    retrieval_name=p.name.lower().startswith(('search_','web_')) or any(x in p.stem.lower() for x in ['_search_','_web_','_primary_','_raw'])
    if retrieval_name and not p.name.lower().endswith(('_request.json','_receipt.json')):continue
    if p.name.startswith(('READ_','DLMF_')) and not p.name.startswith('READ_LEDGER'):continue
    copy(p,R/'evidence/native_runtime'/rel)
for p in sorted((G/'tools').glob('*')):
    if p.is_file() and p.suffix in {'.py','.ps1','.js','.cjs','.mjs'}:copy(p,R/'evidence/native_tools'/p.name)
continuity=json.loads((R/'MEMORY_CONTINUITY.json').read_text(encoding='utf-8'))
delta=[]
for item in continuity['files']:
    source=G/'memory/cb2d/CB2D-R001-20261016'/item['file'];b=source.read_bytes()
    if source.suffix=='.jsonl':
        assert sha(b[:item['bytes']])==item['sha256'],item['file']
        tail=b[item['bytes']:];dest=R/'evidence/native_memory_delta'/source.name
        dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(tail);remember(dest)
        delta.append({'file':source.name,'baseline_bytes':item['bytes'],'baseline_sha256':item['sha256'],'appended_bytes':len(tail),'appended_sha256':sha(tail)})
    else:copy(source,R/'evidence/native_memory_delta'/source.name)
write(R/'evidence/native_memory_delta/INDEX.json',{'same_problem_id':continuity['same_native_problem_id'],'source_baseline':'R002 local native memory snapshot, unchanged; same project identity','channels':delta})
for role in ['generation','verification']:copy(R/'native'/role/'AGENTS.md',R/'evidence/contracts'/(role+'_AGENTS.md'))
refs=G/'data/cb2d/CB2D-R001-20261016.refs'
for name in ['BASELINE_INDEX.json','SOURCE_CATALOG.json','SOURCE_ADDITIONS.jsonl','R002_SOURCE_ADDITIONS.jsonl','R003_SOURCE_ADDITIONS.jsonl']:
    p=refs/name
    if p.is_file():copy(p,R/'evidence/source_indexes'/name)
if (G/'SOURCE_REQUESTS.md').is_file():copy(G/'SOURCE_REQUESTS.md',R/'evidence/source_indexes/SOURCE_REQUESTS.md')
environment_bytes=(R/'ENVIRONMENT_RECEIPTS.json').read_bytes();environment=json.loads(environment_bytes)
for component in environment['components'].values():
    s=component.get('status',{})
    if isinstance(s,dict) and 'stdout' in s:component['status']={'returncode':s.get('returncode'),'dirty':bool(s['stdout'].strip()),'entry_count':len(s['stdout'].splitlines()),'omission':'Unrelated installed-workspace filenames remain in the local raw receipt.'}
environment['original_receipt_sha256']=sha(environment_bytes);write(R/'evidence/ENVIRONMENT_PUBLIC.json',environment)
idx=R/'local_proof_versions/INDEX.jsonl'
if idx.is_file():
    versions=[json.loads(x) for x in idx.read_text(encoding='utf-8').splitlines() if x.strip()];groups={}
    for x in versions:groups.setdefault(x['source'],set()).add(x['sha256'])
    for x in versions:
        if len(groups[x['source']])>1:copy(idx.parent/x['snapshot'],R/'evidence/observed_proof_versions'/x['snapshot'])
    write(R/'evidence/observed_proof_versions/INDEX.json',{'meaning':'Exact observed public proof versions, not independent reviews. Unobserved versions are not reconstructed.','versions':versions})
raw=[]
for p in sorted(R.rglob('*')):
    if not p.is_file() or any(x in {'.git','.lake','__pycache__','evidence'} for x in p.relative_to(R).parts):continue
    b=p.read_bytes();raw.append({'local_path':p.relative_to(ROUND).as_posix(),'bytes':len(b),'sha256':sha(b)})
write(DELIVERY/'LOCAL_EVIDENCE_INDEX.json',{'status':'PRESERVED_LOCALLY','files':raw})
write(DELIVERY/'ARTIFACT_MAP.json',{'copies':COPIES})
for p in DELIVERY.glob('*.md'):remember(p)
write(DELIVERY/'MANIFEST.json',{'round':'CB2D-R003-20261016','prepared_at_utc':datetime.now(timezone.utc).isoformat(),'mathematical_baseline':'8f32bc33759f9a789e597ddb8c09102970ae1e89','input_commit':'a418c46e7c75d61aa1e85224d27e6dea8e570128','files':PUBLIC.copy(),'exclusions':'Protected payloads, full papers and raw retrieval text, bulk historical proof bodies, full stderr and unrelated installation metadata stay local; hashes/locations are indexed. Old round files are referenced, never reclassified as new R003 research.'})
(R/'PUBLICATION_PATHS.txt').write_text('\n'.join(sorted(PUBLIC))+'\n',encoding='utf-8')
print(json.dumps({'files':len(PUBLIC),'bytes':sum(x['bytes'] for x in PUBLIC.values()),'pathspec':str(R/'PUBLICATION_PATHS.txt')}))
