"""Read-only archived-byte verification; no model call or mathematical verdict."""
from pathlib import Path
import hashlib, json

A = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda p: json.loads(p.read_bytes())
count = 0
for line in (A / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest, name = line.split('  ', 1)
    f = (A / name).resolve()
    assert f.is_relative_to(A) and sha(f.read_bytes()) == digest, name
    count += 1

phase = A / 'phase068'
archive_binding = load(A / 'ROOT_ARCHIVE_BINDING.json')
dependencies = load(phase / 'REQUEST_BINDING_PREPARED.json')['dependencies']
dependency_bytes = []
for dep in dependencies:
    raw = (phase / 'dependencies' / (dep['label'] + '.md')).read_bytes()
    assert len(raw) == dep['bytes'] and sha(raw) == dep['sha256']
    dependency_bytes.append((dep['label'], raw))

results = []
for row in archive_binding['bindings']:
    snapshot = A / 'root_checks' / row['snapshot']
    req = load(snapshot / 'request.json')
    statement = req['statement'].encode('utf-8')
    proof = req['proof'].encode('utf-8')
    assert statement == (snapshot / 'SUBMITTED_STATEMENT.md').read_bytes()
    assert proof == (snapshot / 'SUBMITTED_PROOF.md').read_bytes()
    assert sha(statement) == row['statement_sha256'] and sha(proof) == row['proof_sha256']
    returned = (phase / row['actual_return']).read_bytes()
    assert returned == (snapshot / 'ACTUAL_RETURN.json').read_bytes()
    assert sha(returned) == row['actual_return_sha256']
    response = json.loads(returned)
    assert response['statement'] == req['statement'] and response['verdict'] == row['verdict']
    exposed = load(snapshot / 'EXPOSED_NATIVE_TEXT_BINDING.json')
    wrapper = load(phase / exposed['actual_wrapper_file'])
    texts = [b['text'] for b in wrapper['content'] if b['type'] == 'text']
    assert len(texts) == 1 and json.loads(texts[0]) == wrapper['structuredContent'] == response
    assert texts[0].encode('utf-8') == (snapshot / 'WRAPPER_TEXTBLOCK0_EXACT.txt').read_bytes()
    for label, raw in dependency_bytes:
        marker = ('\n\n# COMPLETE CARRYING DEPENDENCY ' + label + '\n\n').encode()
        assert marker + raw in proof, ('Complete embedded dependency missing', label)
    if row['native_request'] == 'req2.json':
        prepared = load(phase / 'REQUEST_BINDING_REQ2_PREPARED.json')
        labels = {'SUBMITTED_STATEMENT.md': 'COMPLETE FIRST STATEMENT',
                  'SUBMITTED_PROOF.md': 'COMPLETE FIRST PROOF INCLUDING C033 AND F040'}
        for dep in prepared['dependencies']:
            raw = (phase / dep['source']).read_bytes()
            assert len(raw) == dep['bytes'] and sha(raw) == dep['sha256']
            marker = ('\n\n# ' + labels[dep['source']] + ' — EXACT CARRYING TEXT\n\n').encode()
            assert marker + raw in proof, ('Missing exact recursive dependency', dep['source'])
    report = response['verification_report']
    results.append({'request': row['native_request'], 'actual_verdict': response['verdict'],
                    'errors': len(report['critical_errors']), 'gaps': len(report['gaps'])})

for row in archive_binding['prepared_never_dispatched']:
    snapshot = A / 'root_checks' / row['snapshot']
    req = load(snapshot / 'request.json')
    assert sha(req['statement'].encode()) == row['statement_sha256']
    assert sha(req['proof'].encode()) == row['proof_sha256']
    assert not (snapshot / 'ACTUAL_RETURN.json').exists()

print(json.dumps({'archive_files_checked': count, 'bound_returns': results,
    'complete_exact_dependencies_verified': [name for name, _ in dependency_bytes],
    'prepared_never_dispatched': len(archive_binding['prepared_never_dispatched']),
    'read_only': True, 'mathematical_verification_rerun': False, 'original': 'UNRESOLVED'}, indent=2))
