"""Current-stage final assembly within the existing additive private archive flow.

Run only after natural native closeout, root review, and the frozen-boundary audit.
No Goal/model/Git/network mutation. Exact source bytes and role/event receipts are
checked; absent reviews or verification are recorded as absent, not manufactured.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, importlib.util, fnmatch
from c109_contract import privacy_guard

H = Path(__file__).resolve().parent
A = H.parents[1]
R = A.parent
REPO = R.parents[3]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T014'
E = A / 'runtime/native_execution_001'
BASE = 'c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4'
LEAD = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
OLD = '01a080e3-282a-72b1-9b37-66bc1ef76205'
PREFIX = A.relative_to(REPO).as_posix() + '/'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def load(path):
    return json.loads(path.read_bytes())

def write(path, raw):
    assert not path.exists(), str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)

def save(path, value):
    write(path, (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode())

def text(path, value):
    write(path, (value.rstrip() + '\n').encode('utf-8'))

inp = load(H / 'FINALIZATION_INPUT.json')
assert inp['reviewed_by'] == 'root_adjudicator'
assert inp['grade'] in ('NO_NEW_TERMINAL_BRIDGE', 'ACTUAL_MECHANISM_OBSTRUCTION',
                      'P1_SOURCE_SPECIFIC_BRIDGE', 'P2_EXACT_ENDPOINT', 'NEW_NON_SMALL_FORWARD_TOOL')
assert all(inp[key] is True for key in ('complete_derivations_and_failures_read',
    'source_privacy_reviewed', 'scope_and_prior_contribution_corrections_read'))
assert not (H / 'ALLOWLIST.json').exists()
assert (P / 'FINAL_READY.json').exists()
ending = load(E / 'PROCESS_EXIT.json')
assert ending['exit_code'] == 0
completed = load(E / 'NATIVE_TURN_COMPLETED.json')
assert completed['threadId'] == LEAD and completed['turn']['status'] == 'completed'
assert completed['turn'].get('error') is None
old = load(E / 'OLD_GOAL_FINAL_READBACK.json')
new = load(E / 'TOPOLOGY_GOAL_FINAL_READBACK.json')
before = load(E / 'TOPOLOGY_GOAL_BEFORE.json')
assert old == load(E / 'OLD_GOAL_BEFORE.json') and old['goal']['status'] == 'paused'
assert old['goal']['threadId'] == OLD and new['goal']['threadId'] == LEAD
assert new['goal']['status'] == 'paused'
assert all(new['goal'][key] == before['goal'][key] for key in ('createdAt', 'objective'))
assert all(new['goal'][key] >= before['goal'][key] for key in ('tokensUsed', 'timeUsedSeconds'))
assert load(A / 'runtime/FROZEN_BOUNDARY_READBACK.json')['all_exact'] is True

# Bind every current native spawn, close, and verifier item to actual events.
spawned, closed, close_receipts, fresh_started, fresh_completed = set(), set(), [], {}, {}
for line in (E / 'native_events.jsonl').open(encoding='utf-8'):
    row = json.loads(line)
    event = row['event']
    params = event.get('params', {})
    item = params.get('item', {})
    method = event.get('method')
    if (method in ('item/started', 'item/completed')
            and item.get('type') == 'mcpToolCall'
            and item.get('tool') == 'verify_proof_service'):
        target = fresh_started if method == 'item/started' else fresh_completed
        target[item['id']] = {'at': row['observed_utc'], 'thread': params.get('threadId')}
    if method != 'item/completed' or item.get('type') != 'collabAgentToolCall':
        continue
    assert params.get('threadId') == LEAD, 'Unapproved descendant scheduling'
    if item.get('tool') == 'spawnAgent' and item.get('status') == 'completed':
        spawned.update(item.get('receiverThreadIds', []))
    if item.get('tool') == 'closeAgent' and item.get('status') == 'completed':
        for child in item.get('receiverThreadIds', []):
            assert item['agentsStates'][child]['status'] == 'completed'
            closed.add(child)
        close_receipts.append({'at': row['observed_utc'], 'item_id': item['id'],
            'receiverThreadIds': item.get('receiverThreadIds', []), 'status': 'completed'})
roles = inp['actual_role_rows']
children = {row['id'] for row in roles}
assert children == spawned == closed, 'An owned role is missing or not safely closed'
researchers = [row for row in roles if row['kind'] in ('AUTHOR', 'CORPUS')]
reviewers = [row for row in roles if row['kind'] in ('NONAUTHOR', 'REVIEWER')]
assert len(researchers) <= 3 and len(reviewers) <= 2
assert len(researchers) + len(reviewers) == len(roles)
assert all(row['requested_model'] == 'gpt-6-astra'
           and row['reasoning_effort'] == 'ultra' for row in roles)
assert set(fresh_started) == set(fresh_completed), 'Owned verification still pending'
bindings = inp['actual_service_bindings']
assert len(bindings) == len(fresh_started)
ids = set()
for row in bindings:
    path = A / 'runtime' / row['file']
    assert path.resolve().is_relative_to((A / 'runtime').resolve())
    assert sha(path.read_bytes()) == row['sha256']
    binding = load(path)
    identifier = binding['actual_item_id']
    assert identifier in fresh_started and identifier not in ids
    ids.add(identifier)
    assert binding['actual_input_exact_packet_match'] is True
    assert binding['actual_content_and_structuredContent_exact_archive_match'] is True
    assert sha((P / binding['archived_return']).read_bytes()) == binding['archived_return_sha256']
assert ids == set(fresh_started)
for row in inp['reviewed_native_files'] + inp['reviewed_reports']:
    assert sha((P / row['path']).read_bytes()) == row['sha256'], row['path']
assert len(inp['reviewed_reports']) == len(reviewers)
if not fresh_started:
    assert inp['actual_fresh_status'] == 'NOT_SUBMITTED_NO_NEW_MATURE_CLAIM'
    assert inp['grade'] == 'NO_NEW_TERMINAL_BRIDGE'
if not reviewers:
    assert inp['independent_review_status'] == 'NOT_DISPATCHED_NO_NEW_MATURE_CLAIM'

now = datetime.now(timezone.utc).isoformat()
control = {'schema': 'c109-final-supported-control-state-v1', 'observed_utc': now,
    'same_goal': new, 'old_goal': old, 'old_goal_byte_equal_before': True,
    'same_native_uuid': LEAD, 'new_goal_created': False, 'new_lead_created': False,
    'old_native_resumed': False, 'createdAt_preserved': True, 'counters_not_reset': True,
    'objective_unchanged': True, 'stage_scope_registered_separately': True,
    'native_turn': {'threadId': LEAD, 'turnId': completed['turn']['id'],
                    'status': 'completed', 'error': None},
    'native_process_exit': ending, 'actual_roles': roles,
    'research_and_corpus_roles_closed': len(researchers), 'reviewers_closed': len(reviewers),
    'native_child_close_receipts': close_receipts,
    'owned_verifier_requests': {'started': len(fresh_started), 'returned': len(fresh_completed),
        'pending': 0, 'status': inp['actual_fresh_status'], 'actual_bindings': bindings},
    'hidden_global_queue': 'UNKNOWN', 'backend_execution_identity': 'UNKNOWN',
    'original_targets': inp['original_targets'], 'automatic_C110': False,
    'canonical_write': False, 'old_frozen_evidence_changed': False,
    'public_release': False, 'PR91_merge': False}
save(A / 'FINAL_CONTROL_STATE.json', control)
save(A / 'ROOT_ADJUDICATION.json', {'schema': 'c109-root-adjudication-v1',
    'reviewed_by': 'root_adjudicator', 'observed_utc': now, 'baseline': BASE,
    'original_targets': inp['original_targets'], 'result_grade': inp['grade'],
    'correctness_grade': inp['correctness_grade'], 'novelty_grade': inp['novelty_grade'],
    'terminal_contribution_grade': inp['terminal_contribution_grade'],
    'P1_established': inp['P1_established'], 'P2_established': inp['P2_established'],
    'D_established': inp['D_established'], 'H1_established': inp['H1_established'], 'mechanism_grade': inp['mechanism_grade'], 'C105_G1_preserved': True,
    'actual_service_calls': len(fresh_started), 'fresh_actual_returns_reviewed': bool(fresh_started),
    'fresh_actual_verdict': inp['actual_fresh_verdict'],
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True,
    'scope_and_prior_contribution_corrections_read': True,
    'independent_review_status': inp['independent_review_status'],
    'independent_reports_reviewed': bool(reviewers), 'reviewed_reports': inp['reviewed_reports'],
    'reviewed_native_files': inp['reviewed_native_files'],
    'unsubmitted_author_records': 'AUTHOR_RESEARCH or UNCERTIFIED; no inherited acceptance',
    'terminal_gap': inp['terminal_gap'], 'formalization': 'NOT_FORMALIZED', 'canonical_write': False})
for name, value in inp['documents'].items():
    assert '/' not in name and name.endswith(('.md', '.json', '.mmd'))
    if name == 'RESUME.md' and (A / name).exists():
        write(A / 'execution_evidence/ROOT_ACTIVE_RESUME.md', (A / name).read_bytes())
        (A / name).unlink()  # current-stage active resume retained byte-exact above
    if name in inp.get('byte_exact_documents', {}):
        write(A / name, (P / inp['byte_exact_documents'][name]).read_bytes())
    else:
        text(A / name, value.replace('{{EXIT_TIME}}', ending['at']).replace('{{FINAL_OBSERVATION}}', now))
text(H / 'PR_ADDITION_TEMPLATE.md', '<!-- A01-C109-T -->\nC109: #89; CB/SC UNRESOLVED.')
text(H / 'PR_TITLE.txt', load(H / 'SNAPSHOT.json')['pr']['title'])
text(H / 'ISSUE_COMMENT_TEMPLATE.md', inp['issue_comment'])

print(json.dumps({'finalized_utc': now, 'grade': inp['grade'], 'native_exit': 0,
    'same_goal': 'paused', 'old_goal': 'paused unchanged', 'owned_children_closed': len(closed),
    'fresh': inp['actual_fresh_status'], 'Git_or_remote_mutations': False}))
