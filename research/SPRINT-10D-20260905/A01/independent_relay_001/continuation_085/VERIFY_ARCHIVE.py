"""C085 offline archive integrity/binding checks; not a mathematical verifier.

Adapted from continuation_084/VERIFY_ARCHIVE.py. No network, model, solver,
configuration, Goal or Git operations occur. This checks the curated bytes.
"""
from pathlib import Path
import hashlib
import json

A = Path(__file__).resolve().parent
sha = lambda raw: hashlib.sha256(raw).hexdigest()
read = lambda path: json.loads(path.read_bytes())

listed = set()
for line in (A / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest, rel = line.split('  ', 1)
    path = (A / rel).resolve()
    assert path.is_relative_to(A.resolve()) and rel not in listed, rel
    assert sha(path.read_bytes()) == digest, rel
    listed.add(rel)
actual = {p.relative_to(A).as_posix() for p in A.rglob('*') if p.is_file()}
assert actual == listed | {'CHECKSUMS.sha256'}, 'Unlisted or absent archive file'

manifest = read(A / 'SOURCE_MANIFEST.json')
for row in manifest['copies']:
    raw = (A / row['archive']).read_bytes()
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256'], row['archive']
    assert row['transformation'] == 'none'

equivalents = read(A / 'root_checks/EQUIVALENT_SOURCE_MAP.json')
for row in equivalents['entries']:
    if row['equivalence'] == 'byte_identical':
        raw = (A / row['selected_archive']).read_bytes()
    elif row['equivalence'] == 'core_plus_exact_submitted_tail':
        core = (A / row['core_archive']).read_bytes()
        complete = (A / row['tail_source_archive']).read_bytes()
        raw = core + complete[row['tail_byte_offset']:]
    else:
        raise AssertionError('Unknown equivalent-source representation')
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256'], row['source']

binding = read(A / 'ROOT_ARCHIVE_BINDING.json')
observed = []
for group in ('bindings', 'tool_failures', 'prepared_never_dispatched'):
    for row in binding[group]:
        snap = A / 'root_checks' / row['snapshot']
        req = read(snap / 'request.json')
        statement, proof = req['statement'].encode(), req['proof'].encode()
        assert statement == (snap / 'SUBMITTED_STATEMENT.md').read_bytes()
        assert proof == (snap / 'SUBMITTED_PROOF.md').read_bytes()
        assert sha(statement) == row['statement_sha256']
        assert sha(proof) == row['proof_sha256']
        assert (A / 'phase079' / row['native_request']).read_bytes() == (snap / 'request.json').read_bytes()
        ib = read(snap / 'INPUT_BINDING.json')
        for kind, raw in [('statement', statement), ('proof', proof)]:
            assert any((A / 'phase079' / name).is_file() and
                       (A / 'phase079' / name).read_bytes() == raw
                       for name in ib['exact_native_original_matches'][kind])
        if group == 'prepared_never_dispatched':
            assert not (snap / 'ACTUAL_RETURN.json').exists()
            continue
        response_bytes = (A / 'phase079' / row['actual_return']).read_bytes()
        assert response_bytes == (snap / 'ACTUAL_RETURN.json').read_bytes()
        assert sha(response_bytes) == row['actual_return_sha256']
        response = json.loads(response_bytes)
        if group == 'bindings':
            assert response['statement'] == req['statement']
            assert response['verdict'] == row['verdict']
            if response['verdict'] == 'correct':
                report = response.get('verification_report', {})
                assert not report.get('critical_errors') and not report.get('gaps')
        exposed_path = snap / 'EXPOSED_NATIVE_TEXT_BINDING.json'
        if exposed_path.is_file():
            exposed = read(exposed_path)
            wrapper = read(A / 'phase079' / exposed['actual_wrapper_file'])
            texts = [x['text'] for x in wrapper.get('content', []) if x.get('type') == 'text']
            assert len(texts) == 1 and json.loads(texts[0]) == response
            if wrapper.get('structuredContent') is not None:
                assert wrapper['structuredContent'] == response
            assert texts[0].encode() == (snap / exposed['exact_exposed_textblock_file']).read_bytes()
        observed.append({'request': row['native_request'], 'classification': row['classification'],
                         'verdict': row.get('verdict')})

execution = read(A / 'EXECUTION_RECEIPT.json')
assert execution['actual_completed_fresh_requests'] == len(binding['bindings'])
assert execution['actual_tool_failures'] == len(binding['tool_failures'])
assert execution['original'] == binding['original'] == 'UNRESOLVED'
assert all(t['exit_code'] == 0 for t in execution['native_executions'])
state = execution['native_thread_observation']
assert state['running'] == state['queued'] == state['unknown'] == 0
assert all(t['state'] in {'completed', 'failed', 'cancelled', 'closed'} for t in state['observed_children'])
print(json.dumps({'integrity_checks': len(listed), 'actual_bound_returns': observed,
                  'original': 'UNRESOLVED',
                  'meaning': 'Exact archive bytes and input/return associations only; not a new mathematical verdict'}, indent=2))
