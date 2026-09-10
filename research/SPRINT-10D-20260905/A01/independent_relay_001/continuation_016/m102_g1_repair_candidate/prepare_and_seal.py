"""One-shot private G1 evidence snapshot, exact finite diagnostic and byte seal.

Does not run an original research script, a model, a verifier or a network call.
All source bytes are read-only. Every created path is beneath this script's folder.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess
import sys

D = Path(__file__).resolve().parent
assert D.name == 'c016_m102_g1_repair_001' and D.parent.name == '.runtime'
B = D.parent.parent
original = B / '.runtime/c016_all_orders_countertest_001'
staged = B / '.runtime/generation/data/relay001/continuation_016_explicit_source.refs/authors/all_orders'
native = B / '.runtime/generation/results/relay001/continuation_016_explicit_source'
failure = B / '.runtime/verification/results/20260910T202711Z_8c6b5b5e8066'
now = lambda: datetime.now(timezone.utc).isoformat()
sha = lambda data: hashlib.sha256(data).hexdigest()

def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode('utf-8')

def put(rel, data):
    target = D / rel
    assert target.resolve().is_relative_to(D)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream:
        stream.write(data)
    assert target.read_bytes() == data, str(target)
    return target

def record(path):
    data = path.read_bytes()
    data.decode('utf-8', errors='strict')
    return {'path': path.relative_to(D).as_posix(), 'bytes': len(data), 'sha256': sha(data)}

expected_names = {
    'STATEMENT.md', 'PROOF.md', 'ADVERSE_CHECKS.md', 'SOURCES_AND_SCOPE.md',
    'READOUT.md', 'EXPLORATION_DRAFT.md', 'SOURCE_BINDINGS.json', 'BYTE_RECEIPT.json',
    'MANIFEST.json', 'CHECKSUMS.sha256', 'seal.py', 'source_refs/previous_countertest.md'
}
for source_dir in (original, staged):
    actual = {p.relative_to(source_dir).as_posix() for p in source_dir.rglob('*') if p.is_file()}
    assert actual == expected_names, (str(source_dir), sorted(actual))
proof_pin = '66bdaae7a875257a69ee860929271c6bb0d9ac0e28ef807f7a9b8abe6cc45309'
assert sha((original / 'PROOF.md').read_bytes()) == proof_pin
assert len((original / 'PROOF.md').read_bytes()) == 18018
bindings = []
all_source_reads = []
for rel in sorted(expected_names):
    p, q = original / rel, staged / rel
    data, staged_data = p.read_bytes(), q.read_bytes()
    data.decode('utf-8', errors='strict')
    assert data == staged_data, rel
    dest = put('original_all_orders/' + rel, data)
    bindings.append({'role': 'complete_original_all_orders', 'original_absolute': str(p),
                     'native_staged_absolute': str(q), 'snapshot': dest.relative_to(D).as_posix(),
                     'bytes': len(data), 'sha256': sha(data), 'three_way_byte_equal': True})
    all_source_reads.extend([(p, data), (q, data)])

# Validate the original package's own checksums against exact copied bytes.
checksum_lines = (original / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines()
original_checks = 0
for line in checksum_lines:
    if not line:
        continue
    digest, rel = line.split('  ', 1)
    assert rel in expected_names
    assert sha((original / rel).read_bytes()) == digest, rel
    assert sha((D / 'original_all_orders' / rel).read_bytes()) == digest, rel
    original_checks += 1

for name in ('PROOF_BOREL.md', 'blueprint.md', 'ADVERSE_CHECKS.md', 'SOURCE_BINDINGS.json'):
    source = native / name
    data = source.read_bytes()
    data.decode('utf-8', errors='strict')
    dest = put('native_context/' + name, data)
    bindings.append({'role': 'unchanged_native_context_not_new_B17_review',
                     'original_absolute': str(source), 'snapshot': dest.relative_to(D).as_posix(),
                     'bytes': len(data), 'sha256': sha(data), 'byte_equal': True})
    all_source_reads.append((source, data))
assert proof_pin in (native / 'SOURCE_BINDINGS.json').read_text(encoding='utf-8')

for name in ('verification.json', 'RESULT.md'):
    source = failure / name
    data = source.read_bytes()
    data.decode('utf-8', errors='strict')
    dest = put('failure_original/' + name, data)
    bindings.append({'role': 'original_failed_M102_evidence_not_mathematical_premise',
                     'original_absolute': str(source), 'snapshot': dest.relative_to(D).as_posix(),
                     'bytes': len(data), 'sha256': sha(data), 'byte_equal': True})
    all_source_reads.append((source, data))
verdict = json.loads((failure / 'verification.json').read_bytes())
assert verdict['verdict'] == 'wrong'
assert verdict['verification_report']['critical_errors'] == []
assert len(verdict['verification_report']['gaps']) == 1

spans = []
targets = [('PROOF_BOREL.md', b'The staged all-orders example is excluded by K1,'),
           ('blueprint.md', b'The staged all-orders example is excluded by K1,'),
           ('ADVERSE_CHECKS.md', b'4. **All-orders counterattack.**')]
for name, prefix in targets:
    data = (native / name).read_bytes()
    offset = 0
    found = []
    for line_no, line in enumerate(data.splitlines(keepends=True), 1):
        if line.startswith(prefix):
            found.append((line_no, offset, line))
        offset += len(line)
    assert len(found) == 1, name
    line_no, begin, span = found[0]
    assert data[begin:begin + len(span)] == span
    destination = put('exact_claim_spans/' + name + '.line.txt', span)
    spans.append({'original_absolute': str(native / name), 'source_bytes': len(data),
                  'source_sha256': sha(data), 'line_start_one_based': line_no,
                  'line_end_one_based': line_no, 'byte_start_zero_based': begin,
                  'byte_end_exclusive': begin + len(span), 'span_bytes': len(span),
                  'span_sha256': sha(span), 'snapshot': destination.relative_to(D).as_posix(),
                  'includes_original_line_ending': True})
put('EXACT_CLAIM_SPANS.json', encode({'format': 'c016-m102-g1-exact-native-spans-v1',
                                   'spans': spans, 'no_source_edits': True}))
put('SOURCE_BINDINGS.json', encode({'format': 'c016-m102-g1-complete-source-binding-v1',
                                  'observed_utc': now(), 'bindings': bindings,
                                  'original_manifest_checks_passed': original_checks,
                                  'source_text_normalization': 'NONE'}))

# New finite diagnostic; this is not an original/native mathematical reproduction.
code = D / 'exact_checks.py'
code_bytes = code.read_bytes()
started = now()
proc = subprocess.run([sys.executable, '-Xutf8', '-B', str(code)], cwd=D,
                      stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
finished = now()
put('exact_checks.stdout.json', proc.stdout)
put('exact_checks.stderr.txt', proc.stderr)
put('EXACT_EXECUTION.json', encode({'started_at_utc': started, 'finished_at_utc': finished,
                                  'argv': [sys.executable, '-Xutf8', '-B', str(code)],
                                  'cwd': str(D), 'exit_code': proc.returncode,
                                  'code_bytes': len(code_bytes), 'code_sha256': sha(code_bytes),
                                  'stdout_bytes': len(proc.stdout), 'stdout_sha256': sha(proc.stdout),
                                  'stderr_bytes': len(proc.stderr), 'stderr_sha256': sha(proc.stderr),
                                  'scope': 'finite exact constants and identities, not an infinite certificate'}))
assert proc.returncode == 0
assert json.loads(proc.stdout)['status'] == 'EXACT_FINITE_CHECKS_ONLY'
assert code.read_bytes() == code_bytes
for source, data in all_source_reads:
    assert source.read_bytes() == data, str(source)

put('READBACK.json', encode({'format': 'c016-m102-g1-private-readback-v1', 'observed_utc': now(),
                           'status': 'AUTHOR_SUPPLEMENT_NOT_FRESH_VERIFIED',
                           'original_M102_verdict_preserved': 'wrong',
                           'original_critical_count': 0, 'original_gap_count': 1,
                           'original_all_orders_files': len(expected_names),
                           'original_and_staged_source_pair_comparisons': len(expected_names),
                           'all_source_read_comparisons': len(all_source_reads),
                           'bound_snapshot_count': len(bindings), 'raw_claim_spans': len(spans),
                           'all_compared_bytes_identical': True,
                           'only_private_destination_written': str(D),
                           'mathematical_assertions_depend_on_full_proofs_not_hashes': True,
                           'new_model_verifier_POST_or_public_actions': False}))
rows = [record(p) for p in sorted(D.rglob('*')) if p.is_file()]
put('MANIFEST.json', encode({'format': 'c016-m102-g1-sealed-author-packet-v1',
                           'status': 'AUTHOR_SUPPLEMENT_NOT_FRESH_VERIFIED', 'files': rows,
                           'excluded_control_files': ['MANIFEST.json', 'CHECKSUMS.sha256', 'SEAL.json']}))
checksum_rows = rows + [record(D / 'MANIFEST.json')]
put('CHECKSUMS.sha256', ''.join(row['sha256'] + '  ' + row['path'] + '\n'
                              for row in checksum_rows).encode('utf-8'))
for row in checksum_rows:
    data = (D / row['path']).read_bytes()
    assert len(data) == row['bytes'] and sha(data) == row['sha256'], row['path']
seal = {'format': 'c016-m102-g1-terminal-private-seal-v1', 'sealed_at_utc': now(),
        'status': 'AUTHOR_SUPPLEMENT_NOT_FRESH_VERIFIED', 'original_failure_unchanged': True,
        'manifest_rows': len(rows), 'proof': record(D / 'PROOF.md'),
        'statement': record(D / 'STATEMENT.md'), 'manifest': record(D / 'MANIFEST.json'),
        'checksums': record(D / 'CHECKSUMS.sha256'), 'bindings': record(D / 'SOURCE_BINDINGS.json'),
        'readback': record(D / 'READBACK.json'), 'source_pairs_verified': len(expected_names),
        'terminal_condition': 'all complete exact source/snapshot/readback comparisons succeeded'}
put('SEAL.json', encode(seal))
print(json.dumps(seal, ensure_ascii=False, indent=2))
