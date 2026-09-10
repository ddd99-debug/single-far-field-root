"""Verify the native output and immutable reproduction bytes, then hash owned artifacts."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

run = Path(__file__).resolve().parent
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

assert digest(run / 'prompt.md') == 'e2619c3bd7db58c1145ab42eae1857c9d597a459986efc0188ff3a73fadb4de3'
payload = json.loads((run / 'verification.json').read_text(encoding='utf-8'))
assert set(payload) == {'verification_report', 'verdict', 'repair_hints'}
assert payload['verdict'] == 'correct' and payload['repair_hints'] == ''
assert payload['verification_report']['critical_errors'] == []
assert payload['verification_report']['gaps'] == []
checks = json.loads((run / 'ALL_CHECKS.json').read_text(encoding='utf-8'))
assert len(checks['statement_checks']) == 38 and len(checks['reference_checks']) == 3
assert checks['failed_checks'] == []
for channel in ('statement_checks', 'reference_checks'):
    for entry in checks[channel]:
        assert entry['record']['critical_errors'] == [] and entry['record']['gaps'] == []

bundle = json.loads((run / 'submitted_companions/FULL_REPRODUCTION_BYTES_V3.json').read_text(encoding='utf-8'))
assert len(bundle['files']) == 16
for entry in bundle['files']:
    path = run / 'reproduction' / entry['path']
    assert path.stat().st_size == entry['bytes']
    assert digest(path) == entry['sha256']
receipt = json.loads((run / 'EXACT_REPRODUCTION_RECEIPT.json').read_text(encoding='utf-8'))
assert len(receipt['runs']) == 9
assert all(x['exit_code'] == 0 and x['stderr_bytes'] == 0 for x in receipt['runs'])
assert sum(x.get('complete_raw_byte_identical', False) for x in receipt['runs']) == 7
assert next(x for x in receipt['runs'] if x['name'] == 'actual_angular')['complete_angular_subobject_and_source_hashes_equal']
root = next(x for x in receipt['runs'] if x['name'] == 'root_exact')
assert len(root['complete_parsed_differences']) == 3
assert all(x['path'].startswith('/source_bindings/') and x['path'].endswith('/path') for x in root['complete_parsed_differences'])
required = ('RESULT.md', 'STATE_DELTA.json', 'DEPENDENCY_GRAPH.mmd', 'verification.json',
            'ALL_CHECKS.json', 'ROOT_ORDERED_CHECKS.json', 'EXACT_REPRODUCTION_RECEIPT.json',
            'audit_tail_actual/audit_notes.md', 'audit_signed_multiplier/ORDERED_AUDIT.md',
            'references/REFERENCE_CHECKS.json', 'references/RETRIEVAL_RAW.json')
assert all((run / p).is_file() for p in required)
final = {'finished_at_utc': datetime.now(timezone.utc).isoformat(),
         'native_output_verified': True, 'verification_sha256': digest(run / 'verification.json'),
         'statement_records': 38, 'reference_records': 3, 'failed_records': 0,
         'all_16_recovered_files_still_byte_exact': True, 'all_9_required_exact_runs_verified': True,
         'scope': 'Artifact and output consistency only; no additional mathematical inference.',
         'checksum_exclusions': ['CHECKSUMS.sha256', 'log.md (externally managed)']}
with (run / 'FINALIZATION_RECEIPT.json').open('x', encoding='utf-8', newline='\n') as f:
    json.dump(final, f, ensure_ascii=False, indent=2)
    f.write('\n')
files = sorted((p for p in run.rglob('*') if p.is_file() and p != run / 'CHECKSUMS.sha256'
                and p != run / 'log.md'), key=lambda p: p.relative_to(run).as_posix())
lines = [digest(p) + '  ' + p.relative_to(run).as_posix() for p in files]
with (run / 'CHECKSUMS.sha256').open('x', encoding='ascii', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
for line in (run / 'CHECKSUMS.sha256').read_text(encoding='ascii').splitlines():
    expected, relative = line.split('  ', 1)
    assert digest(run / relative) == expected
print(json.dumps({'status': 'written_and_read_back', 'checksummed_files': len(files), **final}, indent=2))
