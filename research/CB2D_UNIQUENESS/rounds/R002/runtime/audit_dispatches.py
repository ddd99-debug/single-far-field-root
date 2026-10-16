"""Audit R002 visible dispatch files against scoped native interface metadata.

Provider-protected payloads are neither copied nor decrypted. A matching
pre-dispatch file/ledger is evidence of saved visible text, not an independent
attestation that the protected transport body equals it.
"""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R / 'native/generation'
B = json.loads((R / 'ACTIVATION_BINDING.json').read_text(encoding='utf-8'))
D = json.loads((R / 'NATIVE_MAIN_DISPATCH.json').read_text(encoding='utf-8'))
ROOT_SESSION = Path(r'C:\Users\dell\.codex\sessions\2026\10\16\rollout-2026-10-16T11-01-49-01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.jsonl')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def visible_path(row):
    for key in ['path', 'prompt_path', 'visible_message_path']:
        if row.get(key):
            return row[key]
    dispatch = row.get('dispatch', '')
    if isinstance(dispatch, str) and dispatch.endswith('.md') and ('/' in dispatch or '\\' in dispatch):
        return dispatch
    return ''


def role_key(value):
    return value.removeprefix('R002/') if isinstance(value, str) else value


def sanitize(value):
    if isinstance(value, dict):
        return {k: sanitize(v) for k, v in value.items()}
    if isinstance(value, list):
        return [sanitize(v) for v in value]
    if isinstance(value, str):
        if value.startswith('gAAAA'):
            return {'protected_payload_omitted': True, 'sha256': sha(value.encode())}
        if value.startswith(('{', '[')):
            try:
                return sanitize(json.loads(value))
            except ValueError:
                pass
    return value


sessions = [(ROOT_SESSION, '/root', D['pre_resume_session_offset'])]
for path in ROOT_SESSION.parent.glob('*.jsonl'):
    with path.open('rb') as stream:
        first = stream.readline()
    try:
        meta = json.loads(first).get('payload', {})
    except ValueError:
        continue
    source = meta.get('source', {})
    sub = source.get('subagent', {}) if isinstance(source, dict) else {}
    spawned = sub.get('thread_spawn', {}) if isinstance(sub, dict) else {}
    if not isinstance(spawned, dict):
        continue
    if spawned.get('parent_thread_id') == B['RUN_ID'] and Path(meta.get('cwd', '')).resolve() == G.resolve():
        sessions.append((path, spawned.get('agent_path'), 0))

interfaces = []
for path, agent, offset in sessions:
    calls = {}
    with path.open('rb') as stream:
        stream.seek(offset)
        for raw in stream:
            try:
                event = json.loads(raw)
            except ValueError:
                continue
            payload = event.get('payload', {})
            name = payload.get('name', '')
            if payload.get('namespace') == 'collaboration' or name.startswith('collaboration.'):
                cid = payload.get('call_id')
                calls[cid] = name
                interfaces.append({'agent': agent, 'timestamp': event.get('timestamp'),
                    'kind': 'call', 'name': name, 'call_id': cid,
                    'arguments': sanitize(payload.get('arguments', payload.get('input', '')))})
            elif payload.get('call_id') in calls and payload.get('type', '').endswith('_output'):
                interfaces.append({'agent': agent, 'timestamp': event.get('timestamp'),
                    'kind': 'actual_return', 'name': calls[payload['call_id']],
                    'call_id': payload['call_id'], 'output': sanitize(payload.get('output', ''))})

