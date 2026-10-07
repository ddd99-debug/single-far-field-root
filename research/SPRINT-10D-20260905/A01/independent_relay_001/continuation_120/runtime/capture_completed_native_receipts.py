"""C120 lifecycle field extraction from actual saved RPCs. No service/API call."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
E = A / 'runtime/native_execution_001'
G = A.parent / 'continuation_097/native/generation'
P = G / 'results/c018_topology/T025'
N = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
O = '01a080e3-282a-72b1-9b37-66bc1ef76205'
TURN = '01a11102-a7a3-7be0-b693-480aeefbc748'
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
closes = []
expected_roles = {
 'A':'01a11106-5639-7a82-9419-d07fae66d36a',
 'B':'01a11106-5c91-7193-a99c-1e574ffe1c92',
 'C':'01a11106-62bf-7d71-be4d-3160814c04a7',
 'R1':'01a11133-a1eb-73e1-963a-9450ee31b94e',
 'R2':'01a11133-a780-7361-b8e4-9d2515c7bbff'}
def lineage_file(stem):
 matches = [f for f in (P/'prompt_lineage').iterdir()
            if f.name.lower().replace('.', '_') == stem.lower().replace('.', '_')]
 assert len(matches)==1,(stem,[f.name for f in matches])
 return matches[0]
for tag, aid in expected_roles.items():
 spawn_q = lineage_file('spawn_'+tag+'_args.json')
 spawn_r = lineage_file('spawn_'+tag+'_return.json')
 request=load(spawn_q); returned=load(spawn_r)['result']
 assert request['model']=='gpt-6-astra'
 assert request['reasoning_effort']=='ultra' and request['fork_context'] is False
 assert returned['agent_id']==aid
 close_q=lineage_file('close_'+tag+'_args.json')
 close_r=lineage_file('close_'+tag+'_return.json')
 assert load(close_q)['target']==aid
 ret=load(close_r)
 assert set(ret['previous_status'])=={'completed'}
 closes.append({'role':('AUTHOR_' if tag in ('A','B','C') else 'NONAUTHOR_')+tag,
                'agent_id':aid,'receipt':close_r.relative_to(P).as_posix(),
                'sha256':sha(close_r.read_bytes()),'previous_status':'completed',
                'close_request_sha256':sha(close_q.read_bytes()),
                'spawn_request_sha256':sha(spawn_q.read_bytes()),
                'spawn_return_sha256':sha(spawn_r.read_bytes()),
                'requested_model':'gpt-6-astra','requested_effort':'ultra',
                'execution_backend':'UNKNOWN'})
for r in ('R1','R2'):
 assert (P/'reviews'/r/'FIRST_REPORT_FREEZE.json').is_file()
 assert (P/'reviews'/r/'REPORT_PACKET005_FREEZE.json').is_file()
assert len(closes)==5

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
    'schema': 'c120-owned-native-completion-v1',
    'extraction_utc': datetime.now(timezone.utc).isoformat(),
    'actual_last_goal_observation_utc': load(E/'SAFE_NATIVE_CLOSEOUT.json')['at'],
    'native_thread_id': N, 'latest_mathematical_turn_id': TURN,
    'latest_mathematical_turn_status': 'completed', 'latest_mathematical_turn_error': None,
    'actual_owner_process_exit_code': 0, 'all_C120_owned_roles_closed': True,
    'owned_authors': 3, 'owned_reviewers': 2, 'owned_pending': 0,
    'verification_service': 'NOT_SUBMITTED', 'actual_goal_status': 'paused',
    'old_goal_unchanged_paused': True, 'T0': '2026-10-06T11:35:32Z',
    'historical_counters_reset': False, 'new_goal_or_lead': False, 'automatic_C121': False,
    'unknowns': ['backend execution identity', 'hidden global queues', 'legacy handle34478'],
    'lifecycle_source_pins': pins, 'role_close_receipts': closes,
    'native_role_registry_sha256': sha((P/'ROLE_REGISTRY.json').read_bytes())}
save(A/'ROOT_NATIVE_STAGE_COMPLETION.json', completion)
save(E/'SUPPORTED_LIFECYCLE_BINDING.json', {
    'schema': 'c120-real-rpc-field-extraction-v1',
    'aliases_are_field_extractions_not_new_rpc_calls': True,
    'actual_source_pins': pins, 'visible_dispatch_receipts': visible,
    'old_goal_equal_before_after': True,
    'same_goal_objective_and_createdAt_preserved': True,
    'no_model_requests_or_goal_writes_from_this_script': True})
save(A/'prompt_lineage/ACTUAL_OWNER_RPC_BINDING.json', {
    'schema': 'c120-actual-visible-owner-requests-v1', 'requests': visible,
    'not_reconstructed_from_results': True, 'private_transcripts_exported': False})
print(json.dumps({'main_turn': 'completed', 'owner_process_exit': 0,
                  'same_topology_goal': 'actually paused', 'old_goal': 'unchanged paused',
                  'authors_closed': 3, 'reviewers_closed': 2, 'reviews': 2, 'fresh': 'NOT_SUBMITTED',
                  'Goal_or_remote_actions_from_extraction': False}))
