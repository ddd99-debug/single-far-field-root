"""Current C112 byte guards, adapted from the existing C111 file audit.

No model/service/mathematical computation, Goal, Git, configuration or DB write.
Writes only a new C112 receipt. Reading/hashing is not mathematical acceptance.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
G = A.parent / 'continuation_097/native/generation'
P = G / 'results/c018_topology/T017'
Q = P / 'audit001'
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda f: json.loads(f.read_bytes())

def audit(rows, base=None, path_key='path'):
    failures = []
    for row in rows:
        f = base / row[path_key] if base else Path(row[path_key])
        if not f.is_file():
            failures.append({'path': str(f), 'kind': 'MISSING'})
            continue
        raw = f.read_bytes()
        if len(raw) != row['bytes'] or sha(raw) != row['sha256']:
            failures.append({'path': str(f), 'kind': 'CHANGED'})
    return {'files': len(rows), 'all_unchanged': not failures, 'differences': failures}

old = audit(load(A / 'runtime/OLD_NATIVE_BOUNDARY_HASHES.json')['files'], G)
configs = audit(load(A / 'runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json'))
inputs = audit(load(A / 'INPUT_MANIFEST.json')['entries'], G, 'staged_path')
ready = load(P / 'FINAL_READY.json')
assert sha((P / 'CHECKSUMS.sha256').read_bytes()) == ready['bindings']['CHECKSUMS.sha256']
sealed = []
for line in (P / 'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest, rel = line.split('  ', 1)
    f = P / rel
    assert f.resolve().is_relative_to(P.resolve())
    assert not f.resolve().is_relative_to(Q.resolve())
    assert sha(f.read_bytes()) == digest, rel
    sealed.append({'path': rel, 'bytes': f.stat().st_size, 'sha256': digest})
assert len(sealed) == ready['artifact_files_checked'] == 84
for name, digest in ready['bindings'].items():
    assert sha((P / name).read_bytes()) == digest, name

packet = Q / 'packet001'
binding = load(packet / 'PACKET_BINDING.json')
assert audit(binding['packet_files'], packet)['all_unchanged']
sources = load(packet / 'SOURCE_BINDINGS.json')['sources']
assert len(sources) == binding['source_count'] == 23
assert audit(sources, G)['all_unchanged']

reviews = {}
for role in ('R1', 'R2'):
    home = Q / 'reviewers' / role
    freeze_path = home / 'FIRST_REPORT_BINDING.json'
    freeze = load(freeze_path)
    rows = freeze.get('artifacts', freeze.get('files'))
    assert rows and audit(rows, home)['all_unchanged'], role
    assert freeze['packet_binding_sha256'] == sha((packet / 'PACKET_BINDING.json').read_bytes())
    assert (home / 'FIRST_REPORT_BINDING.sha256').read_text().split()[0] == sha(freeze_path.read_bytes())
    read_registry = load(home / 'READ_BINDINGS.json')
    original_rows = read_registry.get('records') or (read_registry['primary_packet_files'] + read_registry['sources'])
    assert audit(original_rows, G)['all_unchanged'], role
    # Copy the actual reviewer schema verbatim; no later substantive review is
    # represented by the presence of an artifact or a hash.
    report = home / 'FIRST_REPORT.md'
    digest = sha(report.read_bytes())
    def hash_values(obj):
        if isinstance(obj, dict):
            for value in obj.values(): yield from hash_values(value)
        elif isinstance(obj, list):
            for value in obj: yield from hash_values(value)
        elif isinstance(obj, str): yield obj
    assert digest in set(hash_values(freeze)), role
    reviews[role] = {'first_report_sha256': digest,
                     'freeze_sha256': sha(freeze_path.read_bytes()),
                     'report_digest_present_in_actual_freeze': True,
                     'all_frozen_artifacts_unchanged': True,
                     'all_recorded_source_hashes_unchanged': True,
                     'actual_freeze_record': freeze}

for item in (old, configs, inputs):
    assert item['all_unchanged'], item
record = {'schema': 'c112-root-file-boundary-check-v1',
          'observed_utc': datetime.now(timezone.utc).isoformat(),
          'old_native_material': old, 'configuration_hashes_only': configs,
          'input_bindings': inputs, 'author_seal_entries': sealed,
          'author_seal_ready_sha256': sha((P / 'FINAL_READY.json').read_bytes()),
          'audit_packet_binding_sha256': sha((packet / 'PACKET_BINDING.json').read_bytes()),
          'audit_source_count': len(sources), 'review_bindings': reviews,
          'new_model_requests_or_configuration_changes': False,
          'semantic_scope_is_separate': 'ROOT_READ_SCOPE.md'}
out = A / 'runtime/FINAL_BOUNDARY_CHECK.json'
assert not out.exists(), str(out)
out.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'old_native_files': old['files'], 'old_native_unchanged': True,
                  'configuration_files': configs['files'], 'input_files': inputs['files'],
                  'author_seal_entries': len(sealed), 'audit_sources': len(sources),
                  'review_report_bindings': len(reviews)}))
