"""Verify archived bytes and actual request/return bindings, not mathematics."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parent
count = 0
for line in (root / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest, relative = line.split('  ', 1)
    path = (root / relative).resolve()
    assert path.is_relative_to(root) and path.is_file(), relative
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest, relative
    count += 1

phase = root / 'phase082'
requests = sorted((p for p in phase.iterdir() if re.fullmatch(r'req[1-9][0-9]*\.json', p.name)), key=lambda p: int(p.stem[3:]))
assert requests, 'No actual submitted request archived'
returns = []
for path in requests:
    ordinal = int(path.stem[3:])
    snapshot = root / f'root_checks/request_snapshots/req{ordinal}'
    request = json.loads(path.read_bytes())
    result_path = phase / f'resp{ordinal}_structured.json'
    result = json.loads(result_path.read_bytes())
    assert request['statement'] == result['statement']
    assert request['statement'].encode() == (phase / f'SUBMITTED_STATEMENT_REQ{ordinal}.md').read_bytes() == (snapshot / 'SUBMITTED_STATEMENT.md').read_bytes()
    assert request['proof'].encode() == (phase / f'SUBMITTED_PROOF_REQ{ordinal}.md').read_bytes() == (snapshot / 'SUBMITTED_PROOF.md').read_bytes()
    assert path.read_bytes() == (snapshot / 'request.json').read_bytes()
    assert result_path.read_bytes() == (snapshot / 'ACTUAL_RETURN.json').read_bytes()
    wrapper_path = phase / f'resp{ordinal}_wrapper.json'
    wrapper = json.loads(wrapper_path.read_bytes())
    assert wrapper_path.read_bytes() == (snapshot / 'ACTUAL_WRAPPER.json').read_bytes()
    blocks = [item['text'] for item in wrapper['content'] if item.get('type') == 'text']
    assert len(blocks) == 1 and json.loads(blocks[0]) == result
    assert blocks[0].encode() == (snapshot / 'ACTUAL_EXPOSED_TEXT.txt').read_bytes()
    exposed = [phase / f'resp{ordinal}_text.txt', phase / f'resp{ordinal}_exposed_text.txt']
    exposed = [file for file in exposed if file.exists()]
    assert exposed and all(file.read_bytes() == blocks[0].encode() for file in exposed)
    report = result.get('verification_report', {})
    returns.append({'request': ordinal, 'service_verdict': result.get('verdict'), 'critical_errors': report.get('critical_errors'), 'gaps': report.get('gaps'), 'mathematical_acceptance_inferred': False})

print(json.dumps({'checksummed_files': count, 'exact_request_return_bindings': len(returns), 'actual_returns': returns, 'mathematical_proof_checker': False, 'server_proof_echo_claimed': False, 'original': 'UNRESOLVED'}, ensure_ascii=False))
