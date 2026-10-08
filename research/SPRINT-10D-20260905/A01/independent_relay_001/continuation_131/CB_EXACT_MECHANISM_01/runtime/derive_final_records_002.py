"""Preserve actual pre-write administrative error; derive exact source-key correction."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
B = Path(__file__).resolve().parents[1]
src = B / 'runtime/prepare_final_archive_records_001.py'
dst = B / 'runtime/prepare_final_archive_records_002.py'
receipt = B / 'runtime/FINAL_RECORDS_ADAPTER_DERIVATION_002.json'
failure = B / 'runtime/FINAL_RECORDS_EXECUTION_FAILURE_001.json'
old = src.read_bytes()
assert not (B / 'runtime/ROOT_PROTECTED_RECHECK_001.json').exists()
assert not dst.exists() and not receipt.exists() and not failure.exists()
previous = json.loads((B / 'runtime/PROTECTED_NATIVE_T035_001.json').read_bytes())
assert 'native_original_root' in previous and len(previous['all_files_byte_bindings']) == 599
changes = [
    (b"previous['protected_native']", b"previous['native_original_root']", 1),
    (b"previous['files']", b"previous['all_files_byte_bindings']", 4)
]
new = old
for before, after, count in changes:
    assert new.count(before) == count, (before, new.count(before), count)
    new = new.replace(before, after)
anchor = b'Known historical permission-denied services were not retried.'
assert new.count(anchor) == 1
note = b'ROOT final-record preparation001 returned an actual KeyError protected_native before its first write: the existing protected inventory names native_original_root and all_files_byte_bindings. Source001 and the real failure were preserved; separately derived002 corrects only these inventory lookups and records the administrative failure. No proof, guard, old inventory or native state was changed.\n\n'
new = new.replace(anchor, note + anchor)
stamp = datetime.now(timezone.utc).isoformat()
failure.write_text(json.dumps({
    'recorded_utc': stamp,
    'command_script': src.name,
    'actual_exit_code': 1,
    'exception_type': 'KeyError',
    'exception_key': 'protected_native',
    'actual_failure_line': 71,
    'before_first_output_write': True,
    'mathematical_rejection': False,
    'permission_rejection': False,
    'response_chunk_id': '82260f',
    'native_or_old_bytes_modified': False
}, indent=2) + '\n', encoding='utf-8', newline='\n')
dst.write_bytes(new)
assert src.read_bytes() == old
sha = lambda raw: hashlib.sha256(raw).hexdigest()
receipt.write_text(json.dumps({
    'at': stamp, 'source': src.name, 'source_sha256': sha(old),
    'derived': dst.name, 'derived_sha256': sha(new),
    'exact_lookup_changes': [
        'protected_native -> native_original_root',
        'files -> all_files_byte_bindings (four accesses)'
    ],
    'error_disclosure_added': True, 'original_preserved': True,
    'guard_or_proof_changes': False,
    'preparation_executed_by_derivation': False
}, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'status': 'FINAL_RECORDS_ADAPTER_002_DERIVED', 'original_preserved': True, 'actual_failure_retained': True}))
