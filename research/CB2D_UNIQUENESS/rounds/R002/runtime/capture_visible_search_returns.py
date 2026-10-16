"""Capture only clear, visible search-tool outputs from the fresh R002 N1.

Never inspect/export reasoning items or decrypt provider-protected payloads.
This is a later export of genuine earlier tool returns, not a replay.
"""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
G = R / 'native/generation'
SID = '01a14349-e0e5-7fa2-95f7-a775aa9b8922'
folder = Path(r'C:\Users\dell\.codex\sessions\2026\10\16')
files = list(folder.glob('*' + SID + '.jsonl'))
assert len(files) == 1
source = files[0]
with source.open('rb') as stream:
    meta = json.loads(stream.readline())['payload']
assert meta['id'] == SID and Path(meta['cwd']).resolve() == G.resolve()
assert meta['source']['subagent']['thread_spawn']['parent_thread_id'] == '01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
out = R / 'local_visible_search_returns'
out.mkdir(exist_ok=True)
calls = {}
records = []
requested = json.loads((G / 'results/cb2d/CB2D-R001-20261016/lanes/N1/search/request_001.json').read_text(encoding='utf-8'))['query']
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
                if isinstance(inner, dict) and inner.get('query') == requested and {'count', 'results', 'endpoint'} <= set(inner):
                    selected.append(block)
                    break
        if not selected:
            continue
        content = {'source_session': SID, 'actual_event_timestamp': event.get('timestamp'),
                   'call_id': payload.get('call_id'), 'tool': calls.get(payload.get('call_id')),
                   'actual_visible_output_blocks': selected,
                   'selection': 'Exact unmodified clear tool-output text blocks containing theorem-search data; wrapper blocks and unrelated outputs are not reconstructed.'}
        data = (json.dumps(content, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
        name = 'N1_actual_search_001_return_' + str(len(records) + 1).zfill(3) + '.json'
        target = out / name
        if target.exists() and target.read_bytes() != data:
            raise RuntimeError('Existing captured return differs')
        target.write_bytes(data)
        records.append({'file': name, 'actual_event_timestamp': event.get('timestamp'),
                        'tool': content['tool'], 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
                        'query_exactly_matches_saved_request_001': True})
index = {'captured_at_utc': datetime.now(timezone.utc).isoformat(), 'source_session': SID,
         'scope': 'Only clear function/custom tool outputs matching theorem-search data; no protected body or private reasoning exported.',
         'records': records,
         'earliest_matching_actual_return': records[0] if records else None,
         'rejected_initial_keyword_candidates': ['N1_search_tool_return_001.json', 'N1_search_tool_return_002.json', 'N1_search_tool_return_003.json'],
         'rejection_reason': 'Initial keyword matching found instruction or memory-return text, not search responses. These rejected local candidates are not search evidence or publication artifacts.'}
(out / 'INDEX.json').write_text(json.dumps(index, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(index, ensure_ascii=False))
