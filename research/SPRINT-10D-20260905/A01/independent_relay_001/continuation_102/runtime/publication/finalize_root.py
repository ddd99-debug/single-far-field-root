"""Freeze an explicitly reviewed C102 researched boundary after native closeout.

This is the existing private archive finalization step, adapted to a stage with
exact scoped service bindings, if a new limited theorem is submitted. It issues no Goal, model, Git or remote request.
All mathematical prose and reviewed hashes come from FINALIZATION_INPUT.json.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T007'
E = A / 'runtime/native_execution_001'
BASE = 'd24fb6b1fbf98b1dd0aaa837fd24e159042a67d6'
LEAD = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
OLD = '01a080e3-282a-72b1-9b37-66bc1ef76205'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def load(path):
    return json.loads(path.read_bytes())

def write(path, text):
    assert not path.exists(), str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')

def save(path, obj):
    write(path, json.dumps(obj, ensure_ascii=False, indent=2))

inp = load(H / 'FINALIZATION_INPUT.json')
assert inp['reviewed_by'] == 'root_adjudicator'
assert inp['grade'] == 'NO_NEW_TERMINAL_BRIDGE'
assert all(inp[k] is True for k in ('complete_derivations_and_failures_read',
    'review_submission_disposition_read', 'source_privacy_reviewed',
    'scope_and_prior_contribution_corrections_read'))
no_mature_candidate = inp['review_disposition'] == 'NOT_MATURE_FOR_TERMINAL_SUBMISSION'
assert no_mature_candidate, 'This bounded helper is for the explicitly unsubmitted researched boundary.'
assert inp['actual_service_bindings'] == [] and inp['reviewed_reports'] == []
assert inp['actual_fresh_status'] == 'NOT_SUBMITTED'
assert not (H / 'ALLOWLIST.json').exists()
assert (P / 'FINAL_READY.json').exists()
ending = load(E / 'PROCESS_EXIT.json')
assert ending['exit_code'] == 0
completed = load(E / 'NATIVE_TURN_COMPLETED.json')
assert completed['threadId'] == LEAD and completed['turn']['status'] == 'completed'
assert completed['turn'].get('error') is None
old, new = (load(E / f) for f in ('OLD_GOAL_FINAL_READBACK.json', 'TOPOLOGY_GOAL_FINAL_READBACK.json'))
before = load(E / 'TOPOLOGY_GOAL_BEFORE.json')
assert old == load(E / 'OLD_GOAL_BEFORE.json')
assert old['goal']['threadId'] == OLD and old['goal']['status'] == 'paused'
assert new['goal']['threadId'] == LEAD and new['goal']['status'] == 'paused'
assert all(new['goal'][k] == before['goal'][k] for k in ('createdAt', 'objective'))
assert all(new['goal'][k] >= before['goal'][k] for k in ('tokensUsed', 'timeUsedSeconds'))
roles = {'roles': inp['actual_role_rows']}
# Any reviewed fallback role rows must still match the actual native close receipts below.
role_rows = roles.get('roles')
if role_rows is None:
    author_rows, reviewer_rows = roles['authors'], roles['reviewers']
    role_rows = author_rows + reviewer_rows
else:
    author_rows = [r for r in role_rows if r['kind'] == 'AUTHOR']
    reviewer_rows = [r for r in role_rows if r['kind'] in ('NONAUTHOR', 'REVIEWER', 'NONAUTHOR_BOUNDARY_REVIEWER')]
assert len(author_rows) == 3 and len(reviewer_rows) == 0
children = {r.get('context', r.get('id', r.get('thread_id'))) for r in role_rows}
closed, close_receipts, fresh = set(), [], []
for line in (E / 'native_events.jsonl').open(encoding='utf-8'):
    row = json.loads(line)
    event = row['event']
    params = event.get('params', {})
    item = params.get('item', {})
    if (event.get('method') in ('item/started', 'item/completed')
            and item.get('type') == 'mcpToolCall'
            and item.get('tool') == 'verify_proof_service'):
        fresh.append({'at': row['observed_utc'], 'thread': params.get('threadId'),
                      'event': event['method'], 'id': item['id']})
    if event.get('method') != 'item/completed':
        continue
    if (params.get('threadId') == LEAD and item.get('type') == 'collabAgentToolCall'
            and item.get('tool') == 'closeAgent'):
        assert item['status'] == 'completed'
        for child in item['receiverThreadIds']:
            assert item['agentsStates'][child]['status'] == 'completed'
            closed.add(child)
        close_receipts.append({'at': row['observed_utc'], 'item_id': item['id'],
            'receiverThreadIds': item['receiverThreadIds'], 'status': item['status']})
assert children == closed and len(children) == 3
# Bind every observed service item to the current explicitly reviewed receipts.
fresh_started = {r['id']: r for r in fresh if r['event'] == 'item/started'}
fresh_completed = {r['id']: r for r in fresh if r['event'] == 'item/completed'}
assert len(fresh_started) <= 2
assert set(fresh_started) == set(fresh_completed), 'Owned verification still pending.'
assert all(r['thread'] == LEAD for r in fresh), 'Unexpected non-lead service owner.'
binding_rows = inp['actual_service_bindings']
assert len(binding_rows) == len(fresh_started)
binding_ids = set()
for row in binding_rows:
    path = A / 'runtime' / row['file']
    assert path.resolve().is_relative_to((A / 'runtime').resolve())
    assert sha(path.read_bytes()) == row['sha256']
    binding = load(path)
    identifier = binding['actual_item_id']
    assert identifier in fresh_started and identifier not in binding_ids
    binding_ids.add(identifier)
    assert binding['same_native_thread'] == LEAD
    assert binding['actual_input_exact_packet_match'] is True
    assert binding['actual_content_and_structuredContent_exact_archive_match'] is True
    assert sha((P / binding['archived_return']).read_bytes()) == binding['archived_return_sha256']
    packet = P / binding['packet']
    assert sha((packet / 'STATEMENT.md').read_bytes()) == binding['statement_sha256']
    assert sha((packet / 'PROOF.md').read_bytes()) == binding['complete_proof_sha256']
assert binding_ids == set(fresh_started)
verifier_state = {'started': len(fresh_started), 'returned': len(fresh_completed),
                  'pending': 0, 'status': inp['actual_fresh_status'],
                  'actual_binding_receipts': binding_rows,
                  'original_targets_promoted': False}

assert len(inp['reviewed_reports']) == 0
for row in inp['reviewed_native_files'] + inp['reviewed_reports']:
    assert sha((P / row['path']).read_bytes()) == row['sha256'], row['path']
assert load(A / 'runtime/FROZEN_BOUNDARY_READBACK.json')['all_exact'] is True
now = datetime.now(timezone.utc).isoformat()
control = {'schema': 'c102-final-supported-control-state-v1', 'observed_utc': now,
    'same_goal': new, 'old_goal': old, 'old_goal_byte_equal_before': True,
    'same_native_uuid': LEAD, 'new_goal_created': False, 'new_lead_created': False,
    'old_native_resumed': False, 'createdAt_preserved': True, 'counters_not_reset': True,
    'objective_unchanged': True, 'stage_scope_registered_separately': True,
    'native_turn': {'threadId': LEAD, 'turnId': completed['turn']['id'],
                    'status': completed['turn']['status'], 'error': completed['turn'].get('error')},
    'native_process_exit': ending, 'authors_closed': 3, 'reviewers_opened': 0, 'reviewers_closed': 0,
    'native_child_close_receipts': close_receipts,
    'owned_verifier_requests': verifier_state,
    'hidden_global_queue': 'UNKNOWN', 'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'automatic_C103': False, 'canonical_write': False, 'old_frozen_evidence_changed': False,
    'public_release': False, 'PR91_merge': False}
save(A / 'FINAL_CONTROL_STATE.json', control)
save(A / 'ROOT_ADJUDICATION.json', {'schema': 'c102-root-adjudication-v1',
    'reviewed_by': 'root_adjudicator', 'observed_utc': now, 'baseline': BASE,
    'original_targets': control['original_targets'], 'result_grade': inp['grade'],
    'fresh_actual_verdict': inp['actual_fresh_verdict'], 'actual_service_calls': len(fresh_started),
    'fresh_actual_returns_reviewed': True,
    'fresh_review_meaning': inp['fresh_review_meaning'],
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True, 'independent_reports_reviewed': False,
    'review_submission_disposition_reviewed': True,
    'review_disposition': inp['review_disposition'],
    'reason_no_independent_or_fresh_submission': inp['reason_no_submission'],
    'reviewed_reports': inp['reviewed_reports'], 'reviewed_native_files': inp['reviewed_native_files'],
    'unsubmitted_author_records': 'AUTHOR_RESEARCH or UNCERTIFIED; no inherited acceptance',
    'independent_review_scope': inp['independent_review_scope'],
    'terminal_gap': inp['terminal_gap'], 'formalization': 'NOT_FORMALIZED', 'canonical_write': False})
for name, text in inp['documents'].items():
    assert '/' not in name and name.endswith('.md'), name
    if name == 'RESUME.md' and (A / name).exists():
        dest = A / 'execution_evidence/ROOT_ACTIVE_RESUME.md'
        assert not dest.exists()
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((A / name).read_bytes())
        (A / name).unlink()
    if name in inp.get('byte_exact_documents', {}):
        source = P / inp['byte_exact_documents'][name]
        assert not (A / name).exists()
        (A / name).write_bytes(source.read_bytes())
    else:
        write(A / name, text.replace('{{EXIT_TIME}}', ending['at']).replace('{{FINAL_OBSERVATION}}', now))
write(H / 'PR_ADDITION_TEMPLATE.md', '<!-- A01-C102-T -->\nC102: #89; CB/SC UNRESOLVED.')
write(H / 'PR_TITLE.txt', load(H / 'SNAPSHOT.json')['pr']['title'])
write(H / 'ISSUE_COMMENT_TEMPLATE.md', inp['issue_comment'])
print(json.dumps({'finalized_utc': now, 'grade': inp['grade'], 'native_exit': 0,
    'same_goal': 'paused', 'old_goal': 'paused unchanged', 'fresh': inp['actual_fresh_status'],
    'Git_or_remote_mutations': False}))
