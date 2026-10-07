"""Read-only binding of an existing actual mathematical service call/return.

Arguments: exact packet path relative to T011, archived mathematical return path
relative to T011, unique receipt label. No service/model call or verdict inference.
Raw native reasoning, account, configuration and transport metadata stay local.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys

A = Path(__file__).resolve().parents[1]
E = A / 'runtime/native_execution_001'
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T011'
LEAD = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def encoded(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':')).encode('utf-8')

packet = (P / sys.argv[1]).resolve()
return_path = (P / sys.argv[2]).resolve()
label = sys.argv[3]
assert packet.is_relative_to(P.resolve()) and return_path.is_relative_to(P.resolve())
assert label.replace('_', '').isalnum()
packet_binding = json.loads((packet / 'BINDING.json').read_bytes())
if isinstance(packet_binding.get('files'), list):
    # Current packet02 has an exact file manifest and a self-contained full proof.
    proof_file = sys.argv[4] if len(sys.argv) > 4 else 'FULL_PROOF.md'
    assert '/' not in proof_file and chr(92) not in proof_file
    rows = {row['path']: row for row in packet_binding['files']}
    expected = {'statement': (packet / 'STATEMENT.md').read_bytes(),
                'proof': (packet / proof_file).read_bytes()}
    for key, name in [('statement', 'STATEMENT.md'), ('proof', proof_file)]:
        assert len(expected[key]) == rows[name]['bytes']
        assert sha(expected[key]) == rows[name]['sha256']
    source_packet = packet
    standalone_proof = packet / proof_file
else:
    proof_file = packet_binding.get('proof')
    if proof_file is None:
        assert 'proof_with_dependencies_sha256' in packet_binding
        proof_file = 'PROOF_WITH_DEPENDENCIES.md'
    assert '/' not in proof_file and chr(92) not in proof_file
    expected = {'statement': (packet / 'STATEMENT.md').read_bytes(),
                'proof': (packet / proof_file).read_bytes()}
    assert sha(expected['statement']) == packet_binding['statement_sha256']
    expected_proof_hash = packet_binding.get('proof_with_dependencies_sha256',
                                             packet_binding.get('proof_sha256'))
    assert sha(expected['proof']) == expected_proof_hash
    source_packet_name = packet_binding.get('source_packet')
    source_packet = (P / source_packet_name).resolve() if source_packet_name else packet
    assert source_packet.is_relative_to(P.resolve())
    standalone_proof = source_packet / 'PROOF.md'
    assert sha(standalone_proof.read_bytes()) == packet_binding['proof_sha256']
    if source_packet_name:
        dependency = source_packet / 'DEPENDENCIES.md'
        assert sha(dependency.read_bytes()) == packet_binding['dependencies_sha256']
        assert (source_packet / 'STATEMENT.md').read_bytes() == expected['statement']
        separator = b'\n\n# Exact full internal dependency corpus for this submission\n\n'
        assert expected['proof'] == standalone_proof.read_bytes() + separator + dependency.read_bytes()
archive_raw = return_path.read_bytes()
archive = json.loads(archive_raw)
started = []
completed = {}
all_ids = set()
for line in (E / 'native_events.jsonl').open(encoding='utf-8'):
    try:
        observation = json.loads(line)
    except ValueError:
        continue
    event = observation['event']
    params = event.get('params', {})
    item = params.get('item', {})
    if (params.get('threadId') != LEAD or item.get('type') != 'mcpToolCall'
            or item.get('tool') != 'verify_proof_service'):
        continue
    item_id = item.get('id')
    if event.get('method') == 'item/started':
        all_ids.add(item_id)
        args = item.get('arguments')
        if isinstance(args, str):
            args = json.loads(args)
        assert isinstance(args, dict)
        if all(isinstance(args.get(key), str) and args[key].encode('utf-8') == raw
               for key, raw in expected.items()):
            started.append({'at': observation['observed_utc'], 'item': item,
                            'params': params, 'arguments': args})
    elif event.get('method') == 'item/completed':
        completed[item_id] = {'at': observation['observed_utc'], 'item': item}

assert len(all_ids) == 1, 'Actual C106 service-call cap or evidence mismatch.'
assert len(started) == 1, 'Require one unambiguous actual call on these exact bytes.'
call = started[0]
item_id = call['item']['id']
assert item_id in completed, 'Actual call still pending; no return inference.'
done = completed[item_id]
item = done['item']
assert item['status'] == 'completed' and item.get('error') is None
result = item['result']
assert result.get('content') == archive.get('content')
assert result.get('structuredContent') == archive.get('structuredContent')
payload = result.get('structuredContent') or {}
if 'statement' in payload:
    assert payload['statement'].encode('utf-8') == expected['statement']
report = payload.get('verification_report') or {}
receipt = {
    'schema': 'c106-actual-service-byte-binding-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'packet': packet.relative_to(P).as_posix(),
    'archived_return': return_path.relative_to(P).as_posix(),
    'same_native_thread': LEAD, 'native_turn': call['params'].get('turnId'),
    'actual_item_id': item_id, 'actual_started_utc': call['at'],
    'actual_returned_utc': done['at'], 'argument_names': sorted(call['arguments']),
    'actual_started_item_sha256': sha(encoded(call['item'])),
    'actual_completed_item_sha256': sha(encoded(item)),
    'statement_sha256': sha(expected['statement']),
    'complete_proof_sha256': sha(expected['proof']),
    'actual_proof_source_file': proof_file,
    'standalone_proof_sha256': sha(standalone_proof.read_bytes()),
    'standalone_proof_source': standalone_proof.relative_to(P).as_posix(),
    'actual_input_exact_packet_match': True,
    'actual_content_and_structuredContent_exact_archive_match': True,
    'archived_return_sha256': sha(archive_raw),
    'actual_payload_sha256': sha(encoded(payload)),
    'actual_verdict': payload.get('verdict', 'UNKNOWN'),
    'critical_errors': report.get('critical_errors', 'UNKNOWN'),
    'gaps': report.get('gaps', 'UNKNOWN'),
    'isError': archive.get('isError', 'UNKNOWN'),
    'observed_total_owned_service_calls': len(all_ids),
    'raw_native_events_and_meta': 'LOCAL_ONLY; never published',
    'model_reasoning_read_or_exported': False,
    'new_service_or_model_requests': 0,
    'mathematical_acceptance_not_inferred_from_archive_or_process_exit': True}
destination = A / 'runtime' / ('ACTUAL_' + label + '_BINDING.json')
assert not destination.exists(), 'Preserve prior exact binding audit.'
destination.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n',
                       encoding='utf-8', newline='\n')
print(json.dumps(receipt, ensure_ascii=False, indent=2))
