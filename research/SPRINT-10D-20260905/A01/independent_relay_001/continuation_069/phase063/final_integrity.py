from pathlib import Path
import datetime, hashlib, json, sys

P = Path(__file__).resolve().parent
check_only = '--check' in sys.argv
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda name: json.loads((P / name).read_text(encoding='utf8'))
expected = {
    1: ('2f527ff9b73632ad430b0608d61140e27ec438cfa5dffe9e49b4e581114fe04d',
        'f8859771bff3d739e812d8c50b1e7d5979ba93ccf02c84b18f3fe83e94271f0f'),
    2: ('0e3be06d32d4742802d870482bc95fc70ef2e1f1fb7201aef3aa2fdad7c288e7',
        '7d9afb9c39adcde6f5728679143fba27888079103c21b6e5f1f465314ef97dae')
}
reviews = []
for n in [1, 2]:
    suffix = '' if n == 1 else '_REQ2'
    s = (P / f'SUBMITTED_STATEMENT{suffix}.md').read_bytes()
    p = (P / f'SUBMITTED_PROOF{suffix}.md').read_bytes()
    assert (sha(s), sha(p)) == expected[n]
    assert s == (P / ('S.md' if n == 1 else 'S2.md')).read_bytes()
    assert p == (P / ('P.md' if n == 1 else 'P2.md')).read_bytes()
    req = load(f'req{n}.json')
    assert req['statement'].encode('utf8') == s
    assert req['proof'].encode('utf8') == p
    wrapper = load(f'resp{n}_wrapper.json')
    texts = [x['text'] for x in wrapper['content'] if x.get('type') == 'text']
    assert len(texts) == 1
    raw = texts[0].encode('utf8')
    response = json.loads(raw)
    assert response == wrapper['structuredContent'] == load(f'resp{n}_structured.json')
    assert response['statement'].encode('utf8') == s
    assert (P / f'resp{n}_text.exact_utf8.txt').read_bytes() == raw
    assert (P / f'resp{n}_text.exact.txt').read_bytes() == raw + b'\n'
    assert response['verdict'] == 'correct'
    report = response['verification_report']
    assert report['critical_errors'] == [] and report['gaps'] == []
    binding = load(f'RESPONSE_BINDING_REQ{n}.json')
    assert binding['statement_sha256'] == sha(s)
    assert binding['proof_sha256'] == sha(p)
    assert binding['exact_exposed_text_sha256'] == sha(raw)
    for name in [f'CALL_RECORD_REQ{n}.json', f'COMPLETION_REQ{n}.json', f'ACCEPT_REQ{n}.md']:
        assert (P / name).is_file() and (P / name).stat().st_size > 0
    reviews.append({'request': n, 'statement_sha256': sha(s), 'proof_sha256': sha(p),
                    'statement_bytes': len(s), 'proof_bytes': len(p),
                    'exact_exposed_text_sha256': sha(raw), 'exact_exposed_text_bytes': len(raw),
                    'verdict': 'correct', 'critical_errors': 0, 'gaps': 0,
                    'request_return_binding': True, 'patch_variant_extra_LF': True})

source = (P.parent / 'phase_062' / 'continuation_003' / 'SUBMITTED_PROOF.md').read_bytes()
source_hash = '8648f2b092f1805954a479e24a0ebd4bb771f8d59d70ab537bfa4d5524faa2b1'
assert sha(source) == source_hash
def take(start, end=None):
    a = source.index(start.encode('utf8'))
    b = source.index(end.encode('utf8'), a) if end else len(source)
    return source[a:b]

