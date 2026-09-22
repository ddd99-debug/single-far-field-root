"""Offline byte/binding checks only; never a mathematical verifier or Goal completion."""
from pathlib import Path
import hashlib, json

A = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
read = lambda p: json.loads(p.read_bytes())
checked = 0
for line in (A / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest, rel = line.split('  ', 1)
    f = (A / rel).resolve()
    assert f.is_relative_to(A.resolve()), rel
    assert sha(f.read_bytes()) == digest, rel
    checked += 1

manifest = read(A / 'SOURCE_MANIFEST.json')
for row in manifest['copies']:
    raw = (A / row['archive']).read_bytes()
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256'], row['archive']

binding = read(A / 'ROOT_ARCHIVE_BINDING.json')
observed = []
for row in binding['bindings']:
    snap = A / 'root_checks' / row['snapshot']
    req = read(snap / 'request.json')
    s, p = req['statement'].encode(), req['proof'].encode()
    assert s == (snap / 'SUBMITTED_STATEMENT.md').read_bytes()
    assert p == (snap / 'SUBMITTED_PROOF.md').read_bytes()
    assert sha(s) == row['statement_sha256'] and sha(p) == row['proof_sha256']
    assert (A / 'phase072' / row['native_request']).read_bytes() == (snap / 'request.json').read_bytes()
    ib = read(snap / 'INPUT_BINDING.json')
    for kind, raw in [('statement', s), ('proof', p)]:
        assert any((A / 'phase072' / name).read_bytes() == raw
                   for name in ib['exact_native_original_matches'][kind]
                   if (A / 'phase072' / name).is_file())
    response_bytes = (A / 'phase072' / row['actual_return']).read_bytes()
    assert response_bytes == (snap / 'ACTUAL_RETURN.json').read_bytes()
    assert sha(response_bytes) == row['actual_return_sha256']
    response = json.loads(response_bytes)
    assert response['statement'] == req['statement'] and response['verdict'] == row['verdict']
    exposed = read(snap / 'EXPOSED_NATIVE_TEXT_BINDING.json')
    wrapper = read(A / 'phase072' / exposed['actual_wrapper_file'])
    texts = [x['text'] for x in wrapper['content'] if x.get('type') == 'text']
    assert len(texts) == 1 and json.loads(texts[0]) == response == wrapper['structuredContent']
    assert texts[0].encode() == (snap / exposed['exact_exposed_textblock_file']).read_bytes()
    assert not wrapper.get('isError', False)
    dispatch = read(snap / 'DISPATCH_OBSERVATION.json')
    assert dispatch['request_sha256'] == sha((snap / 'request.json').read_bytes())
    assert dispatch['statement_sha256'] == sha(s) and dispatch['proof_sha256'] == sha(p)
    if response['verdict'] == 'correct':
        assert not response['verification_report']['critical_errors']
        assert not response['verification_report']['gaps']
    observed.append({'request': row['native_request'], 'actual_verdict': row['verdict']})

execution = read(A / 'EXECUTION_RECEIPT.json')
q1 = read(A / 'phase072' / 'req1.json')
q2 = read(A / 'phase072' / 'req2.json')
assert q1['statement'] in q2['proof'] and q1['proof'] in q2['proof']
dep = read(A / 'ROOT_DEPENDENCY_BINDING.json')
assert dep['req1_statement_sha256'] == sha(q1['statement'].encode())
assert dep['req1_proof_sha256'] == sha(q1['proof'].encode())
assert dep['req2_proof_sha256'] == sha(q2['proof'].encode())
assert execution['native_fresh_requests_this_stage'] == len(observed)
assert execution['original'] == binding['original'] == 'UNRESOLVED'
assert all(x['exit_code'] == 0 for x in execution['native_executions'])
print(json.dumps({'integrity_checks': checked, 'actual_bound_returns': observed,
                  'original': 'UNRESOLVED',
                  'meaning': 'Archive bytes and exposed input/return associations only; not a new mathematical verdict'}, indent=2))
