"""C119 lifecycle field extraction from actual saved RPCs. No service/API call."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
E = A / 'runtime/native_execution_001'
G = A.parent / 'continuation_097/native/generation'
P = G / 'results/c018_topology/T024'
N = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
O = '01a080e3-282a-72b1-9b37-66bc1ef76205'
TURN = '01a110a4-502f-78a1-8008-cd9b1c70ad71'
load = lambda f: json.loads(f.read_bytes())
sha = lambda b: hashlib.sha256(b).hexdigest()

def save(f, value):
    assert not f.exists(), str(f)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n',
                 encoding='utf-8', newline='\n')

assert load(E/'PROCESS_EXIT.json')['exit_code'] == 0
final = load(E/'NATIVE_TURN_COMPLETED.json')
assert final['native_uuid'] == N and final['turn']['id'] == TURN
assert final['turn']['status'] == 'completed' and final['turn']['error'] is None
roles = load(P/'ROLE_REGISTRY.json')
assert len(roles['roles']) == roles['authors_spawned'] == roles['authors_completed'] == 3
assert roles['authors_close_returned'] == 3
assert roles['nonauthor_reviewers'] == 0 and roles['nonauthor_status'] == 'NOT_DISPATCHED'
assert roles['owned_active_children'] == roles['pending_owned_service_requests'] == 0
assert roles['verification_calls'] == 0 and roles['verification_status'] == 'NOT_SUBMITTED'
closes = []
for row in roles['roles']:
    assert row['type'] == 'AUTHOR' and row['final_status'] == 'completed'
    assert row['requested_model'] == 'gpt-6-astra'
    assert row['requested_reasoning_effort'] == 'ultra'
    assert row['fork_context'] is False and row['descendants'] == 0
    # Resolve the actual disk spelling: legacy RPC suffix references are case-insensitive.
    source = P/row['close_receipt']
    source = next(f for f in source.parent.iterdir() if f.name.lower() == source.name.lower())
    ret = load(source)
    assert set(ret['previous_status']) == {'completed'}
    closes.append({'role': row['role'], 'agent_id': row['agent_id'],
                   'receipt': source.relative_to(P).as_posix(),
                   'sha256': sha(source.read_bytes()),
                   'previous_status': 'completed',
                   'observed_clock': ret.get('requested_at')})

gets = {N: [], O: []}; sets = []; pins = []; visible = []
for q in sorted(E.glob('REQUEST_*.json')):
    req = load(q); method = req['method']
    response = q.with_name(q.name.replace('REQUEST_', 'RESPONSE_'))
    ret = load(response)
    assert 'error' not in ret and 'result' in ret
    if method in ('thread/goal/get', 'thread/goal/set'):
        tid = req['params']['threadId']; assert tid in (N, O)
        pins.append({'request': q.name, 'response': response.name,
                     'method': method, 'threadId': tid,
                     'request_sha256': sha(q.read_bytes()),
                     'response_sha256': sha(response.read_bytes())})
        if method == 'thread/goal/get': gets[tid].append(ret['result'])
        else:
            assert req['params'] == {'threadId': N, 'status': 'paused'}
            sets.append(ret['result'])
    if method in ('thread/resume', 'turn/start', 'turn/steer'):
        assert req['params']['threadId'] == N
        if method == 'turn/steer': assert req['params']['expectedTurnId'] == TURN
        elif method == 'turn/start':
            assert req['params']['model'] == 'gpt-6-astra' and req['params']['effort'] == 'ultra'
            assert req['params']['input'][0]['text'] == (A/'NATIVE_STAGE_PROMPT.md').read_text(encoding='utf-8')
        dest = A/'prompt_lineage/actual_owner_rpc'/q.name
        assert not dest.exists(); dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(q.read_bytes())
        entry = {'method': method, 'request': dest.relative_to(A).as_posix(),
                 'request_sha256': sha(q.read_bytes()), 'response_source': response.name,
                 'response_sha256': sha(response.read_bytes()), 'rpc_error': False}
        if method != 'thread/resume':
            dest = dest.with_name(response.name); assert not dest.exists()
            dest.write_bytes(response.read_bytes())
            entry['response'] = dest.relative_to(A).as_posix()
            entry['response_scope'] = 'Actual metadata-only return; no hidden/private items'
        else: entry['response_scope'] = 'LOCAL_ONLY settings/history metadata; actual return hash only'
        if method == 'turn/steer':
            entry['returned_turnId'] = 'NOT_CAPTURED_BY_EXISTING_METADATA_WRAPPER'
        visible.append(entry)

assert len(gets[N]) == len(gets[O]) == 2 and len(sets) == 1
top0, top1 = gets[N][0], gets[N][-1]
old0, old1 = gets[O][0], gets[O][-1]
assert old0 == old1 and old1['goal']['status'] == 'paused'
expected = (A/'CURRENT_GOAL_OBJECTIVE.md').read_text(encoding='utf-8').strip()
assert top0['goal']['objective'] == expected == top1['goal']['objective']
assert top0['goal']['createdAt'] == 1790920402 == top1['goal']['createdAt']
assert top0['goal']['status'] == top1['goal']['status'] == 'paused'
for key in ('tokensUsed', 'timeUsedSeconds'):
    assert top1['goal'].get(key) >= top0['goal'].get(key)
for name, value in [('OLD_GOAL_BEFORE.json', old0), ('OLD_GOAL_FINAL_READBACK.json', old1),
                    ('TOPOLOGY_GOAL_BEFORE.json', top0), ('TOPOLOGY_GOAL_END_PAUSE.json', sets[0]),
                    ('TOPOLOGY_GOAL_FINAL_READBACK.json', top1)]: save(E/name, value)

completion = {
    'schema': 'c119-owned-native-completion-v1',
    'extraction_utc': datetime.now(timezone.utc).isoformat(),
    'actual_last_goal_observation_utc': load(E/'SAFE_NATIVE_CLOSEOUT.json')['at'],
    'native_thread_id': N, 'latest_mathematical_turn_id': TURN,
    'latest_mathematical_turn_status': 'completed', 'latest_mathematical_turn_error': None,
    'actual_owner_process_exit_code': 0, 'all_C119_owned_roles_closed': True,
    'owned_authors': 3, 'owned_reviewers': 0, 'owned_pending': 0,
    'verification_service': 'NOT_SUBMITTED', 'actual_goal_status': 'paused',
    'old_goal_unchanged_paused': True, 'T0': '2026-10-06T09:49:19Z',
    'historical_counters_reset': False, 'new_goal_or_lead': False, 'automatic_C120': False,
    'unknowns': ['backend execution identity', 'hidden global queues', 'legacy handle34478'],
    'lifecycle_source_pins': pins, 'role_close_receipts': closes,
    'native_role_registry_sha256': sha((P/'ROLE_REGISTRY.json').read_bytes())}
save(A/'ROOT_NATIVE_STAGE_COMPLETION.json', completion)
save(E/'SUPPORTED_LIFECYCLE_BINDING.json', {
    'schema': 'c119-real-rpc-field-extraction-v1',
    'aliases_are_field_extractions_not_new_rpc_calls': True,
    'actual_source_pins': pins, 'visible_dispatch_receipts': visible,
    'old_goal_equal_before_after': True,
    'same_goal_objective_and_createdAt_preserved': True,
    'no_model_requests_or_goal_writes_from_this_script': True})
save(A/'prompt_lineage/ACTUAL_OWNER_RPC_BINDING.json', {
    'schema': 'c119-actual-visible-owner-requests-v1', 'requests': visible,
    'not_reconstructed_from_results': True, 'private_transcripts_exported': False})
print(json.dumps({'main_turn': 'completed', 'owner_process_exit': 0,
                  'same_topology_goal': 'actually paused', 'old_goal': 'unchanged paused',
                  'authors_closed': 3, 'reviews': 0, 'fresh': 'NOT_SUBMITTED',
                  'Goal_or_remote_actions_from_extraction': False}))
