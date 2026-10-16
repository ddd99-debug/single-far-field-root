"""Later export of the actual clear M004 search return, scoped to R002 only."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R / 'native/generation'
binding = json.loads((R / 'ACTIVATION_BINDING.json').read_text(encoding='utf-8'))
dispatch = json.loads((R / 'NATIVE_MAIN_DISPATCH.json').read_text(encoding='utf-8'))
assert Path(binding['actual_resumed_turn_context']['cwd']).resolve() == G.resolve()
sid = binding['RUN_ID']
source = Path(r'C:\Users\dell\.codex\sessions\2026\10\16') / ('rollout-2026-10-16T11-01-49-' + sid + '.jsonl')
label = sys.argv[1] if len(sys.argv) > 1 else 'M004'
assert label in {'M004', 'M013'}
if label == 'M013':
    provenance = json.loads((G / 'runtime/M_nested_native_search_013_VISIBLE_TRANSCRIPTION.json').read_text(encoding='utf-8'))
    requested = provenance['actual_visible_structured_content']['query']
else:
    provenance = json.loads((G / 'runtime/M_LOG_LIFT_SEARCH_PROVENANCE_004.json').read_text(encoding='utf-8'))
    requested = provenance['query']
out = R / 'local_visible_search_returns'
out.mkdir(exist_ok=True)
calls = {}
records = []
with source.open('rb') as stream:
    stream.seek(dispatch['pre_resume_session_offset'])
    for raw in stream:
        try:
            event = json.loads(raw)
        except ValueError:
            continue
        if event.get('type') != 'response_item':
            continue
        payload = event.get('payload', {})
        kind = payload.get('type', '')
        if kind.endswith('_call'):
            calls[payload.get('call_id')] = {'name': payload.get('name'), 'namespace': payload.get('namespace')}
        if not kind.endswith('_call_output'):
            continue
        body = payload.get('output')
        blocks = body if isinstance(body, list) else [{'type': 'text', 'text': body}]
        selected = []
        for block in blocks:
            text = block.get('text') if isinstance(block, dict) else None
            if not isinstance(text, str) or text.startswith('gAAAA'):
                continue
            try:
                parsed = json.loads(text)
            except ValueError:
                continue
            if not isinstance(parsed, dict) or not isinstance(parsed.get('content'), list):
                continue
            for part in parsed['content']:
                if part.get('type') != 'text':
                    continue
                try:
                    inner = json.loads(part.get('text', ''))
                except ValueError:
                    continue
                if isinstance(inner, dict) and inner.get('query') == requested and {'count', 'results', 'endpoint'} <= set(inner):
                    selected.append(block)
                    break
        if not selected:
            continue
        item = {'source_session': sid, 'actual_event_timestamp': event.get('timestamp'),
                'call_id': payload.get('call_id'), 'tool': calls.get(payload.get('call_id')),
                'actual_visible_output_blocks': selected,
                'scope': 'Exact clear search-tool output blocks only; no protected payload, reasoning or earlier R001 content.'}
        data = (json.dumps(item, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
        name = label + '_actual_search_return_' + str(len(records) + 1).zfill(3) + '.json'
        target = out / name
        if target.exists() and target.read_bytes() != data:
            raise RuntimeError('Existing genuine export differs; do not overwrite')
        target.write_bytes(data)
        records.append({'file': name, 'actual_event_timestamp': event.get('timestamp'),
                        'call_id': payload.get('call_id'), 'tool': item['tool'],
                        'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
                        'exact_query_match': True})
index = {'exported_at_utc': datetime.now(timezone.utc).isoformat(), 'source_session': sid,
         'query': requested, 'source_offset': dispatch['pre_resume_session_offset'],
         'meaning': 'Later export of an actual earlier clear tool return, not a contemporaneous save or replay. Original provenance gap note is preserved unchanged.',
         'records': records}
(out / (label + '_INDEX.json')).write_text(json.dumps(index, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(G / ('runtime/RETRO_EXPORT_' + label + '_RECEIPT.json')).write_text(json.dumps(index, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(index, ensure_ascii=False))