ledgers = []
for path in [R / 'DISPATCH_LEDGER.jsonl', R / 'SUPERVISOR_DISPATCH_LEDGER.jsonl', G / 'runtime/DISPATCH_LEDGER.jsonl']:
    if not path.is_file():
        continue
    for line_number, raw in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1):
        if not raw.strip():
            continue
        try:
            row = json.loads(raw)
        except ValueError:
            ledgers.append({'ledger': str(path.relative_to(R)), 'line': line_number, 'parse_error': True})
            continue
        if row.get('event') == 'actual_dispatch_return':
            returned = G / row.get('actual_return_path', '')
            return_data = returned.read_bytes() if returned.is_file() else None
            ledgers.append({'ledger': str(path.relative_to(R)), 'line': line_number,
                            'record': row, 'record_kind': 'actual_return_not_dispatch',
                            'return_file_exists': return_data is not None,
                            'actual_saved_return_sha256': sha(return_data) if return_data is not None else None,
                            'return_byte_count_matches': return_data is not None and len(return_data) == row.get('return_bytes'),
                            'limitation': 'Return record, not an outgoing prompt; actual interface return is separately retained below.'})
            continue
        relative = visible_path(row)
        if not relative and row.get('event', '').endswith('_frozen') and not row.get('target', row.get('recipient')):
            checks = []
            lane = str(row.get('role', '')).split('/')[-1]
            folder = G / 'results/cb2d/CB2D-R001-20261016/lanes' / lane
            files = [p for p in folder.glob('*') if p.is_file() and p.suffix in {'.md', '.txt'}]
            for field, value in row.items():
                if field.endswith('_sha256') and isinstance(value, str):
                    exact = [p for p in files if sha(p.read_bytes()) == value.lower()]
                    checks.append({'field': field, 'sha256': value.lower(),
                                   'matches': [str(p.relative_to(R.parent)) for p in exact]})
            ledgers.append({'ledger': str(path.relative_to(R)), 'line': line_number,
                            'record': row, 'record_kind': 'artifact_freeze_not_dispatch',
                            'saved_file_hash_matches': bool(checks) and all(c['matches'] for c in checks),
                            'artifact_hash_checks': checks})
            continue
        candidates = [G / relative, R.parent / relative, R / relative] if relative else []
        expected_hash = row.get('sha256', row.get('prompt_sha256'))
        if isinstance(expected_hash, str):
            expected_hash = expected_hash.lower()
        exact = [p for p in candidates if p.is_file() and sha(p.read_bytes()) == expected_hash]
        ledgers.append({'ledger': str(path.relative_to(R)), 'line': line_number,
                       'record': row, 'saved_file_hash_matches': bool(exact),
                       'matching_paths': [str(p.relative_to(R.parent)) for p in exact]})

def normalized_target(value):
    if value in {'root', '/root'}:
        return '/root'
    if isinstance(value, str) and value.startswith('r002_'):
        return '/root/' + value
    return value


