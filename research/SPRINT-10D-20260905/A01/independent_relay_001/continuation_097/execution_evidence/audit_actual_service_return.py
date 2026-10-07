"""Bind the archived mathematical return to the actual completed MCP item."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
E = A / 'runtime/native_execution_001'
P = A / 'native/generation/results/c018_topology/T002'
LEAD = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'

def encoded(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':')).encode('utf-8')

def sha(data):
    return hashlib.sha256(data).hexdigest()

archive_path = P / 'evidence/verifier01/ACTUAL_RETURN.json'
archive_bytes = archive_path.read_bytes()
archive = json.loads(archive_bytes)
returns = []
for line in (E / 'native_events.jsonl').open(encoding='utf-8'):
    event = json.loads(line)
    value = event['event']
    params = value.get('params', {})
    item = params.get('item', {})
    if (value.get('method') != 'item/completed' or
        params.get('threadId') != LEAD or
        item.get('type') != 'mcpToolCall' or
        item.get('tool') != 'verify_proof_service'):
        continue
    assert item['status'] == 'completed' and item.get('error') is None
    result = item['result']
    assert result['content'] == archive['content']
    assert result['structuredContent'] == archive['structuredContent']
    payload = result['structuredContent']
    assert payload['statement'].encode('utf-8') == (
        P / 'evidence/submission02_shifted/STATEMENT.md').read_bytes()
    assert payload['verdict'] == 'correct'
    assert not payload['verification_report']['critical_errors']
    assert not payload['verification_report']['gaps']
    returns.append({'returned_utc': event['observed_utc'],
        'native_thread': LEAD, 'native_turn': params.get('turnId'),
        'item_id': item['id'], 'status': item['status'], 'error': item.get('error'),
        'native_result_keys': sorted(result),
        'archived_content_and_structuredContent_exact': True,
        'canonical_mathematical_payload_sha256': sha(encoded(payload)),
        'complete_native_item_sha256': sha(encoded(item)),
        'verdict': payload['verdict'], 'critical_error_count': 0, 'gap_count': 0})
assert len(returns) == 1, 'Do not assume a later service object has this binding.'
assert archive.get('isError') is False
out = {'schema': 'c097-actual-mcp-return-binding-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'calls_returned': returns, 'archived_return_bytes': len(archive_bytes),
    'archived_return_sha256': sha(archive_bytes),
    'normalization': 'Archived content and structuredContent exactly match the actual '
        'MCP result. Its explicit isError=false agrees with completed status and '
        'null error. Native _meta remains local and hash-bound, not published.',
    'private_event_stream': 'LOCAL_ONLY', 'model_reasoning_read': False,
    'formalization': 'NOT_FORMALIZED',
    'general_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'}}
destination = A / 'runtime/ACTUAL_SERVICE_RETURN_BINDING.json'
assert not destination.exists(), 'Preserve the first actual-return audit.'
destination.write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n',
    encoding='utf-8', newline='\n')
print(json.dumps(out, ensure_ascii=False, indent=2))
