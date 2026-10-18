"""R006 visible-prompt and native-interface audit, with no protected payload export.



This is an evidence audit, not a proof review or plaintext attestation of an

encrypted provider transport. The original failed setup attempts remain real.

"""

import hashlib

import json

from datetime import datetime, timezone

from pathlib import Path



R = Path(__file__).resolve().parent

G = R / 'native/generation'

B = json.loads((R / 'ACTIVATION_BINDING.json').read_text(encoding='utf-8-sig'))

D = json.loads((R / 'NATIVE_MAIN_DISPATCH.json').read_text(encoding='utf-8-sig'))

ROOT = Path(r'C:\Users\dell\.codex\sessions\2026\10\16\rollout-2026-10-16T11-01-49-01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.jsonl')





def sha(data):

    return hashlib.sha256(data).hexdigest()





def clean(value):

    if isinstance(value, dict):

        return {k: clean(v) for k, v in value.items()}

    if isinstance(value, list):

        return [clean(v) for v in value]

    if isinstance(value, str):

        if value.startswith('gAAAA'):

            return {'protected_payload_omitted': True, 'sha256': sha(value.encode())}

        if value.startswith(('{', '[')):

            try:

                return clean(json.loads(value))

            except ValueError:

                pass

    return value





def read_jsonl(path, offset=0):

    with path.open('rb') as stream:

        stream.seek(offset)

        for raw in stream:

            try:

                yield json.loads(raw)

            except ValueError:

                continue





def target(value):

    if value in {'root', '/root', 'parent', 'M', 'main'}:

        return '/root'

    if isinstance(value, str) and value.lower().startswith('r006_'):

        return '/root/' + value.lower()

    return value





def dt(value):

    return datetime.fromisoformat(value.replace('Z', '+00:00')) if value else None





sessions = [(ROOT, '/root', D['pre_resume_session_offset'])]

for folder in [ROOT.parent, ROOT.parent.parent / '17']:

    if not folder.exists():

        continue

    for path in folder.glob('*.jsonl'):

        with path.open('rb') as stream:

            first = stream.readline()

        try:

            meta = json.loads(first).get('payload', {})

        except ValueError:

            continue

        source = meta.get('source', {})

        sub = source.get('subagent', {}) if isinstance(source, dict) else {}

        spawn = sub.get('thread_spawn', {}) if isinstance(sub, dict) else {}

        if not isinstance(spawn, dict):

            continue

        if spawn.get('parent_thread_id') == B['RUN_ID'] and Path(meta.get('cwd', '')).resolve() == G.resolve():

            sessions.append((path, spawn.get('agent_path'), 0))



interfaces = []

for path, actor, offset in sessions:

    calls = {}

    for event in read_jsonl(path, offset):

        p = event.get('payload', {})

        name = p.get('name', '')

        if p.get('namespace') == 'collaboration' or name.startswith('collaboration.'):

            cid = p.get('call_id')

            calls[cid] = name

            interfaces.append({'actor': actor, 'timestamp': event.get('timestamp'),

                'kind': 'call', 'name': name, 'call_id': cid,

                'arguments': clean(p.get('arguments', p.get('input', '')))})

        elif p.get('call_id') in calls and p.get('type', '').endswith('_output'):

            interfaces.append({'actor': actor, 'timestamp': event.get('timestamp'),

                'kind': 'actual_return', 'name': calls[p['call_id']],

                'call_id': p['call_id'], 'output': clean(p.get('output', ''))})



ledger_paths = [R/'DISPATCH_LEDGER.jsonl', R/'SUPERVISOR_DISPATCH_LEDGER.jsonl']

ledger_paths += list((G/'runtime').rglob('*DISPATCH_LEDGER.jsonl'))

ledger_paths += list((G/'results').rglob('*DISPATCH_LEDGER.jsonl'))

ledger_paths += list((R/'attempts').rglob('*DISPATCH_LEDGER.jsonl'))

