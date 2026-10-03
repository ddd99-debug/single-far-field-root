"""Apply the existing exact private-curation boundary to this completed stage.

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
sources = list(P.rglob('LOCAL_ONLY_ARTIFACTS.json'))
assert len(sources) <= 1
if sources:
    source = sources[0]
    raw = source.read_bytes()
    inventory = json.loads(raw)
    inventory_basis = 'Exact actual native LOCAL_ONLY inventory'
else:
    # T010 actually sealed a prose scope plus all-file checksums, not the T008
    # JSON inventory. Retain its seal and create root's precise metadata boundary.
    source = P / 'LOCAL_ONLY_AND_ARCHIVE_SCOPE.md'
    raw = source.read_bytes()
    ready = json.loads((P / 'FINAL_READY.json').read_bytes())
    checksums = P / ready['checksums_path']
    assert hashlib.sha256(checksums.read_bytes()).hexdigest() == ready['checksums_sha256']
    for line in checksums.read_text(encoding='utf-8').splitlines():
        digest, name = line.split('  ', 1)
        target_path = (P / name).resolve()
        assert target_path.is_relative_to(P.resolve())
        assert hashlib.sha256(target_path.read_bytes()).hexdigest() == digest
    patterns = ['reviews/R1/authorized_packet_read_raw.json',
        'reviews/R2/TOOL_LOG_01.json', 'reviews/R2/TOOL_LOG_02.json',
        '*READ_INDEX.json', '*READ_INVENTORY.json', '*.jsonl',
        '*MEMORY*RECEIPTS*.json', 'execution_evidence/MEMORY_INIT_RETURN.json',
        'reviews/R1/memory_freeze_receipt.json', '*NATIVE*RECEIPTS*.json',
        '*PUBLIC_GENERIC*.json', '*SEARCH_REQUESTS*.json', '*WEB_RESPONSE*.json']
    inventory = {'files': []}
    for path in sorted(P.rglob('*')):
        if not path.is_file():
            continue
        name = path.relative_to(P).as_posix()
        if any(fnmatch.fnmatchcase(name.lower(), pattern.lower()) for pattern in patterns):
            data = path.read_bytes()
            inventory['files'].append({'path': name, 'bytes': len(data),
                'sha256': hashlib.sha256(data).hexdigest()})
    inventory_basis = 'Root exact metadata inventory from actual sealed native prose scope, corroborated by the complete native checksums; no native JSON inventory was supplied'
for row in inventory['files']:
    path = (P / row['path']).resolve()
    assert path.is_relative_to(P.resolve())
    data = path.read_bytes()
    assert len(data) == row['bytes'] and hashlib.sha256(data).hexdigest() == row['sha256']
value = {'schema': 'c105-current-native-archive-boundary-v1',
    'observed_utc': datetime.now(timezone.utc).isoformat(),
    'source_inventory': 'topology_T010/' + source.relative_to(P).as_posix(),
    'source_inventory_sha256': hashlib.sha256(raw).hexdigest(),
    'inventory_basis': inventory_basis,
    'native_JSON_inventory_provided': bool(sources),
    'exact_local_only_files': inventory['files'],
    'local_only_patterns': [row['path'] for row in inventory['files']],
    'source_inventory_byte_checks_passed': True,
    'native_sealed_sources_changed': False,
    'additional_generic_filters': 'Existing curator also excludes raw private transcripts/configuration/read corpora and public downloads. Read/memory tool responses remain local with exact hashes; complete proofs, actual mathematical service input/return, independent reports and necessary arithmetic outputs remain exact.',
    'mathematical_verdict_inference': False}
target = A / 'NATIVE_ARCHIVE_BOUNDARY.json'
assert not target.exists()
target.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
receipt = H / 'CURATION_FINAL_ADAPTATION.json'
assert not receipt.exists()
receipt.write_text(json.dumps({'schema': 'c105-final-curation-adaptation-v1',
    'observed_utc': value['observed_utc'],
    'basis': 'Existing additive private archive helper; only continuation_105 adapted.',
    'current_curator_sha256': hashlib.sha256((H / 'curate_stage.py').read_bytes()).hexdigest(),
    'changes': ['Current explicit root document inventory and exact service/report bindings',
        'Actual final native prose LOCAL_ONLY scope and whole-seal hashes; root exact metadata inventory, not an invented native JSON file',
        'Root authored notes/corrections preserved separately from the accepted packet'],
    'native_seal_changed': False, 'new_platform_service_or_model_requests': 0}, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'local_only_entries_verified': len(inventory['files']), 'native_inventory': source.relative_to(P).as_posix(), 'new_native_or_Git_requests': 0}))