sections = {
  1: [
    take('## 1. Domains, actual mass, and the two adjoints', '## 3. Nonproportional complete far fields'),
    take('## 5. Exact positive-radius mass correction and admissibility', '## 6. Local finite-component control'),
    take('## 2. Complete small-ball solve and uniform remote remainder', '## 4. Optimization topology'),
    take('# F. Complete outgoing and variational foundation')],
  2: [
    take('# F. Complete outgoing and variational foundation'),
    take('## 1. Direct exterior facts and rough dual fields', '## 2. Local Dirichlet-to-Neumann kernel'),
    take('## 3. Smooth physical normal graphs and complete first/second response', '## 4. Exact real adjoint and the fixed-plane phase facts')]
}
dependency_checks = []
for n in [1, 2]:
    dep = load('DEPENDENCY_BINDING.json' if n == 1 else 'DEPENDENCY_BINDING_REQ2.json')
    proof = (P / ('SUBMITTED_PROOF.md' if n == 1 else 'SUBMITTED_PROOF_REQ2.md')).read_bytes()
    assert len(dep) == len(sections[n])
    for b, record in zip(sections[n], dep):
        assert sha(b) == record['sha256'] and len(b) == record['bytes']
        assert record['source_sha256'] == source_hash
        assert b in proof
        dependency_checks.append({'request': n, 'bytes': len(b), 'sha256': sha(b), 'exact_contiguous_source_and_submission': True})

state = load('STATE_DELTA.json')
progress = load('PROGRESS.json')
assert progress == state
assert state['pending_requests'] == 0 and state['in_flight_verifications'] == []
assert state['fresh_dispatched_this_stage'] == state['fresh_completed_this_stage'] == 2
assert state['terminal_verdict'] == 'CHECKPOINT' and not state['original_solved']
assert state['original_status'] == 'UNRESOLVED'
required = ['RESULT.md', 'RESUME.md', 'ACCEPT.md', 'REJECTION.md', 'FAIL.md',
            'ATTACK.md', 'REPRO.md', 'CONTRIBUTION_MAP.md', 'DEPENDENCY_GRAPH.mmd',
            'POST_LOCAL_DECISION.md', 'DATA_SPECIFIC_FOLLOWTHROUGH.md', 'ERRATA.md']
for name in required:
    assert (P / name).is_file() and (P / name).stat().st_size > 0

now = datetime.datetime.now(datetime.timezone.utc).isoformat()
report = {'utc': now, 'status': 'all_checks_passed', 'phase': '063',
          'original': 'UNRESOLVED', 'terminal_verdict': 'CHECKPOINT',
          'stage_dispatched': 2, 'stage_completed': 2, 'pending': 0,
          'actual_fresh_bindings': reviews, 'complete_dependency_excerpts': dependency_checks,
          'predecessor_source_sha256_unchanged': source_hash,
          'required_outputs_present': required,
          'evidence_scope': 'File/string/object identity and saved completion evidence; not an independent mathematical proof audit.',
          'no_private_transcript_or_raw_http_claim': True,
          'author_followthrough_outside_fresh_scope': True,
          'backend_identity': 'UNVERIFIED'}
manifest = P / 'CHECKSUMS.sha256'
if check_only:
    entries = manifest.read_text(encoding='utf8').splitlines()
    names = set()
    for line in entries:
        digest, name = line.split('  ', 1)
        names.add(name)
        assert sha((P / name).read_bytes()) == digest, name
    actual = {x.relative_to(P).as_posix() for x in P.rglob('*') if x.is_file() and x != manifest}
    assert names == actual, {'missing': list(actual - names), 'extra': list(names - actual)}
    print(json.dumps({'utc': now, 'read_only_check': 'passed', 'files_bound': len(entries),
                      'manifest_sha256': sha(manifest.read_bytes()), 'pending': 0}))
else:
    assert not manifest.exists() and not (P / 'FINAL_CHECK.json').exists(), 'Already finalized; use --check'
    (P / 'FINAL_CHECK.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf8')
    files = sorted([x for x in P.rglob('*') if x.is_file() and x != manifest],
                   key=lambda x: x.relative_to(P).as_posix())
    lines = [sha(x.read_bytes()) + '  ' + x.relative_to(P).as_posix() for x in files]
    manifest.write_bytes(('\n'.join(lines) + '\n').encode('utf8'))
    print(json.dumps({'utc': now, 'status': 'finalized', 'files_bound': len(lines),
                      'total_bytes_excluding_manifest': sum(x.stat().st_size for x in files),
                      'manifest_sha256': sha(manifest.read_bytes()), 'pending': 0}))