ledgers = []

auxiliary_receipts = []

for path in sorted(set(ledger_paths), key=lambda p: ('/evidence/' in p.as_posix(), p.as_posix())):

    if not path.is_file():

        continue

    for line, row in enumerate(read_jsonl(path), 1):

        relative = next((row[k] for k in ['actual_sent_text', 'path', 'prompt_path',

            'visible_message_path', 'actual_path', 'file'] if row.get(k)), '')

        expected = next((row[k] for k in ['actual_sent_sha256', 'sha256',

            'prompt_sha256'] if row.get(k)), None)

        # The reviewers append actual return notes to the same ledger. Such

        # a row is not another prompt and has no pre-dispatch prompt hash.

        receipt_relative = row.get('return_file', row.get('actual_return_path'))

        if not relative and expected is None and receipt_relative:

            receipt_candidates = [G/receipt_relative, R.parent/receipt_relative,

                R/receipt_relative, path.parent/receipt_relative,

                path.parent.parent/receipt_relative]

            receipt_files = list(dict.fromkeys(p.resolve() for p in receipt_candidates if p.is_file()))

            auxiliary_receipts.append({'ledger': path.relative_to(R).as_posix(),

                'line': line, 'record': row, 'kind': 'actual_return_note_not_a_prompt',

                'receipt_file_exists': bool(receipt_files),

                'files': [{'path': p.relative_to(R.parent).as_posix(),

                    'bytes': p.stat().st_size, 'observed_sha256': sha(p.read_bytes())}

                    for p in receipt_files]})

            continue

        candidates = [G/relative, R.parent/relative, R/relative,

                      path.parent/relative, path.parent.parent/relative] if relative else []

        matches = [p.resolve() for p in candidates if p.is_file() and

                   isinstance(expected, str) and sha(p.read_bytes()) == expected.lower()]

        matches = list(dict.fromkeys(matches))

        count = next((row[k] for k in ['utf8_bytes', 'bytes', 'prompt_bytes'] if row.get(k) is not None), None)

        record_identity = sha(json.dumps(row, ensure_ascii=False, sort_keys=True).encode('utf-8'))

        original_record = next((x for x in ledgers if x['record_identity'] == record_identity), None)

        ledgers.append({'ledger': path.relative_to(R).as_posix(), 'line': line,

            'record_identity': record_identity,

            'exact_record_copy_of': {'ledger': original_record['ledger'], 'line': original_record['line']} if original_record else None,

            'record': row, 'saved_file_hash_matches': bool(matches),

            'saved_byte_count_matches': all(len(p.read_bytes()) == count for p in matches) if matches and count is not None else None,

            'matching_paths': [p.relative_to(R.parent).as_posix() for p in matches],

            'path': relative})



role_alias = {}

for _, actor, _ in sessions:

    if actor and actor.startswith('/root/r006_'):

        suffix = actor.rsplit('r006_', 1)[-1]

        role_alias[suffix.upper()] = actor

        role_alias['R006_' + suffix.upper()] = actor

        if suffix in {'review_c1', 'review_c2'}:

            role_alias['R' + suffix[-1]] = actor

for item in ledgers:

    row = item['record']

    if (item['ledger'].startswith('native/generation/runtime/') and

        str(row.get('mechanism', '')).split('.')[-1] == 'spawn_agent'):

        actual = target(row.get('target'))

        if actual in {actor for _, actor, _ in sessions} and row.get('role'):

            role_alias[row['role']] = actual





