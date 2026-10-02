"""Read-only audit of actual C097 MCP argument bindings, never of reasoning items."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
E = A / 'runtime/native_execution_001'
P = A / 'native/generation/results/c018_topology/T002'
PACKET = P / 'evidence/submission02_shifted'
LEAD = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'

def sha(data):
    return hashlib.sha256(data).hexdigest()

found = []
for line in (E / 'native_events.jsonl').open(encoding='utf-8'):
    event = json.loads(line)
    value = event['event']
    params = value.get('params', {})
    item = params.get('item', {})
    if (value.get('method') != 'item/started' or
        params.get('threadId') != LEAD or
        item.get('type') != 'mcpToolCall' or
        item.get('tool') != 'verify_proof_service'):
        continue
    args = item.get('arguments')
    if isinstance(args, str):
        args = json.loads(args)
    assert isinstance(args, dict), 'Actual arguments unavailable; do not infer a binding.'
    expected = {name.lower(): (PACKET / (name + '.md')).read_bytes()
                for name in ('STATEMENT', 'PROOF')}
    checks = {}
    for name, raw in expected.items():
        assert isinstance(args.get(name), str)
        actual = args[name].encode('utf-8')
        checks[name] = {'bytes': len(actual), 'sha256': sha(actual),
                        'exact_packet_match': actual == raw}
    found.append({'started_utc': event['observed_utc'],
        'native_thread': LEAD, 'native_turn': params.get('turnId'),
        'item_id': item.get('id'), 'server': item.get('server'),
        'tool': item.get('tool'), 'argument_names': sorted(args),
        'timeout_seconds': args.get('timeout_seconds'), 'bindings': checks,
        'actual_call_item_sha256': sha(json.dumps(item, sort_keys=True,
            ensure_ascii=False, separators=(',', ':')).encode('utf-8'))})
assert found, 'No actual service call yet.'
assert all(x['exact_packet_match'] for x in found[-1]['bindings'].values())
out = {'schema': 'c097-actual-mcp-argument-binding-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'packet': 'topology_T002/evidence/submission02_shifted',
    'calls': found, 'private_event_stream': 'LOCAL_ONLY',
    'model_reasoning_read': False, 'service_verdict_inferred': False}
destination = A / 'runtime/ACTUAL_SERVICE_CALL_BINDING.json'
assert not destination.exists(), 'Preserve the first actual-call audit.'
destination.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n',
    encoding='utf-8', newline='\n')
print(json.dumps(out, ensure_ascii=False, indent=2))
