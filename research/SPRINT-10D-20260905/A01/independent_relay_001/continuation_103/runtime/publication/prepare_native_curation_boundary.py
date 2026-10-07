"""Respect the current native LOCAL_ONLY inventory without editing its sealed files."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T008'
source = P / 'evidence/LOCAL_ONLY_ARTIFACTS.json'
raw = source.read_bytes()
inventory = json.loads(raw)
for row in inventory['files']:
    data = (P / row['path']).read_bytes()
    assert len(data) == row['bytes'] and hashlib.sha256(data).hexdigest() == row['sha256']
value = {'schema': 'c103-current-native-archive-boundary-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'source_inventory': 'topology_T008/evidence/LOCAL_ONLY_ARTIFACTS.json',
    'source_inventory_sha256': hashlib.sha256(raw).hexdigest(),
    'local_only_patterns': [row['path'] for row in inventory['files']],
    'source_inventory_byte_checks_passed': True,
    'native_sealed_sources_changed': False,
    'additional_generic_filters': 'Curator also excludes private raw native responses, configuration, read streams, downloaded corpora and oversized/binary sources.',
    'mathematical_verdict_inference': False}
target = A / 'NATIVE_ARCHIVE_BOUNDARY.json'
assert not target.exists()
target.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
receipt = H / 'CURATION_FINAL_ADAPTATION.json'
assert not receipt.exists()
record = {'schema': 'c103-final-curation-adaptation-v1',
    'observed_utc': value['observed_utc'],
    'basis': 'Unchanged continuation_102 private curator, adapted only in continuation_103',
    'current_curator_sha256': hashlib.sha256((H / 'curate_stage.py').read_bytes()).hexdigest(),
    'changes': ['Actual two independent reports and one byte-bound returned service replace old zero-review assertions',
        'Current task-required documents and root mathematics/exact outputs are included',
        'Current native LOCAL_ONLY inventory is authoritative; no nonexistent old boundary filename is assumed'],
    'native_seal_changed': False, 'new_platform_service_or_model_requests': 0}
receipt.write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
print(json.dumps({'local_only_entries_verified': len(inventory['files']),
    'new_native_or_Git_requests': 0, 'native_seal_changed': False}))
