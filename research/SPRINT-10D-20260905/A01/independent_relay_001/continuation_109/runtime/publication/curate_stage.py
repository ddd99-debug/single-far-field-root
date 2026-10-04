"""Exact C109-only curation under unchanged private author-branch policy.

Uses the existing publisher's privacy/credential-independent guard. No Git/API
mutation. Corpus metadata are exact UTF-8 text shards; raw native transcripts,
private API snapshots, configurations, caches and duplicate machine inventories
stay LOCAL_ONLY. No absent review/fresh assertion is inherited from an older stage.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json, fnmatch
from c109_contract import privacy_guard

H = Path(__file__).resolve().parent
A = H.parents[1]
R = A.parent
REPO = R.parents[3]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T014'
E = A / 'runtime/native_execution_001'
BASE = 'c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4'
PREFIX = A.relative_to(REPO).as_posix() + '/'
spec = importlib.util.spec_from_file_location('existing_private_guard',
    R / '.runtime/c064_publication_001/publish_c064.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def load(path):
    return json.loads(path.read_bytes())

def save(path, value):
    assert not path.exists(), str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n',
                    encoding='utf-8', newline='\n')

def check(file, raw):
    raw.decode('utf-8')
    assert b'\0' not in raw and len(raw) <= 1000000, str(file)
    privacy_guard(p, file, raw)

def copy(source, destination):
    raw = source.read_bytes()
    check(destination, raw)
    assert not destination.exists(), str(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    assert destination.read_bytes() == raw
    return {'source': str(source), 'archive': destination.relative_to(A).as_posix(),
        'bytes': len(raw), 'sha256': sha(raw),
        'exact_text_alias': source.suffix.lower() != destination.suffix.lower()}

assert not (H / 'ALLOWLIST.json').exists(), 'Preserve exact previous curation'
assert load(E / 'PROCESS_EXIT.json')['exit_code'] == 0
assert load(E / 'OLD_GOAL_FINAL_READBACK.json') == load(E / 'OLD_GOAL_BEFORE.json')
assert load(E / 'TOPOLOGY_GOAL_FINAL_READBACK.json')['goal']['status'] == 'paused'
root = load(A / 'ROOT_ADJUDICATION.json')
assert root['reviewed_by'] == 'root_adjudicator' and root['canonical_write'] is False
assert all(root[key] is True for key in ('source_privacy_reviewed',
    'complete_evidence_and_failure_history_reviewed', 'minimal_historical_dependencies_reviewed',
    'scope_and_prior_contribution_corrections_read'))
inp = load(H / 'FINALIZATION_INPUT.json')
included, local_only, shard_sources = [], [], []

# Only these mathematical adjudication/coverage JSON-lines are exact aliases.
jsonl_aliases = {'PROPOSITION_ADJUDICATIONS.jsonl',
    'TARGETED_PROPOSITION_ADJUDICATIONS_001.jsonl'}
jsonl_shards = {'PROOF_READ_COVERAGE.jsonl', 'TARGETED_PROOF_READ_COVERAGE_001.jsonl'}
extensions = {'.md', '.mmd', '.json', '.py', '.mjs', '.cjs', '.js', '.txt', '.sha256',
              '.diff', '.bib', '.ps1', '.tex', '.csv'}
patterns = inp['native_local_only_patterns']

def shard(source, relative):
    folder = A / 'native_metadata_archive' / (relative.as_posix() + '.parts')
    assert not folder.exists()
    folder.mkdir(parents=True)
    chunks, chunk, offset, start, end = [], bytearray(), 0, 1, 0
    full_sha = hashlib.sha256()
    def finish():
        nonlocal offset, start
        if not chunk:
            return
        raw = bytes(chunk)
        dest = folder / ('part_%04d.jsonl.txt' % len(chunks))
        check(dest, raw)
        dest.write_bytes(raw)
        row = {'archive': dest.relative_to(A).as_posix(), 'bytes': len(raw),
               'sha256': sha(raw), 'byte_offset': offset, 'line_start': start, 'line_end': end}
        chunks.append(row)
        included.append({'source': str(source), **row, 'exact_text_alias': True})
        offset += len(raw)
        start = end + 1
        chunk.clear()
    with source.open('rb') as stream:
        for end, line in enumerate(stream, 1):
            line.decode('utf-8')
            json.loads(line)
            assert len(line) <= 950000
            if len(chunk) + len(line) > 950000:
                finish()
            chunk.extend(line)
            full_sha.update(line)
        finish()
    assert offset == source.stat().st_size
    replay = hashlib.sha256()
    for row in chunks:
        raw = (A / row['archive']).read_bytes()
        assert sha(raw) == row['sha256']
        replay.update(raw)
    assert replay.hexdigest() == full_sha.hexdigest()
    shard_sources.append({'source': str(source), 'native_relative': relative.as_posix(),
        'bytes': offset, 'sha256': full_sha.hexdigest(), 'lines': end,
        'shards': chunks, 'reconstruction': 'Concatenate ordered shard bytes with no separator or newline conversion.'})

for source in sorted(P.rglob('*')):
    if not source.is_file():
        continue
    relative = source.relative_to(P)
    raw = source.read_bytes()
    reason = None
    if any(fnmatch.fnmatchcase(relative.as_posix().lower(), pat.lower()) for pat in patterns):
        reason = 'Explicit current root LOCAL_ONLY boundary; source identities and exact hashes retained'
    elif source.name in jsonl_shards:
        shard(source, relative)
        continue
    elif source.name in jsonl_aliases:
        included.append(copy(source, A / 'topology_T014' / (relative.as_posix() + '.txt')))
        continue
    elif any(part.lower() in {'logs', 'downloads', 'rendered', '__pycache__'} for part in relative.parts):
        reason = 'Raw event, retrieved corpus, render or compiled cache remains local'
    elif source.suffix.lower() not in extensions or b'\0' in raw or len(raw) > 1000000:
        reason = 'Duplicate raw machine inventory, stream, binary/configuration or oversized uncarrying source; no claimed proof is omitted'
    else:
        try:
            check(source, raw)
        except (ValueError, UnicodeDecodeError, AssertionError) as error:
            reason = 'Current UTF-8/private-field guard: ' + str(error)
    if reason:
        local_only.append({'source': str(source), 'native_relative': relative.as_posix(),
            'bytes': len(raw), 'sha256': sha(raw), 'reason': reason})
    else:
        if source.suffix.lower() == '.json':
            try:
                json.loads(raw)
            except (ValueError, UnicodeDecodeError):
                relative = Path(relative.as_posix() + '.txt')
        included.append(copy(source, A / 'topology_T014' / relative))
if shard_sources:
    save(A / 'native_metadata_archive/INDEX_RECONSTRUCTION.json', {
        'schema': 'c109-exact-native-metadata-shards-v1', 'sources': shard_sources,
        'max_shard_bytes': 950000, 'metadata_not_corpus_correctness': True,
        'unchanged_author_policy': True})

receipt_names = ('STARTING.json', 'OLD_GOAL_BEFORE.json', 'TOPOLOGY_GOAL_BEFORE.json',
    'TOPOLOGY_GOAL_STAGE_REGISTRATION.json', 'TOPOLOGY_GOAL_REGISTRATION_READBACK.json',
    'TOPOLOGY_GOAL_ACTIVE.json', 'TOPOLOGY_GOAL_FINAL_READBACK.json', 'OLD_GOAL_FINAL_READBACK.json',
    'FINAL_READY_GOAL_PAUSE.json', 'TOPOLOGY_GOAL_END_PAUSE.json', 'PROCESS_EXIT.json',
    'ACTUAL_NATIVE_INTERFACE_OR_EXECUTION_ERROR.json', 'ERROR_GOAL_PAUSE.json',
    'ERROR_PAUSE_FAILURE.json', 'PROCESS_REMAINS_AFTER_CLIENT_EOF.json')
for name in receipt_names:
    if (E / name).exists():
        included.append(copy(E / name, A / 'execution_evidence/native_execution_001' / name))
for request in sorted(E.glob('REQUEST_*.json')):
    if load(request)['method'] not in {'thread/goal/get', 'thread/goal/set'}:
        continue
    included.append(copy(request, A / 'execution_evidence/native_execution_001' / request.name))
    response = E / request.name.replace('REQUEST_', 'RESPONSE_')
    if response.exists():
        included.append(copy(response, A / 'execution_evidence/native_execution_001' / response.name))
for request in sorted((E / 'control').glob('*.json')):
    if load(request)['method'] == 'thread/read':
        continue
    included.append(copy(request, A / 'execution_evidence/control' / request.name))
    response = E / ('CONTROL_RETURN_' + request.name)
    if response.exists():
        included.append(copy(response, A / 'execution_evidence/control' / response.name))
resumed_raw = (E / 'SAME_NATIVE_RESUME_RETURN.json').read_bytes()
resumed = json.loads(resumed_raw)
completed_raw = (E / 'NATIVE_TURN_COMPLETED.json').read_bytes()
completed = json.loads(completed_raw)
save(A / 'execution_evidence/NATIVE_CONTEXT_IDENTITY.json', {
    'same_native_uuid': resumed['thread']['id'], 'old_native_resumed': False,
    'new_goal_created': False, 'new_lead_created': False,
    'actual_resume_source_sha256': sha(resumed_raw), 'requested_model': 'gpt-6-astra',
    'actual_resume_model': resumed['thread']['model'], 'requested_effort': 'ultra',
    'hidden_backend': 'UNKNOWN', 'actual_completion': {
        'threadId': completed['threadId'], 'turnId': completed['turn']['id'],
        'status': completed['turn']['status'], 'error': completed['turn'].get('error'),
        'source_sha256': sha(completed_raw)}, 'raw_thread_and_event_streams': 'LOCAL_ONLY'})
for name in inp['runtime_receipts']:
    source = A / 'runtime' / name
    assert source.resolve().is_relative_to((A / 'runtime').resolve())
    if source.exists():
        included.append(copy(source, A / 'execution_evidence' / name))
# Necessary old objects are copied under new aliases only. No frozen source,
# C107 corpus/index or source verdict is changed or re-enumerated.
dependency_plan = load(H / 'DEPENDENCY_COPY_PLAN.json')
dependency_rows = []
for row in dependency_plan['files']:
    source = Path(row['source'])
    raw = source.read_bytes()
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256']
    destination = A / row['archive']
    assert destination.resolve().is_relative_to((A / 'dependencies').resolve())
    included.append(copy(source, destination))
    dependency_rows.append({key: value for key, value in row.items() if key != 'source'})
save(A / 'dependencies/DEPENDENCY_ARCHIVE.json', {
    'schema': 'c109-selected-old-dependency-aliases-v1', 'baseline': BASE,
    'files': dependency_rows, 'copies_byte_exact': True, 'old_sources_changed': False,
    'corpus_reenumerated': False, 'old_verdicts_promoted': False,
    'read_scope': 'Per-source bindings and ROOT_READ_SCOPE.md; alias existence is not a full-read assertion.'})
save(A / 'ARCHIVE_CURATION.json', {'schema': 'c109-source-curation-v1', 'baseline': BASE,
    'created_utc': datetime.now(timezone.utc).isoformat(), 'copies_byte_exact': included,
    'native_local_only': local_only, 'metadata_shards_reconstruct_exact_sources': True,
    'private_configuration_raw_API_or_native_transcripts_archived': False,
    'corpus_body_cache': 'LOCAL_ONLY; proof objects remain at bound uploaded commits/OIDs',
    'old_dependencies': 'Exact INPUT_MANIFEST and source bindings; no old verdict promoted'})

root_names = set(inp['root_documents']) | set(inp['documents']) | {
    'ROOT_ADJUDICATION.json', 'FINAL_CONTROL_STATE.json', 'ARCHIVE_CURATION.json'}
roots = {name: sha((A / name).read_bytes()) for name in sorted(root_names)}
save(H / 'FINAL_SCOPE_READY.json', {'schema': 'c109-final-scope-ready-v1', 'baseline': BASE,
    'stage': 'continuation_109', 'root_documents': roots, 'native_exit': 0,
    'old_goal_unchanged_paused': True, 'same_topology_goal_actually_paused': True,
    'root_adjudication_sha256': sha((A / 'ROOT_ADJUDICATION.json').read_bytes()),
    'canonical_write': False, 'formalization': 'NOT_FORMALIZED'})
save(H / 'ROOT_APPROVAL_PIN.json', {'schema': 'c109-root-approval-pin-v1',
    'status': 'APPROVED_FOR_EXACT_ARCHIVE', 'reviewed_by': 'root_adjudicator',
    'baseline': BASE, 'stage': 'continuation_109',
    'final_scope_ready_sha256': sha((H / 'FINAL_SCOPE_READY.json').read_bytes()),
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True, 'canonical_promotion': False})
paths = [A / name for name in root_names]
for folder in ('topology_T014', 'execution_evidence', 'dependencies', 'corpus_archive', 'native_metadata_archive'):
    paths.extend((A / folder).rglob('*'))
paths.extend(H / name for name in ('publish_stage.py', 'c109_contract.py', 'finalize_stage.py',
    'curate_stage.py', 'FINALIZATION_INPUT.json', 'FINAL_SCOPE_READY.json', 'ROOT_APPROVAL_PIN.json',
    'ISSUE_COMMENT_TEMPLATE.md', 'PR_ADDITION_TEMPLATE.md', 'HELPER_ADAPTATION.json',
    'build_finalization_input.py', 'DEPENDENCY_COPY_PLAN.json', 'ASSEMBLY_HELPER_ADAPTATION.json',
    'complete_partial_finalization.py', 'FINALIZATION_COMPLETION_RECEIPT.json',
    'CURATION_PATCH_BINDING.json', 'bind_curation_patch.py'))
rows = []
for file in sorted({path for path in paths if path.is_file()}):
    raw = file.read_bytes()
    check(file, raw)
    rows.append({'path': file.relative_to(REPO).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)})
assert all(row['path'].startswith(PREFIX) for row in rows)
save(H / 'ALLOWLIST.json', {'schema': 'c109-exact-additive-allowlist-v1', 'baseline': BASE,
    'prefix': PREFIX, 'files': rows,
    'final_scope_ready_sha256': sha((H / 'FINAL_SCOPE_READY.json').read_bytes()),
    'root_approval_pin_sha256': sha((H / 'ROOT_APPROVAL_PIN.json').read_bytes())})
print(json.dumps({'archive_files': len(rows), 'native_copies': len(included),
    'native_local_only': len(local_only), 'old_goal': 'paused unchanged',
    'same_topology_goal': 'actually paused', 'native_exit': 0, 'Git_or_remote_mutations': False}))
