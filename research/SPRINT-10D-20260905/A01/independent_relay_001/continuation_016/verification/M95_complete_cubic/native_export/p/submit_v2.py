from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, urllib.request, sys
sys.stdout.reconfigure(encoding='utf-8')
relay = Path(__file__).resolve().parent.parent
c = relay / 'continuation_016'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
read = lambda p: p.read_text(encoding='utf-8-sig')
spec = json.loads(read(Path(sys.argv[1])))
src = relay / spec['author_source']
assert sha(src) == spec['author_source_sha256']
statement_path = relay / spec['statement_source']
assert sha(statement_path) == spec['statement_source_sha256']
statement = read(statement_path)
proof = read(src)
bindings = []
for item in spec.get('append_complete_files', []):
    p = relay / item['path']
    assert sha(p) == item['sha256']
    bindings.append(item)
    proof += '\n\n# Complete accompanying file: ' + p.name + '\n\n```' + ('python' if p.suffix == '.py' else 'text') + '\n' + read(p) + '\n```\n'
proof += '\n\n# Fresh complete verification boundary\n\n' + spec['fresh_scope'] + '\n'
assert spec['candidate'] == 'M95_complete_cubic_v2'
out = relay / '.runtime' / 'c016_m95_transport_v2'
assert not out.exists(), 'Never duplicate an uncertain or completed native request'
out.mkdir(parents=True)
request = {'statement': statement, 'proof': proof}
for key in request:
    (out / (key + '.md')).write_text(request[key], encoding='utf-8')
(out / 'request.json').write_text(json.dumps(request, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
stamp = lambda: datetime.now(timezone.utc).isoformat()
state = {'started_at_utc': stamp(), 'state': 'RUNNING', 'endpoint': 'http://127.0.0.1:8093/verify', 'model': 'gpt-6-astra', 'reasoning_effort': 'ultra', 'request_sha256': sha(out / 'request.json'), 'author_source': spec['author_source'], 'author_source_sha256': sha(src), 'statement_source': spec['statement_source'], 'statement_source_sha256': sha(statement_path), 'appended_files': bindings, 'original_goal_completed': False}
(out / 'TRANSPORT.json').write_text(json.dumps(state, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'candidate': out.name, 'state': 'RUNNING', 'started_at_utc': state['started_at_utc'], 'request_sha256': state['request_sha256']}), flush=True)
try:
    req = urllib.request.Request(state['endpoint'], data=json.dumps(request, ensure_ascii=False).encode(), headers={'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=3600) as response:
        raw = response.read()
    (out / 'response.raw.json').write_bytes(raw)
    result = json.loads(raw)
    state.update(state='FINISHED', finished_at_utc=stamp(), response_sha256=hashlib.sha256(raw).hexdigest())
    print(json.dumps({'candidate': out.name, 'verdict': result.get('verdict'), 'critical_errors': len(result['verification_report']['critical_errors']), 'gaps': len(result['verification_report']['gaps'])}), flush=True)
except Exception as exc:
    state.update(state='TRANSPORT_UNCERTAIN', observed_at_utc=stamp(), error_type=type(exc).__name__, error=str(exc))
    raise
finally:
    (out / 'TRANSPORT.json').write_text(json.dumps(state, indent=2) + '\n', encoding='utf-8')
