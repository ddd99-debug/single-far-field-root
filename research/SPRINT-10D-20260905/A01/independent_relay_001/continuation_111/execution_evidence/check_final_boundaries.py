"""Read-only byte binding and history/configuration checks for C111.

No mathematical calculation, model request, configuration, index or DB write.
Hash verification is deliberately separate from semantic reading.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
G = A.parent / 'continuation_097/native/generation'
P = G / 'results/c018_topology/T016'
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda f: json.loads(f.read_bytes())

def audit(rows, root=None):
    bad = []
    for row in rows:
        f = root / row['path'] if root else Path(row['path'])
        if not f.is_file():
            bad.append({'path': str(f), 'kind': 'MISSING'})
            continue
        b = f.read_bytes()
        if len(b) != row['bytes'] or sha(b) != row['sha256']:
            bad.append({'path': str(f), 'kind': 'CHANGED', 'sha256': sha(b)})
    return {'files': len(rows), 'all_unchanged': not bad, 'differences': bad}

old = audit(load(A / 'runtime/OLD_NATIVE_BOUNDARY_HASHES.json')['files'], G)
configs = audit(load(A / 'runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json'))
packet = P / 'packet001'
entries = []
for line in (packet / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest, rel = line.split('  ', 1)
    f = packet / rel
    assert f.resolve().is_relative_to(packet.resolve())
    assert sha(f.read_bytes()) == digest, rel
    entries.append({'path': rel, 'sha256': digest, 'bytes': f.stat().st_size})
bindings = []
for row in load(packet / 'SOURCE_BINDINGS.json'):
    dest = packet / row['copy']
    src = G / row['source']
    b = dest.read_bytes()
    assert len(b) == row['bytes'] and sha(b) == row['sha256'], row['copy']
    if row['kind'] == 'byte_exact':
        assert src.read_bytes() == b, row['source']
    else:
        assert row['kind'] == 'single_path_only_replacement'
        assert b.count(row['to'].encode()) == 1
        original = b.replace(row['to'].encode(), row['from'].encode(), 1)
        assert sha(original) == row['original_sha256'] and original == src.read_bytes()
    bindings.append({'path': row['copy'], 'kind': row['kind'], 'exact': True})

reviews = {}
for role in ('R1', 'R2'):
    home = P / 'reviews' / role
    freeze_path = home / ('FIRST_REPORT_BINDING.json' if role == 'R1' else 'FREEZE.json')
    freeze = load(freeze_path)
    report = home / freeze['report']
    assert sha(report.read_bytes()) == freeze['report_sha256']
    bound = freeze['packet_binding'] if role == 'R2' else {
        'STATEMENT.md': freeze['statement_sha256'],
        'PROOF.md': freeze['proof_sha256'],
        'CHECKSUMS.sha256': freeze['packet_checksums_sha256'],
        'COLLAR_LEMMA.md': freeze['collar_sha256']}
    for name, digest in bound.items():
        assert sha((packet / name).read_bytes()) == digest
    assert freeze.get('pending_requests') == []
    reviews[role] = {'freeze_record': freeze_path.name, 'freeze_sha256': sha(freeze_path.read_bytes()),
                     'report_sha256': sha(report.read_bytes()),
                     'packet_exact': True, 'first_report_immutable': True}

record = {'schema': 'c111-root-file-boundary-check-v1',
          'observed_utc': datetime.now(timezone.utc).isoformat(),
          'old_native_material': old, 'configuration_hashes_only': configs,
          'packet_manifest_sha256': sha((packet / 'CHECKSUMS.sha256').read_bytes()),
          'packet_entries': entries, 'source_bindings': bindings,
          'review_bindings': reviews,
          'model_requests_or_configuration_changes': False,
          'semantic_reading_is_separate': 'ROOT_READ_SCOPE.md'}
out = A / 'runtime/FINAL_BOUNDARY_CHECK.json'
assert not out.exists(), str(out)
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'old_native_files': old['files'], 'old_native_unchanged': old['all_unchanged'],
                  'configuration_files': configs['files'], 'configuration_unchanged': configs['all_unchanged'],
                  'packet_entries': len(entries), 'source_bindings': len(bindings),
                  'review_bindings_exact': True}))
assert old['all_unchanged'] and configs['all_unchanged']
