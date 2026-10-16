"""Later export of clear R002 I search returns; no reasoning/protected bodies."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R / 'native/generation'
SID = '01a1434a-b8c6-70b3-91b8-99a179d177d3'
folder = Path(r'C:\Users\dell\.codex\sessions\2026\10\16')
sources = list(folder.glob('*' + SID + '.jsonl'))
assert len(sources) == 1
source = sources[0]
with source.open('rb') as stream:
    meta = json.loads(stream.readline())['payload']
assert meta['id'] == SID and Path(meta['cwd']).resolve() == G.resolve()
assert meta['source']['subagent']['thread_spawn']['parent_thread_id'] == '01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
replay_path = G / 'results/cb2d/CB2D-R001-20261016/lanes/I/logs/search_0001_replay.json'
query = json.loads(replay_path.read_text(encoding='utf-8'))['request']['query']
out = R / 'local_visible_search_returns'
out.mkdir(exist_ok=True)
records = []
calls = {}
with source.open('rb') as stream:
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
                if isinstance(inner, dict) and inner.get('query') == query and {'count', 'results', 'endpoint'} <= set(inner):
                    selected.append(block)
                    break
        if not selected:
            continue
        content = {'source_session': SID, 'actual_event_timestamp': event.get('timestamp'),
                   'call_id': payload.get('call_id'), 'tool': calls.get(payload.get('call_id')),
                   'actual_visible_output_blocks': selected,
                   'selection': 'Exact unmodified clear tool-output text blocks with the exact saved query and theorem-search result schema.'}
        data = (json.dumps(content, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
        name = 'I_actual_search_001_return_' + str(len(records) + 1).zfill(3) + '.json'
        target = out / name
        if target.exists() and target.read_bytes() != data:
            raise RuntimeError('Existing captured return differs')
        target.write_bytes(data)
        records.append({'file': name, 'actual_event_timestamp': event.get('timestamp'),
                        'call_id': payload.get('call_id'), 'tool': content['tool'],
                        'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})
index = {'captured_at_utc': datetime.now(timezone.utc).isoformat(), 'source_session': SID,
         'scope': 'Only clear function/custom tool outputs; no protected body or private reasoning exported.',
         'query_source': str(replay_path.relative_to(G)).replace('\\', '/'),
         'query': query, 'records': records,
         'timing_note': 'This is a later export. Preserve the original contemporaneous-save gap and separately labelled replay. Event timestamps distinguish original and later calls; no prior text is reconstructed.'}
(out / 'I_INDEX.json').write_text(json.dumps(index, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(G / 'runtime/RETRO_EXPORT_I_RECEIPT.json').write_text(json.dumps(index, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(index, ensure_ascii=False))
