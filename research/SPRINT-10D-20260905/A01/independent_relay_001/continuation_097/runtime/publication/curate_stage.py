"""Curate C097 only after actual same-native closeout and explicit root review.

Existing additive private publication flow only. No Git/API mutation here.
Raw events, configuration, binaries and public full-paper corpora remain local.
"""
from pathlib import Path
from datetime import datetime, timezone
import importlib.util, hashlib, json
from c097_contract import privacy_guard

H = Path(__file__).resolve().parent
A = H.parents[1]
R = A.parent
REPO = R.parents[3]
P = A / 'native/generation/results/c018_topology/T002'
E = A / 'runtime/native_execution_001'
BASE = 'ef60bb8e2837213b830c0e1778b4520a72a1f8f9'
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

assert not (H / 'ALLOWLIST.json').exists(), 'Already curated; do not repeat.'
ending = load(E / 'PROCESS_EXIT.json')
assert ending['exit_code'] == 0
old = load(E / 'OLD_GOAL_FINAL_READBACK.json')
new = load(E / 'TOPOLOGY_GOAL_FINAL_READBACK.json')
assert old == load(E / 'OLD_GOAL_BEFORE.json') and old['goal']['status'] == 'paused'
assert new['goal']['threadId'] == '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
assert new['goal']['status'] == 'paused'
assert new['goal']['createdAt'] == load(E / 'TOPOLOGY_GOAL_BEFORE.json')['goal']['createdAt']
root = load(A / 'ROOT_ADJUDICATION.json')
assert root['reviewed_by'] == 'root_adjudicator'
assert root['original_targets'] == {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'}
assert all(root[key] is True for key in ('source_privacy_reviewed',
    'complete_evidence_and_failure_history_reviewed',
    'minimal_historical_dependencies_reviewed', 'fresh_actual_returns_reviewed',
    'independent_reports_reviewed'))
assert root['canonical_write'] is False

included = []
local_only = []
extensions = {'.md', '.json', '.py', '.mjs', '.js', '.txt', '.sha256', '.diff', '.bib', '.ps1'}
for source in sorted(P.rglob('*')):
    if not source.is_file():
        continue
    relative = source.relative_to(P)
    raw = source.read_bytes()
    low = source.name.lower()
    reason = None
    if any(part.lower() in {'downloads', 'logs', 'rendered', 'renders',
        'source_pages', '__pycache__'} for part in relative.parts):
        reason = 'local public corpus/rendering; source identifiers and exact hashes retained'
    elif source.suffix.lower() not in extensions or b'\0' in raw or len(raw) > 1000000:
        reason = 'binary/configuration/private event stream/oversized local evidence'
    elif low.startswith(('search_', 'web_')) and low.endswith('.json'):
        reason = 'raw public retrieval response, not a carrying mathematical artifact'
    else:
        try:
            raw.decode('utf-8')
            privacy_guard(p, source, raw)
        except (UnicodeDecodeError, ValueError) as error:
            reason = 'privacy or UTF-8 guard: ' + str(error)
    if reason is not None:
        local_only.append({'source': str(source), 'native_relative': relative.as_posix(),
            'bytes': len(raw), 'sha256': sha(raw), 'reason': reason})
    else:
        included.append(copy(source, A / 'topology_T002' / relative))

receipt_names = (
    'STARTING.json', 'OLD_GOAL_BEFORE.json', 'TOPOLOGY_GOAL_BEFORE.json',
    'TOPOLOGY_GOAL_STAGE_REGISTRATION.json', 'TOPOLOGY_GOAL_REGISTRATION_READBACK.json',
    'TOPOLOGY_GOAL_ACTIVE.json', 'TOPOLOGY_GOAL_FINAL_READBACK.json',
    'OLD_GOAL_FINAL_READBACK.json', 'FINAL_READY_GOAL_PAUSE.json',
    'TOPOLOGY_GOAL_END_PAUSE.json', 'PROCESS_EXIT.json',
    'ACTUAL_NATIVE_INTERFACE_OR_EXECUTION_ERROR.json', 'ERROR_GOAL_PAUSE.json',
    'ERROR_PAUSE_FAILURE.json', 'PROCESS_REMAINS_AFTER_CLIENT_EOF.json')
for name in receipt_names:
    source = E / name
    if source.exists():
        included.append(copy(source, A / 'execution_evidence/native_execution_001' / name))
for request in sorted(E.glob('REQUEST_*.json')):
    if load(request)['method'] not in {'thread/goal/get', 'thread/goal/set'}:
        continue
    included.append(copy(request, A / 'execution_evidence/native_execution_001' / request.name))
    response = E / request.name.replace('REQUEST_', 'RESPONSE_')
    if response.exists():
        included.append(copy(response, A / 'execution_evidence/native_execution_001' / response.name))
for request in sorted((E / 'control').glob('*.json')):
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
    'raw_thread_and_event_streams': 'LOCAL_ONLY; no account/model-reasoning stream archived',
    'supported_goal_calls': 'native_execution_001; exact requests and readbacks retained'})
