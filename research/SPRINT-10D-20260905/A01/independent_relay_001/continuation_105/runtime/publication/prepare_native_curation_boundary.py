"""Bind this stage's actual LOCAL_ONLY inventory and complete native seal.

Current-layout adaptation of the existing exact additive archive boundary.
No source, configuration, Goal, model, service, Git or remote mutation.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, fnmatch

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T010'
assert json.loads((A / 'runtime/native_execution_001/PROCESS_EXIT.json').read_bytes())['exit_code'] == 0
ready = json.loads((P / 'FINAL_READY.json').read_bytes())
assert ready['safe_to_pause'] is True
source = P / 'LOCAL_ONLY_INVENTORY.json'
raw = source.read_bytes()
assert hashlib.sha256(raw).hexdigest() == ready['local_only_inventory_sha256']
inventory = json.loads(raw)
checked = []
patterns = []
for row in inventory['entries']:
    path = (G / row['path']).resolve()
    assert path.is_relative_to(G.resolve())
    data = path.read_bytes()
    assert len(data) == row['bytes'] and hashlib.sha256(data).hexdigest() == row['sha256']
    checked.append(row)
    if path.is_relative_to(P.resolve()):
        patterns.append(path.relative_to(P).as_posix())
manifest = ready['checksum_manifest']
checksums = P / manifest['path']
assert hashlib.sha256(checksums.read_bytes()).hexdigest() == manifest['sha256']
lines = checksums.read_text(encoding='utf-8').splitlines()
assert len(lines) == manifest['entries']
for line in lines:
    digest, name = line.split('  ', 1)
    path = (P / name).resolve()
    assert path.is_relative_to(P.resolve())
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
integrity = P / ready['integrity']['path']
assert hashlib.sha256(integrity.read_bytes()).hexdigest() == ready['integrity']['sha256']
assert ready['integrity']['mismatches'] == 0
extra_patterns = ['*.jsonl', '*READ*RAW*.json', '*READ*TRANSCRIPT*',
    '*MEMORY*RECEIPTS*.json', '*MEMORY*RETURN*.json',
    '*NATIVE*RECEIPTS*.json', '*PUBLIC_GENERIC*.json',
    '*SEARCH_REQUESTS*.json', '*WEB_RESPONSE*.json']
root_extra = []
for path in sorted(P.rglob('*')):
    if not path.is_file():
        continue
    name = path.relative_to(P).as_posix()
    if name in patterns:
        continue
    if any(fnmatch.fnmatchcase(name.lower(), pattern.lower()) for pattern in extra_patterns):
        data = path.read_bytes()
        root_extra.append({'path': name, 'bytes': len(data),
            'sha256': hashlib.sha256(data).hexdigest()})
        patterns.append(name)
now = datetime.now(timezone.utc).isoformat()
value = {'schema': 'c105-current-native-archive-boundary-v1',
    'observed_utc': now,
    'source_inventory': 'topology_T010/LOCAL_ONLY_INVENTORY.json',
    'source_inventory_sha256': hashlib.sha256(raw).hexdigest(),
    'inventory_basis': 'Exact actual sealed native entries, relative to its generation workspace; all entries byte-checked.',
    'native_JSON_inventory_provided': True,
    'exact_local_only_files': checked,
    'root_additional_raw_metadata_files': root_extra,
    'local_only_patterns': sorted(set(patterns)),
    'source_inventory_byte_checks_passed': True,
    'complete_native_checksum_entries_verified': len(lines),
    'native_sealed_sources_changed': False,
    'additional_generic_filters': 'Current curator also excludes raw private transcripts/configuration, complete public corpora and directories marked LOCAL_ONLY. Complete mathematical statements/proofs/dependencies/reports/service return and necessary arithmetic evidence remain exact.',
    'mathematical_verdict_inference': False}
target = A / 'NATIVE_ARCHIVE_BOUNDARY.json'
assert not target.exists()
target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
receipt = H / 'CURATION_FINAL_ADAPTATION.json'
assert not receipt.exists()
receipt.write_text(json.dumps({
    'schema': 'c105-final-curation-adaptation-v1', 'observed_utc': now,
    'basis': 'Existing exact private boundary adapted to actual LOCAL_ONLY_INVENTORY entries and FINAL_READY checksum_manifest schema.',
    'current_curator_sha256': hashlib.sha256((H / 'curate_stage.py').read_bytes()).hexdigest(),
    'inherited_boundary_helper_sha256': hashlib.sha256((H / 'prepare_native_curation_boundary.inherited_001.py').read_bytes()).hexdigest(),
    'current_boundary_helper_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'changes': ['Actual native inventory and all-file seal validated without editing it',
        'Explicit current root mathematics/read/service scope and correction metadata',
        'Public complete corpus directories remain LOCAL_ONLY; source identifiers/hashes only'],
    'native_seal_changed': False, 'new_platform_service_or_model_requests': 0}, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'native_local_only_entries_verified': len(checked),
    'root_extra_raw_metadata_entries': len(root_extra),
    'whole_native_seal_entries_verified': len(lines),
    'new_native_or_Git_requests': 0}))
