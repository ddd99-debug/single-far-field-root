"""Read old-boundary hashes after safe closeout; never read/export configuration text."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T014'
E = A / 'runtime/native_execution_001'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def load(path):
    return json.loads(path.read_bytes())

assert load(E / 'PROCESS_EXIT.json')['exit_code'] == 0
assert load(E / 'TOPOLOGY_GOAL_FINAL_READBACK.json')['goal']['status'] == 'paused'
old_manifest = A / 'runtime/OLD_NATIVE_BOUNDARY_HASHES.json'
old_rows = load(old_manifest)['files']
config_manifest = A / 'runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json'
config_rows = load(config_manifest)
checked = []
for kind, rows in [('old_native_boundary', old_rows), ('configuration_source', config_rows)]:
    for row in rows:
        path = G / row['path'] if kind == 'old_native_boundary' else Path(row['path'])
        raw = path.read_bytes()
        assert len(raw) == row['bytes'] and sha(raw) == row['sha256'], str(path)
        checked.append({'kind': kind, 'path': row['path'], 'bytes': len(raw),
                        'sha256': sha(raw), 'unchanged': True})
destination = A / 'runtime/POST_ARCHIVE_FROZEN_BOUNDARY_READBACK.json'
assert not destination.exists(), 'Preserve previous audit'
receipt = {'schema': 'c109-frozen-boundary-readback-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'old_manifest_sha256': sha(old_manifest.read_bytes()),
    'configuration_manifest_sha256': sha(config_manifest.read_bytes()),
    'old_files': len(old_rows), 'configuration_sources': len(config_rows),
    'all_exact': True, 'checked': checked,
    'configuration_text_exported': False, 'writes_to_old_sources': 0}
destination.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n',
                       encoding='utf-8', newline='\n')
print(json.dumps({key: value for key, value in receipt.items() if key != 'checked'}))