def actor_for(item):

    row = item['record']

    sender = row.get('sender')

    if sender:

        return role_alias.get(sender, target(sender))

    if item['ledger'].startswith('native/generation/runtime/'):

        return '/root'

    role = row.get('role', row.get('lane', ''))

    if role in role_alias:

        return role_alias[role]

    for label, actual in role_alias.items():

        if role.startswith(label + '_'):

            return actual

    rel = item['path'].replace('\\', '/')

    if '/reviews/corner_scope/' in rel:

        review_role = rel.split('/reviews/corner_scope/', 1)[1].split('/')[0]

        if review_role in role_alias:

            return role_alias[review_role]

    if '/lanes/' in rel:

        lane = rel.split('/lanes/', 1)[1].split('/')[0]

        if lane in role_alias:

            return role_alias[lane]

        for label, actual in role_alias.items():

            if lane.startswith(label + '_'):

                return actual

    return None





call_candidates = [x for x in interfaces if x['kind'] == 'call' and

    x['name'].split('.')[-1] in {'spawn_agent', 'send_message', 'followup_task'}]

used = set()

associations = []

for item in ledgers:

    row = item['record']

    if item['exact_record_copy_of']:

        associations.append({'ledger': item['ledger'], 'line': item['line'],

            'path': item['path'], 'kind': 'exact_archival_copy_of_existing_dispatch_record',

            'original_record': item['exact_record_copy_of'],

            'saved_file_hash_matches': item['saved_file_hash_matches']})

        continue

    mechanism = str(next((row[k] for k in ['mechanism', 'tool', 'delivery_tool', 'channel'] if row.get(k)), ''))

    is_collaboration = mechanism.split('.')[-1] in {'spawn_agent', 'send_message', 'followup_task'}

    if not is_collaboration:

        associations.append({'ledger': item['ledger'], 'line': item['line'],

            'path': item['path'], 'kind': 'separate_resume_MCP_final_or_artifact_receipt',

            'saved_file_hash_matches': item['saved_file_hash_matches']})

        continue

    actor = actor_for(item)

    receiver = target(row.get('target', row.get('recipient')))

    # An explicit replacement can identify a preparation that was never sent.
    # Require that no matching native call predates the replacement's save.
    superseding = [later for later in ledgers if later['ledger'] == item['ledger']
        and later['line'] > item['line']
        and (later['record'].get('supersedes_untransmitted') == item['path']
             or (Path(item['path']).stem + ' was prepared but not dispatched')
                in str(later['record'].get('note', '')))]
    if superseding:
        replacement = superseding[0]
        rr = replacement['record']
        replacement_time = next((rr[k] for k in ['pre_dispatch_utc', 'pre_dispatch_at_utc',
            'saved_before_dispatch_at_utc', 'actual_utc', 'utc'] if rr.get(k)), None)
        original_time = next((row[k] for k in ['pre_dispatch_utc', 'pre_dispatch_at_utc',
            'saved_before_dispatch_at_utc', 'actual_utc', 'utc'] if row.get(k)), None)
        earlier_calls = [c for c in call_candidates if isinstance(c['arguments'], dict)
            and c['actor'] == actor
            and c['name'].split('.')[-1] == mechanism.split('.')[-1]
            and target(c['arguments'].get('target', c['arguments'].get('task_name'))) == receiver
            and original_time and replacement_time
            and dt(original_time) <= dt(c['timestamp']) < dt(replacement_time)]
        if original_time and replacement_time and not earlier_calls:
            associations.append({'ledger': item['ledger'], 'line': item['line'],
                'path': item['path'], 'kind': 'superseded_preparation_not_dispatched',
                'replacement_record': {'ledger': replacement['ledger'], 'line': replacement['line']},
                'saved_file_hash_matches': item['saved_file_hash_matches'],
                'evidence': 'Explicit supersedes_untransmitted record; no same actor/method/target call between the two save times.'})
            continue
    # The first batch prepared uppercase A/B/C names. Only uppercase A was

    # actually attempted and rejected. B/C's original preparations were

    # superseded by the saved lowercase correction before any dispatch.

    # Keep those original ledger rows, but never invent a dispatch for them.

    raw_receiver = row.get('target', row.get('recipient'))

    if mechanism.split('.')[-1] == 'spawn_agent' and isinstance(raw_receiver, str):

        exact_attempts = [c for c in call_candidates if c['actor'] == actor

            and c['name'].split('.')[-1] == 'spawn_agent'

            and isinstance(c['arguments'], dict)

            and c['arguments'].get('task_name') == raw_receiver]

        replacements = [later for later in ledgers if later['ledger'] == item['ledger']

            and later['line'] > item['line']

            and later['record'].get('sha256') == row.get('sha256')

            and later['record'].get('target') == raw_receiver.lower()

            and 'lowercase task name required' in str(later['record'].get('note', ''))]

        if not exact_attempts and raw_receiver != raw_receiver.lower() and replacements:

            replacement = replacements[0]

            associations.append({'ledger': item['ledger'], 'line': item['line'],

                'path': item['path'], 'kind': 'superseded_preparation_not_dispatched',

                'replacement_record': {'ledger': replacement['ledger'], 'line': replacement['line']},

                'saved_file_hash_matches': item['saved_file_hash_matches'],

                'evidence': 'No exact-name native spawn call; same saved text received an explicit lowercase correction before its actual dispatch.'})

            continue

    pre = next((row[k] for k in ['pre_dispatch_utc', 'pre_dispatch_at_utc',

        'saved_before_dispatch_at_utc', 'actual_utc', 'utc'] if row.get(k)), None)

    possible = []

    for call in call_candidates:

        args = call['arguments']

        if not isinstance(args, dict):

            continue

        destination = target(args.get('target', args.get('task_name')))

        if (call['call_id'] not in used and actor == call['actor'] and
            call['name'].split('.')[-1] == mechanism.split('.')[-1] and

            receiver == destination and pre and dt(call['timestamp']) >= dt(pre)):

            possible.append(call)

    possible.sort(key=lambda x: x['timestamp'])

    match = possible[0] if possible else None

    if match:

        used.add(match['call_id'])

    associations.append({'ledger': item['ledger'], 'line': item['line'],

        'path': item['path'], 'actor': actor, 'target': receiver,

        'saved_file_hash_matches': item['saved_file_hash_matches'],

        'declared_pre_dispatch_utc': pre,

        'actual_call_id': match['call_id'] if match else None,

        'actual_call_utc': match['timestamp'] if match else None,

        'temporal_match': bool(match),

        'limitation': 'Actor/target/time association; protected body is not plaintext-byte-compared.'})