for name in ('C033_PIN.json', 'PRIOR_SCOPE_032_PIN.json', 'UPSTREAM_READONLY_BOUNDARY.json',
             'ACTUAL_SERVICE_CALL_BINDING.json', 'ACTUAL_SERVICE_RETURN_BINDING.json'):
    source = A / 'runtime' / name
    if source.exists():
        included.append(copy(source, A / 'execution_evidence' / name))
included.append(copy(A / 'runtime/audit_actual_service_call.py',
    A / 'execution_evidence/audit_actual_service_call.py'))
included.append(copy(A / 'runtime/audit_actual_service_return.py',
    A / 'execution_evidence/audit_actual_service_return.py'))

save(A / 'ARCHIVE_CURATION.json', {'schema': 'c097-source-curation-v1', 'baseline': BASE,
    'created_utc': datetime.now(timezone.utc).isoformat(), 'copies_byte_exact': included,
    'native_local_only': local_only, 'binary_policy_unchanged': True,
    'configuration_or_raw_native_events_archived': False,
    'old_dependencies': 'Exact baseline paths/hashes in INPUT_MANIFEST; no old verdict promotion'})

root_names = ('USER_TASK.md', 'TARGET_CONTRACT.md', 'BOUNDARY.json', 'INPUT_MANIFEST.json',
    'INPUT_MANIFEST_INITIAL_030.json', 'INPUT_MANIFEST_INITIAL_031.json',
    'GOAL_BINDING.json', 'CURRENT_GOAL_OBJECTIVE.md', 'CONTRIBUTION_CORRECTION.md',
    'RESULT.md', 'RESUME.md', 'PAUSE_HANDOFF.md', 'ROUTE_SELF_REVIEW.md',
    'DEPENDENCY_SCOPE.md', 'GEOMETRY_AND_TOPOLOGY.md', 'ORIGINAL_PLANE_MATCHING.md',
    'STATEMENT.md', 'PROOF.md', 'ATTEMPTS_AND_FAILURES.md', 'ROOT_ADJUDICATION.json',
    'FINAL_CONTROL_STATE.json', 'ARCHIVE_GUIDE.md', 'ARCHIVE_CURATION.json')
roots = {name: sha((A / name).read_bytes()) for name in root_names}
save(H / 'FINAL_SCOPE_READY.json', {'schema': 'c097-final-scope-ready-v1', 'baseline': BASE,
    'stage': 'continuation_097', 'root_documents': roots, 'native_exit': 0,
    'old_goal_unchanged_paused': True, 'same_topology_goal_actually_paused': True,
    'root_adjudication_sha256': sha((A / 'ROOT_ADJUDICATION.json').read_bytes()),
    'canonical_write': False, 'formalization': 'NOT_FORMALIZED'})
save(H / 'ROOT_APPROVAL_PIN.json', {'schema': 'c097-root-approval-pin-v1',
    'status': 'APPROVED_FOR_EXACT_ARCHIVE', 'reviewed_by': 'root_adjudicator',
    'baseline': BASE, 'stage': 'continuation_097',
    'final_scope_ready_sha256': sha((H / 'FINAL_SCOPE_READY.json').read_bytes()),
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True, 'canonical_promotion': False})
paths = [A / name for name in root_names]
paths.extend((A / 'topology_T002').rglob('*'))
paths.extend((A / 'execution_evidence').rglob('*'))
paths.extend(H / name for name in ('publish_stage.py', 'curate_stage.py', 'c097_contract.py',
    'finalize_root.py', 'FINAL_SCOPE_READY.json', 'ROOT_APPROVAL_PIN.json',
    'ISSUE_COMMENT_TEMPLATE.md', 'PR_ADDITION_TEMPLATE.md', 'HELPER_ADAPTATION.json'))
rows = []
for file in sorted(set(path for path in paths if path.is_file())):
    raw = file.read_bytes()
    raw.decode('utf-8')
    assert b'\0' not in raw and len(raw) <= 1000000, file
    privacy_guard(p, file, raw)
    rows.append({'path': file.relative_to(REPO).as_posix(), 'bytes': len(raw), 'sha256': sha(raw)})
assert all(row['path'].startswith(PREFIX) for row in rows)
save(H / 'ALLOWLIST.json', {'schema': 'c097-exact-additive-allowlist-v1', 'baseline': BASE,
    'prefix': PREFIX, 'files': rows,
    'final_scope_ready_sha256': sha((H / 'FINAL_SCOPE_READY.json').read_bytes()),
    'root_approval_pin_sha256': sha((H / 'ROOT_APPROVAL_PIN.json').read_bytes())})
print(json.dumps({'archive_files': len(rows), 'native_copies': len(included),
    'native_local_only': len(local_only), 'old_goal': 'paused unchanged',
    'same_topology_goal': 'actually paused', 'native_exit': 0,
    'Git_or_remote_mutations': False}))
