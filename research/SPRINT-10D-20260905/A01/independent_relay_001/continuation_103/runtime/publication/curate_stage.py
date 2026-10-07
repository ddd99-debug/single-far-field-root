"""Curate this stage after actual closeout and explicit root adjudication.

Existing additive private publication flow; no Git/API mutation. Mathematical
logs use exact text aliases. Native transcripts/configurations remain local.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json, fnmatch
from c103_contract import privacy_guard

H = Path(__file__).resolve().parent
A = H.parents[1]
R = A.parent
REPO = R.parents[3]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T008'
E = A / 'runtime/native_execution_001'
BASE = 'b599fe11b39db1be34a4dedc92e6807c8d256107'
PREFIX = A.relative_to(REPO).as_posix() + '/'
spec = importlib.util.spec_from_file_location('existing_private_guard',
    R / '.runtime/c064_publication_001/publish_c064.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def load(file):
    return json.loads(file.read_bytes())

def save(file, value):
    assert not file.exists(), file
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n',
                    encoding='utf-8', newline='\n')

def copy(source, destination):
    raw = source.read_bytes()
    raw.decode('utf-8')
    assert b'\0' not in raw and len(raw) <= 1000000, source
    privacy_guard(p, source, raw)
    assert not destination.exists(), destination
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    assert destination.read_bytes() == raw
    return {'source': str(source), 'archive': destination.relative_to(A).as_posix(),
            'bytes': len(raw), 'sha256': sha(raw)}

assert not (H / 'ALLOWLIST.json').exists(), 'Already curated; preserve exact archive.'
assert load(E / 'PROCESS_EXIT.json')['exit_code'] == 0
old = load(E / 'OLD_GOAL_FINAL_READBACK.json')
new = load(E / 'TOPOLOGY_GOAL_FINAL_READBACK.json')
before = load(E / 'TOPOLOGY_GOAL_BEFORE.json')
assert old == load(E / 'OLD_GOAL_BEFORE.json') and old['goal']['status'] == 'paused'
assert new['goal']['threadId'] == '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
assert new['goal']['status'] == 'paused'
assert new['goal']['createdAt'] == before['goal']['createdAt']
assert new['goal']['objective'] == before['goal']['objective']
assert new['goal']['tokensUsed'] >= before['goal']['tokensUsed']
root = load(A / 'ROOT_ADJUDICATION.json')
assert root['reviewed_by'] == 'root_adjudicator'
assert root['original_targets'] == {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'}
assert all(root[key] is True for key in ('source_privacy_reviewed',
    'complete_evidence_and_failure_history_reviewed',
    'minimal_historical_dependencies_reviewed', 'fresh_actual_returns_reviewed',
    'independent_reports_reviewed'))
assert 1 <= root['actual_service_calls'] <= 2
assert len(root['reviewed_reports']) >= 2
assert root['canonical_write'] is False

included, local_only = [], []
native_local_only_patterns = load(A / 'NATIVE_ARCHIVE_BOUNDARY.json')['local_only_patterns']
extensions = {'.md', '.mmd', '.json', '.py', '.mjs', '.cjs', '.js', '.txt', '.sha256',
              '.diff', '.bib', '.ps1', '.tex', '.csv'}
for source in sorted(P.rglob('*')):
    if not source.is_file():
        continue
    relative = source.relative_to(P)
    raw = source.read_bytes()
    reason = None
    if any(fnmatch.fnmatchcase(relative.as_posix().lower(), pattern.lower())
           for pattern in native_local_only_patterns):
        reason = 'current final native LOCAL_ONLY_ARTIFACTS inventory; exact identifiers/hashes retained'
    elif source.name.lower().startswith('local_only_') or '_local_only' in source.stem.lower():
        reason = 'explicit LOCAL_ONLY tool responses/transcript remain on this device; scoped metadata retained'
    elif source.name.lower() in {'read_transcript.txt'} or source.name.lower().startswith('read_af_'):
        reason = 'raw source-read corpus remains LOCAL_ONLY; proof dependency identifiers/hashes retained'
    elif source.name.lower() == 'read_paper_001.json':
        reason = 'raw public paper extraction remains LOCAL_ONLY; no theorem imported'
    elif any(part.lower() in {'downloads', 'logs', 'rendered', 'renders',
                            'source_pages', '__pycache__'} for part in relative.parts):
        reason = 'local public corpus/rendering or event logs; source identifiers/hashes retained'
    elif source.suffix.lower() not in extensions or b'\0' in raw or len(raw) > 1000000:
        reason = 'raw stream, binary/configuration or oversized original; exact mathematical aliases retained where carrying'
    elif source.name.lower().startswith(('search_', 'web_')) and source.suffix == '.json':
        reason = 'raw public retrieval response, not a mathematical carrying artifact'
    else:
        try:
            raw.decode('utf-8')
            privacy_guard(p, source, raw)
        except (UnicodeDecodeError, ValueError) as error:
            reason = 'privacy or UTF-8 guard: ' + str(error)
    if reason:
        local_only.append({'source': str(source), 'native_relative': relative.as_posix(),
            'bytes': len(raw), 'sha256': sha(raw), 'reason': reason})
    else:
        if source.suffix.lower() == '.json':
            try:
                json.loads(raw)
            except (ValueError, UnicodeDecodeError):
                # Preserve mathematical JSON-lines/invalid-JSON bytes under an exact text alias.
                relative = Path(str(relative) + '.txt')
        included.append(copy(source, A / 'topology_T008' / relative))

receipt_names = (
    'STARTING.json', 'OLD_GOAL_BEFORE.json', 'TOPOLOGY_GOAL_BEFORE.json',
    'TOPOLOGY_GOAL_STAGE_REGISTRATION.json', 'TOPOLOGY_GOAL_REGISTRATION_READBACK.json',
    'TOPOLOGY_GOAL_ACTIVE.json', 'TOPOLOGY_GOAL_FINAL_READBACK.json',
    'OLD_GOAL_FINAL_READBACK.json', 'FINAL_READY_GOAL_PAUSE.json',
    'TOPOLOGY_GOAL_END_PAUSE.json', 'PROCESS_EXIT.json',
    'ACTUAL_NATIVE_INTERFACE_OR_EXECUTION_ERROR.json', 'ERROR_GOAL_PAUSE.json',
    'ERROR_PAUSE_FAILURE.json', 'PROCESS_REMAINS_AFTER_CLIENT_EOF.json')
for execution in (E,):
    target = A / 'execution_evidence' / execution.name
    for name in receipt_names:
        source = execution / name
        if source.exists():
            included.append(copy(source, target / name))
    for request in sorted(execution.glob('REQUEST_*.json')):
        if load(request)['method'] not in {'thread/goal/get', 'thread/goal/set'}:
            continue
        included.append(copy(request, target / request.name))
        response = execution / request.name.replace('REQUEST_', 'RESPONSE_')
        if response.exists():
            included.append(copy(response, target / response.name))
for request in sorted((E / 'control').glob('*.json')):
    method = load(request)['method']
    if method == 'thread/read':
        continue  # A raw thread response could contain a private transcript.
    included.append(copy(request, A / 'execution_evidence/control' / request.name))
    response = E / ('CONTROL_RETURN_' + request.name)
    if response.exists():
        included.append(copy(response, A / 'execution_evidence/control' / response.name))

resume_raw = (E / 'SAME_NATIVE_RESUME_RETURN.json').read_bytes()
resumed = json.loads(resume_raw)
completed_raw = (E / 'NATIVE_TURN_COMPLETED.json').read_bytes()
completed = json.loads(completed_raw)
save(A / 'execution_evidence/NATIVE_CONTEXT_IDENTITY.json', {
    'same_native_uuid': resumed['thread']['id'],
    'old_native_resumed': False, 'new_goal_created': False, 'new_lead_created': False,
    'actual_resume_source_sha256': sha(resume_raw),
    'requested_model': 'gpt-6-astra', 'actual_resume_model': resumed['thread']['model'],
    'requested_reasoning_effort': 'ultra', 'hidden_backend': 'UNKNOWN',
    'actual_completion': {'threadId': completed['threadId'],
        'turnId': completed['turn']['id'], 'status': completed['turn']['status'],
        'error': completed['turn'].get('error'), 'source_sha256': sha(completed_raw)},
    'raw_thread_and_event_streams': 'LOCAL_ONLY',
    'supported_goal_calls': 'exact status requests/readbacks preserved; original objective unchanged'})
runtime_names = {'INTERFACE_REPAIR_001.json', 'UNCHANGED_NATIVE_CONFIG_SOURCES.json',
    'audit_actual_service_binding.py', 'audit_frozen_boundaries.py',
    'FROZEN_BOUNDARY_READBACK.json', 'UPSTREAM_READONLY_BOUNDARY.json',
    'OLD_NATIVE_BOUNDARY_HASHES.json', 'ROOT_FINAL_REVIEW_READ.json',
    'PRIVACY_PREFLIGHT.json',
    'HORIZON_READONLY_DOCTOR_SUCCESS.json', 'SERVICE_BINDER_ADAPTATION.json',
    'CHECKPOINT_RECEIPT_001.json', 'ROOT_OPERATIONAL_FAILURES.json',
    'RATE_LIMIT_OBSERVATION.json', 'ROOT_FINALIZATION_PREP_ERROR_001.json',
    'ROOT_NOTE_INPUT_BINDING.json', 'ROOT_CURRENT_SOURCE_REVIEW.json'}
runtime_names.update({'exact_seed_spectral_polynomials.py',
    'exact_seed_spectral_polynomials_fraction.py',
    'exact_seed_spectral_polynomials_fraction.stdout.json',
    'exact_seed_spectral_polynomials_fraction.stderr.txt'})
runtime_names.update(file.name for file in (A / 'runtime').glob('ACTUAL_*_BINDING.json'))
for name in sorted(runtime_names):
    source = A / 'runtime' / name
    if source.exists():
        included.append(copy(source, A / 'execution_evidence' / name))

save(A / 'ARCHIVE_CURATION.json', {'schema': 'c103-source-curation-v1', 'baseline': BASE,
    'created_utc': datetime.now(timezone.utc).isoformat(), 'copies_byte_exact': included,
    'native_local_only': local_only, 'configuration_or_raw_native_events_archived': False,
    'mathematical_log_parts': 'Exact symbolic diagnostic/reproduction logs retained as byte-exact text aliases where needed; no new floating scattering, optimization or numerical endpoint certificate',
    'old_dependencies': 'INPUT_MANIFEST exact baseline paths/hashes; no old verdict promotion'})

root_names = ('USER_TASK.md', 'NATIVE_STAGE_PROMPT.md', 'TARGET_CONTRACT.md',
    'BOUNDARY.json', 'NATIVE_ARCHIVE_BOUNDARY.json', 'INPUT_MANIFEST.json', 'C095_DEPENDENCY_BINDING.json',
    'GOAL_BINDING.json', 'CURRENT_GOAL_OBJECTIVE.md', 'CURRENT_STAGE_REGISTRATION.md',
    'RESULT.md', 'REUSE_MAP.md', 'STATEMENT.md', 'PROOF.md',
    'BASELINE_DOMAIN.md', 'EXACT_ZERO_CONTROL_SET.md',
    'CORE_RANK_AND_CROSSING.md', 'FULL_TAIL_AND_GEOMETRY_BUDGET.md',
    'ATTEMPTS_AND_FAILURES.md', 'REVIEW_COVERAGE.md', 'COMPUTATION_ACCOUNT.md',
    'DEPENDENCY_SCOPE.md', 'RESUME.md', 'PAUSE_HANDOFF.md', 'ROUTE_SELF_REVIEW.md',
    'ROOT_MATH_CHECKPOINT_001.md', 'ROOT_SEED_SPECTRAL_ENUMERATION.md',
    'ROOT_SOURCE_CENTER_ESCAPE_CLOSURE.md', 'ROOT_INCREMENTAL_INPUTS_AND_ERRORS.md',
    'ROOT_SCOPE_REVIEW.md',
    'ROOT_ADJUDICATION.json', 'FINAL_CONTROL_STATE.json', 'ARCHIVE_GUIDE.md',
    'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd', 'ARCHIVE_CURATION.json')
roots = {name: sha((A / name).read_bytes()) for name in root_names}
save(H / 'FINAL_SCOPE_READY.json', {'schema': 'c103-final-scope-ready-v1', 'baseline': BASE,
    'stage': 'continuation_103', 'root_documents': roots, 'native_exit': 0,
    'old_goal_unchanged_paused': True, 'same_topology_goal_actually_paused': True,
    'root_adjudication_sha256': sha((A / 'ROOT_ADJUDICATION.json').read_bytes()),
    'canonical_write': False, 'formalization': 'NOT_FORMALIZED'})
save(H / 'ROOT_APPROVAL_PIN.json', {'schema': 'c103-root-approval-pin-v1',
    'status': 'APPROVED_FOR_EXACT_ARCHIVE', 'reviewed_by': 'root_adjudicator',
    'baseline': BASE, 'stage': 'continuation_103',
    'final_scope_ready_sha256': sha((H / 'FINAL_SCOPE_READY.json').read_bytes()),
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True, 'canonical_promotion': False})
paths = [A / name for name in root_names]
paths.extend((A / 'topology_T008').rglob('*'))
paths.extend((A / 'execution_evidence').rglob('*'))
paths.extend(H / name for name in ('publish_stage.py', 'curate_stage.py', 'c103_contract.py',
    'finalize_root.py', 'FINALIZATION_INPUT.json', 'FINAL_SCOPE_READY.json', 'ROOT_APPROVAL_PIN.json',
    'ISSUE_COMMENT_TEMPLATE.md', 'PR_ADDITION_TEMPLATE.md', 'HELPER_ADAPTATION.json',
    'CURATION_ADAPTATION.json', 'FINALIZER_ADAPTATION.json',
    'CURATION_FINAL_ADAPTATION.json', 'CURATION_GRAPH_SCOPE_ADDENDUM.json', 'build_finalization_input.py',
    'adapt_existing_archive.py', 'prepare_contract_bindings.py',
    'adapt_finalizer.py', 'prepare_native_curation_boundary.py',
    'CURRENT_STAGE_HELPER_CHANGE.json', 'record_root_review.py'))
rows = []
for file in sorted(set(path for path in paths if path.is_file())):
    raw = file.read_bytes()
    raw.decode('utf-8')
    assert b'\0' not in raw and len(raw) <= 1000000, file
    privacy_guard(p, file, raw)
    rows.append({'path': file.relative_to(REPO).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)})
assert all(row['path'].startswith(PREFIX) for row in rows)
save(H / 'ALLOWLIST.json', {'schema': 'c103-exact-additive-allowlist-v1', 'baseline': BASE,
    'prefix': PREFIX, 'files': rows,
    'final_scope_ready_sha256': sha((H / 'FINAL_SCOPE_READY.json').read_bytes()),
    'root_approval_pin_sha256': sha((H / 'ROOT_APPROVAL_PIN.json').read_bytes())})
print(json.dumps({'archive_files': len(rows), 'native_copies': len(included),
    'native_local_only': len(local_only), 'old_goal': 'paused unchanged',
    'same_topology_goal': 'actually paused', 'native_exit': 0,
    'Git_or_remote_mutations': False}))