def timestamp(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')) if value else None


role_map = {}
for item in ledgers:
    row = item.get('record', {})
    target = normalized_target(row.get('target', row.get('recipient')))
    if isinstance(target, str) and target.startswith('/root/'):
        for role in [row.get('role'), row.get('intended_role')]:
            if role:
                role_map[role_key(role)] = target

call_candidates = [x for x in interfaces if x['kind'] == 'call' and x['name'].split('.')[-1] in {'spawn_agent', 'send_message', 'followup_task'}]
for call in call_candidates:
    args = call.get('arguments', {})
    call['normalized_target'] = normalized_target(args.get('target', args.get('task_name'))) if isinstance(args, dict) else None

matches = []
seen_rows = set()
used_calls = set()
for item in ledgers:
    row = item.get('record', {})
    path = visible_path(row)
    if item.get('record_kind') == 'actual_return_not_dispatch':
        matches.append({'kind': 'actual_return_not_dispatch',
                        'ledger_line': item['line'],
                        'return_file_exists': item.get('return_file_exists'),
                        'return_byte_count_matches': item.get('return_byte_count_matches')})
        continue
    if item.get('record_kind') == 'artifact_freeze_not_dispatch':
        matches.append({'kind': 'artifact_freeze_not_dispatch',
                        'ledger_line': item['line'],
                        'saved_file_hash_matches': item.get('saved_file_hash_matches'),
                        'limitation': 'A frozen proof/report is not evidence that an exact outgoing message was saved before dispatch.'})
        continue
    key = (path, row.get('sha256', row.get('prompt_sha256')))
    if key in seen_rows:
        continue
    seen_rows.add(key)
    target = normalized_target(row.get('target', row.get('recipient')))
    if row.get('channel') == 'final' or row.get('tool') == 'final' or row.get('mechanism') == 'final_channel':
        matches.append({'path': path, 'kind': 'final_response_not_dispatch_tool',
                        'saved_file_hash_matches': item.get('saved_file_hash_matches'),
                        'limitation': 'Pre-saved final-response text; no send_message call is asserted. Role completion is checked separately against actual lifecycle metadata.'})
        continue
    if row.get('event_type') == 'R002_supervisor_visible_handoff' or row.get('sequence') == 0:
        matches.append({'path': path, 'kind': 'separate_native_resume_or_MCP_receipt', 'saved_file_hash_matches': item.get('saved_file_hash_matches')})
        continue
    if row.get('event') == 'role_dispatch_visible_prompt' and target is None:
        matches.append({'path': path, 'kind': 'receiver_copy_after_dispatch_not_a_new_dispatch',
                        'saved_file_hash_matches': item.get('saved_file_hash_matches'),
                        'limitation': 'This recipient-side capture is not pre-dispatch evidence; the parent dispatch has its own file, hash and actual interface record.'})
        continue
    actor = '/root' if target != '/root' else role_map.get(role_key(row.get('sender', row.get('role'))))
    pre = next((row[k] for k in ['pre_dispatch_utc', 'pre_dispatch_at_utc', 'saved_before_dispatch_at_utc', 'actual_utc', 'utc'] if row.get(k)), None)
    possible = [call for call in call_candidates if call['call_id'] not in used_calls and call['agent'] == actor and call['normalized_target'] == target and pre and timestamp(call['timestamp']) >= timestamp(pre)]
    possible.sort(key=lambda call: call['timestamp'])
    match = possible[0] if possible else None
    if match:
        used_calls.add(match['call_id'])
    matches.append({'path': path, 'actor_inferred_from_ledger': actor, 'target': target,
        'saved_file_hash_matches': item.get('saved_file_hash_matches'), 'declared_pre_dispatch_utc': pre,
        'matching_actual_call_id': match['call_id'] if match else None,
        'actual_call_utc': match['timestamp'] if match else None,
        'temporal_match': bool(match),
        'limitation': 'Actor/target/time association only; protected body is not plaintext-byte-compared.'})

reported_mismatches = []
for path in sorted((G / 'runtime').glob('*.json')):
    try:
        receipt = json.loads(path.read_text(encoding='utf-8-sig'))
    except (ValueError, UnicodeDecodeError):
        continue
    if isinstance(receipt, dict) and receipt.get('exact_message_mismatch'):
        reported_mismatches.append({'receipt_path': path.relative_to(R.parent).as_posix(),
                                   'receipt_sha256': sha(path.read_bytes()), 'record': receipt})

out = {'round': 'CB2D-R002-20261016', 'RUN_ID': B['RUN_ID'], 'ACTIVATION_ID': B['ACTIVATION_ID'],
       'observed_at_utc': datetime.now(timezone.utc).isoformat(),
       'scope': 'Native main after R002 offset and only its children with this R002 cwd; interface calls/returns only, no private reasoning or provider protected bodies.',
       'transport_limitation': 'Protected transport cannot be independently plaintext-byte-compared; saved visible prompt hashes and actual dispatch timestamps are separate evidence. No R001 missing text reconstructed.',
       'ledger_records': ledgers, 'dispatch_time_associations': matches,
       'reported_visible_transport_mismatches': reported_mismatches,
       'unassociated_dispatch_calls': [x for x in call_candidates if x['call_id'] not in used_calls],
       'interface_records': sorted(interfaces, key=lambda x: x.get('timestamp') or '')}
(R / 'DISPATCH_AUDIT.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'ledger_records': len(ledgers), 'interface_records': len(interfaces),
                  'unmatched_hashes': [x for x in ledgers if x.get('record_kind') != 'actual_return_not_dispatch' and not x.get('saved_file_hash_matches')],
                  'unmatched_time_associations': [x for x in matches if x.get('temporal_match') is False],
                  'unassociated_dispatch_call_count': len(out['unassociated_dispatch_calls']),
                  'reported_visible_transport_mismatch_count': len(reported_mismatches),
                  'receipt': str(R / 'DISPATCH_AUDIT.json')}, ensure_ascii=False))