out = {'round': 'CB2D-R006', 'RUN_ID': B['RUN_ID'], 'ACTIVATION_ID': B['ACTIVATION_ID'],

    'observed_at_utc': datetime.now(timezone.utc).isoformat(),

    'scope': 'All R006 root interface records from first R006 dispatch, plus only same-parent/current-R006-cwd child interface records; no private reasoning or protected payload exported.',

    'transport_limitation': 'Saved visible prompt hashes and actual dispatch timestamps are separate evidence. Protected transport cannot be independently plaintext-byte-compared. No missing R001 text reconstructed.',

    'ledger_records': ledgers, 'auxiliary_receipt_records': auxiliary_receipts,

    'dispatch_time_associations': associations,

    'unassociated_dispatch_calls': [x for x in call_candidates if x['call_id'] not in used],

    'interface_records': sorted(interfaces, key=lambda x: x.get('timestamp') or '')}

(R/'DISPATCH_AUDIT.json').write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

print(json.dumps({'ledger_records': len(ledgers), 'interface_records': len(interfaces),

    'auxiliary_receipt_records': len(auxiliary_receipts),

    'missing_auxiliary_receipts': [x for x in auxiliary_receipts if not x['receipt_file_exists']],

    'unmatched_hashes': [{'ledger':x['ledger'],'line':x['line'],'path':x['path']} for x in ledgers if not x['saved_file_hash_matches']],

    'unmatched_time_associations': [x for x in associations if x.get('temporal_match') is False],

    'unassociated_dispatch_call_count': len(out['unassociated_dispatch_calls'])}, ensure_ascii=False))

