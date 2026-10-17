"""Freeze a selected public R005 delivery after all owned research has stopped."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
ROUND = R.parent
REPO = R.parents[4]
G = R/'native/generation'
RESULTS = G/'results/cb2d/CB2D-R001-20261016'
DELIVERY = ROUND/'delivery'
ACTIVE = R/json.loads((R/'CURRENT_EXECUTION_ATTEMPT.json').read_text())['relative_path']
PUBLIC = {}
COPIES = []


def sha(data):
    return hashlib.sha256(data).hexdigest()


def remember(path):
    assert path.resolve().is_relative_to(ROUND.resolve())
    data = path.read_bytes()
    PUBLIC[path.relative_to(REPO).as_posix()] = {'bytes': len(data),
        'sha256': sha(data), 'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def copy(source, dest):
    assert source.resolve().is_relative_to(ROUND.resolve())
    assert dest.resolve().is_relative_to(ROUND.resolve())
    data = source.read_bytes()
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.read_bytes() != data:
        raise RuntimeError('Previously frozen copy differs; version explicitly: '+str(dest))
    if source != dest:
        dest.write_bytes(data)
    remember(dest)
    COPIES.append({'source': source.relative_to(ROUND).as_posix(),
                  'publication_path': dest.relative_to(REPO).as_posix(), 'sha256': sha(data)})


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    remember(path)


assert (ACTIVE/'NATIVE_PROCESS_STOP.json').is_file(), 'Current execution has not stopped.'
assert json.loads((R/'STOP_EVIDENCE.json').read_text())['owned_local_stop_checks_pass']
assert json.loads((R/'FINAL_PACKET_AUDIT.json').read_text())['all_assembly_checks_pass']
assert json.loads((R/'ISOLATION_AUDIT.json').read_text())['old_rounds_all_unchanged']
assert (RESULTS/'RESULT.md').is_file()

# Existing frozen input is verified, not altered or presented as new research.
for name in ['TASK.md','MATHEMATICAL_TARGETS.md','MANIFEST.json','.gitattributes']:
    remember(ROUND/name)
for path in (ROUND/'input').rglob('*'):
    if path.is_file():
        remember(path)
for path in (G/'input').rglob('*'):
    if path.is_file() and 'sources' not in path.relative_to(G/'input').parts:
        copy(path, ROUND/'input/native'/path.relative_to(G/'input'))

allowed = {'.md','.json','.jsonl','.mmd','.sha256','.py','.ps1','.js','.cjs','.mjs','.tex','.txt'}
excluded_dirs = {'raw','logs','downloads','references','search','papers','literature','sources','__pycache__'}


def public_own_file(path, relative):
    if path.suffix.lower() not in allowed or any(x in excluded_dirs for x in relative.parts):
        return False
    name = path.name.lower()
    if 'input' in relative.parts or name.endswith(('_request.json','_receipt.json','_note.md')) or name == 'search_log.md':
        return True
    if name.startswith(('read_','dlmf_','primary_')) and 'ledger' not in name:
        return False
    if any(token in name for token in ('memory_query_', 'memory_search_')) or name.startswith('download_'):
        return False
    if name.startswith(('search_','web_')) or any(x in path.stem.lower() for x in ['_raw','_search_','_web_','_primary_']):
        return False
    return name != 'initial_read_return.json'


for path in sorted(RESULTS.rglob('*')):
    if path.is_file() and public_own_file(path, path.relative_to(RESULTS)):
        copy(path, ROUND/'results'/path.relative_to(RESULTS))

runtime_names = {
    'INPUT_BINDING.json','BOOTSTRAP_VERIFICATION.json','BRANCH_CREATE_REQUEST.json',
    'BRANCH_CREATE_RETURN.json','CHECKOUT_BYTE_RESOLUTION.json','FIXED_FETCH_ACTUAL_RETURN.json',
    'INITIAL_BINDING_AND_OWNED_PROCESS_READ.json','RUNTIME_ADAPTER_PROVENANCE.json',
    'HORIZON_DOCTOR_ADAPTER.json','SOURCE_REQUEST_001_ACQUISITION_REQUEST.json',
    'SOURCE_REQUEST_002_ACQUISITION_REQUEST.json','acquire_source_request_002.py',
    'SUPERVISOR_READING_AND_SCOPE.json','SUPERVISOR_READING_CONTINUED.json',
    'prepare_delivery_tools.py','record_supervisor_reading.py','recover_public_web_receipt.py',
    'record_supervisor_reading_continued.py','record_supervisor_final_reads.py','DELIVERY_TOOL_PREPARATION.json',
    'acquire_source_request_001.py','remote_readback.py',
    'preflight.py','finish_preflight.py',
    'INITIAL_GOAL_OBSERVATION.json','GOAL_RESUME_OBSERVATION.json','RUN_CLOCK.json',
    'PRELAUNCH_PROCESS_CHECK.json','OLD_ROUNDS_IMMUTABILITY_BASELINE.json',
    'PREFLIGHT_PUBLICATION.json','PREFLIGHT_PUBLICATION_REQUEST.json','PREFLIGHT_PATHS.txt',
    'PREFLIGHT_STAGE_RETURN.json','PREFLIGHT_COMMIT_RETURN.json','PREFLIGHT_PUSH_REQUEST.json',
    'PREFLIGHT_PUSH_RESPONSE.json','PREFLIGHT_REMOTE_READBACK.json','GOAL_PENDING_AFTER_PREFLIGHT.json',
    'MEMORY_CONTINUITY.json','NATIVE_SOURCE_HASHES.json','ACTIVATION_BINDING.json',
    'DISPATCH_LEDGER.jsonl','SUPERVISOR_DISPATCH_LEDGER.jsonl','NATIVE_MAIN_DISPATCH.json',
    'NATIVE_MAIN_PROCESS.json','NATIVE_MAIN_FINAL.md','NATIVE_MODEL_RECEIPTS.json',
    'CHILD_MODEL_RECEIPTS.json','ROLE_LIFECYCLE_OBSERVED.json','NATIVE_PROCESS_STOP.json',
    'NATIVE_RUNNER_WAIT_RETURN.json','PRE_RESUME_PROCESS_CHECK.json','VERIFIER_PROCESS.json',
    'VERIFIER_HEALTH.json','DISPATCH_AUDIT.json','ISOLATION_AUDIT.json','STOP_EVIDENCE.json',
    'FINAL_PACKET_AUDIT.json','DISPATCH_AUDIT_FIRST_FINAL_ATTEMPT.json','AUDIT_SCHEMA_CORRECTION.json',
    'CURRENT_EXECUTION_ATTEMPT.json','SUPERVISOR_ACTIVE_READING.json',
    'HORIZON_DOCTOR_REQUEST.json','HORIZON_DOCTOR_RECEIPT.json','HORIZON_DOCTOR.txt',
    'HORIZON_DIRECT_PERMISSIONS_RECEIPT.json',
    'bootstrap.py','prepare_runtime.py','run_native_resume.py','notice_to_main.py',
    'prepare_continuation_002.py','prepare_continuation_003.py',
    'probe_supported_sandbox.py','probe_supported_sandbox_v2.py',
    'observe_native.py','brief_status.py','audit_dispatches.py','audit_isolation.py',
    'prepare_publication.py','prepare_closure_tools.py','inspect_stop_state.py',
    'publish_research.py','verify_final_packet.py','remote_delivery.py','write_delivery_report.py','scoped_horizon_doctor.ps1'
}
for path in sorted(R.iterdir()):
    if path.is_file() and (path.name in runtime_names or path.name.endswith('_ACTUAL_RETURN.json')
        or path.name.startswith('GOAL_MIDROUND_OBSERVATION_') or path.name.startswith('SUPERVISOR_READING_')):
        remember(path)

attempt_allowed = {'run.py','NATIVE_MAIN_DISPATCH.json','NATIVE_MAIN_PROCESS.json',
    'NATIVE_MAIN_FINAL.md','ACTIVATION_BINDING.json','PRE_RESUME_PROCESS_CHECK.json',
    'NATIVE_PROCESS_STOP.json','VERIFIER_PROCESS.json','VERIFIER_HEALTH.json',
    'NATIVE_MODEL_RECEIPTS.json','DISPATCH_LEDGER.jsonl','RESUME_CONTINUATION.json'}
for path in sorted((R/'attempts').rglob('*')):
    if path.is_file() and path.name in attempt_allowed:
        remember(path)

for path in sorted((G/'runtime').rglob('*')):
    if path.is_file() and public_own_file(path, path.relative_to(G/'runtime')):
        copy(path, R/'evidence/native_runtime'/path.relative_to(G/'runtime'))
for path in sorted((G/'tools').glob('*')):
    if path.is_file() and path.suffix in {'.py','.ps1','.js','.cjs','.mjs'}:
        copy(path, R/'evidence/native_tools'/path.name)

# Publish only R005 native-memory deltas; older rounds retain their own archive.
continuity = json.loads((R/'MEMORY_CONTINUITY.json').read_text(encoding='utf-8-sig'))
deltas = []
for item in continuity['files']:
    source = G/'memory/cb2d/CB2D-R001-20261016'/item['file']
    data = source.read_bytes()
    dest = R/'evidence/native_memory_delta'/source.name
    if source.suffix == '.jsonl':
        assert sha(data[:item['bytes']]) == item['sha256'], item['file']
        tail = data[item['bytes']:]
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            assert dest.read_bytes() == tail, 'Memory delta already frozen differently.'
        dest.write_bytes(tail)
        remember(dest)
        deltas.append({'file': source.name, 'baseline_bytes': item['bytes'],
            'baseline_sha256': item['sha256'], 'appended_bytes': len(tail), 'appended_sha256': sha(tail)})
    else:
        copy(source, dest)
write(R/'evidence/native_memory_delta/INDEX.json', {'same_problem_id': continuity['same_native_problem_id'],
    'source_baseline': 'Exact R004 local native memory continuation snapshot, unchanged', 'channels': deltas})

for role in ['generation','verification']:
    copy(R/'native'/role/'AGENTS.md', R/'evidence/contracts'/(role+'_AGENTS.md'))
refs = G/'data/cb2d/CB2D-R001-20261016.refs'
for name in ['BASELINE_INDEX.json','BASELINE_PATH_INDEX.txt','SOURCE_ADDITIONS.jsonl','ADDITIONAL_SOURCE_INDEX_001.json','ADDITIONAL_SOURCE_INDEX_002.json']:
    if (refs/name).is_file():
        copy(refs/name, R/'evidence/source_indexes'/name)
for path in [G/'SOURCE_REQUESTS.md',G/'runtime/SOURCE_REQUESTS.md']:
    if path.is_file():
        copy(path, R/'evidence/source_indexes'/path.name)

index = R/'local_proof_versions/INDEX.jsonl'
if index.is_file():
    versions = [json.loads(x) for x in index.read_text(encoding='utf-8').splitlines() if x.strip()]
    groups = {}
    for row in versions:
        groups.setdefault(row['source'], set()).add(row['sha256'])
    for row in versions:
        if len(groups[row['source']]) > 1:
            copy(index.parent/row['snapshot'], R/'evidence/observed_proof_versions'/row['snapshot'])
    write(R/'evidence/observed_proof_versions/INDEX.json', {
        'meaning': 'Exact observed public versions; not independent reviews. Unobserved text is not reconstructed.',
        'versions': versions})

raw = []
for path in sorted(R.rglob('*')):
    if not path.is_file() or any(x in {'.git','.lake','__pycache__','evidence'} for x in path.relative_to(R).parts):
        continue
    data = path.read_bytes()
    raw.append({'local_path': path.relative_to(ROUND).as_posix(), 'bytes': len(data), 'sha256': sha(data)})
write(DELIVERY/'LOCAL_EVIDENCE_INDEX.json', {'status': 'PRESERVED_LOCALLY', 'files': raw,
    'scope': 'File identities and hashes only. Protected payloads and external full-text retrieval bodies are not published.'})
write(DELIVERY/'ARTIFACT_MAP.json', {'copies': COPIES})
write(DELIVERY/'MANIFEST.json', {'round': 'CB2D-R005',
    'prepared_at_utc': datetime.now(timezone.utc).isoformat(),
    'mathematical_baseline': 'c66cf34a1c866971627fbbf57b34439e2fb70628',
    'task_commit': '3211eaaa6a287d20c820cb15e80181d4aa9da02c',
    'preflight_commit': None,
    'preflight_note': 'R005 fixed inputs were already in the task commit; execution is published only after the research checkpoint.',
    'files': PUBLIC.copy(),
    'exclusions': 'No whole-workspace mirror: protected payloads, credentials, external full text, bulk old memory, full stderr and unrelated installed-workspace metadata remain outside this public snapshot. Fixed prior sources retain their original commits and scopes.'})
(R/'PUBLICATION_PATHS.txt').write_text('\n'.join(sorted(PUBLIC))+'\n', encoding='utf-8')
print(json.dumps({'files': len(PUBLIC), 'bytes': sum(x['bytes'] for x in PUBLIC.values()),
                  'pathspec': str(R/'PUBLICATION_PATHS.txt')}))
