"""Submit a frozen C138 packet once through the installed native verifier API."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, urllib.request, urllib.error

ROOT = Path(__file__).resolve().parents[1]
MATH = ROOT / 'native/generation/results/c138'
OUT = MATH / 'review_001'
FILES = ('STATEMENT_PACKET_001.md', 'PROOF_PACKET_001.md', 'DEPENDENCIES_PACKET_001.md')
now = lambda: datetime.now(timezone.utc).isoformat()
sha = lambda b: hashlib.sha256(b).hexdigest()

def save(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def main():
    assert datetime.now(timezone.utc) < datetime.fromisoformat('2026-10-15T07:42:35.0712709+00:00'), 'No new verifier within final 70 minutes'
    assert (MATH / 'REVIEW_READY_001.json').is_file(), 'No author-ready frozen packet'
    ready = json.loads((MATH / 'REVIEW_READY_001.json').read_bytes())
    expected = {Path(row['path']).name: row for row in ready['files']}
    slot=json.loads((MATH/'COORDINATOR_VERIFIER_SLOT_BINDING.json').read_bytes())
    assert slot['helper_terminal_confirmed'] is True and slot['native_verifiers_inflight_before'] == 0
    assert slot['roles_during_review'] == ['outer coordinator','native author','native verifier']
    OUT.mkdir(exist_ok=False)
    bindings = []
    texts = {}
    for name in FILES:
        p = MATH / name
        raw = p.read_bytes()
        assert p.read_bytes() == raw
        assert len(raw) == expected[name]['bytes'] and sha(raw) == expected[name]['sha256'], 'Author freeze binding mismatch'
        texts[name] = raw.decode('utf-8-sig')
        (OUT / name).write_bytes(raw)
        bindings.append({'file': name, 'bytes': len(raw), 'sha256': sha(raw)})
    request = {
        'statement': texts[FILES[0]],
        'proof': texts[FILES[1]] + '\n\n# Exact submitted dependency boundary\n\n' + texts[FILES[2]] + '\n\n# Reviewer execution boundary (not a mathematical assumption)\nExactly one independent native verifier context is authorized. Do not launch helper models, nested verification, Horizon, Goals or automations. Do not modify source packets, protected files or canonical. Check only the precise submitted mathematical scope and do not promote it to unrestricted T_sph, N or CB.\n',
    }
    body = json.dumps(request, ensure_ascii=False).encode('utf-8')
    (OUT / 'REQUEST.json').write_bytes(body)
    save('REQUEST_BINDING.json', {'at': now(), 'endpoint': 'http://127.0.0.1:8092/verify',
        'method': 'POST', 'attempt': 1, 'no_automatic_retry': True,
        'request_bytes': len(body), 'request_sha256': sha(body), 'files': bindings,
        'independent_native_context': True, 'not_blind_discovery': True,
        'requested_model_from_installed_service': 'gpt-6-astra',
        'requested_reasoning_effort_from_installed_service': 'ultra',
        'backend_identity': 'UNKNOWN', 'author_acceptance_not_inherited': True})
    req = urllib.request.Request('http://127.0.0.1:8092/verify', data=body,
        headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req) as response:
            raw = response.read()
            status = response.status
        (OUT / 'ACTUAL_RESPONSE.json').write_bytes(raw)
        parsed = json.loads(raw)
        save('RESPONSE_BINDING.json', {'at': now(), 'status': status,
            'request_sha256': sha(body), 'response_bytes': len(raw),
            'response_sha256': sha(raw), 'verdict': parsed.get('verdict'),
            'scope': 'Only the exact frozen submitted statement, proof and dependencies; no broader promotion',
            'formalized': False, 'canonical_updated': False})
        print(json.dumps({'state': 'VERIFIER_RETURNED', 'verdict': parsed.get('verdict'),
                          'response_sha256': sha(raw)}), flush=True)
    except Exception as exc:
        raw = exc.read() if isinstance(exc, urllib.error.HTTPError) else b''
        if raw:
            (OUT / 'ACTUAL_ERROR_RESPONSE.json').write_bytes(raw)
        save('TOOL_ERROR_RESPONSE.json', {'at': now(), 'type': type(exc).__name__,
            'message': str(exc), 'http_status': getattr(exc, 'code', None),
            'request_sha256': sha(body), 'response_sha256': sha(raw),
            'mathematical_verdict': 'NONE_FROM_TOOL_ERROR', 'backend_state': 'UNKNOWN',
            'resubmitted': False})
        print(json.dumps({'state': 'TOOL_ERROR', 'type': type(exc).__name__,
                          'mathematical_verdict': 'NONE_FROM_TOOL_ERROR'}), flush=True)
    finally:
        save('FINAL_PACKET_BINDING.json', {'at': now(), 'files': [
            {'file': row['file'], 'original_sha256': row['sha256'],
             'current_sha256': sha((MATH / row['file']).read_bytes()),
             'unchanged': sha((MATH / row['file']).read_bytes()) == row['sha256']}
            for row in bindings]})

if __name__ == '__main__':
    main()
