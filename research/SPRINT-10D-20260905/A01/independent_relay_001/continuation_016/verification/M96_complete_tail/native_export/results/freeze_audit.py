"""Freeze only this verifier run's records and verify the resulting manifest."""
from pathlib import Path
import hashlib
import json
import shutil
import sys

sys.dont_write_bytecode = True
run = Path(__file__).resolve().parent
workspace = run.parents[1]
memory = workspace / 'memory' / run.name
snapshot = run / 'memory_snapshot'
snapshot.mkdir(exist_ok=True)
for name in ('meta.json', 'statement_checks.jsonl', 'reference_checks.jsonl',
             'verification_reports.jsonl', 'failed_checks.jsonl', 'events.jsonl'):
    shutil.copyfile(memory / name, snapshot / name)

payload = json.loads((run / 'verification.json').read_text(encoding='utf-8'))
assert set(payload) == {'verification_report', 'verdict', 'repair_hints'}
assert payload['verdict'] == 'wrong'
assert payload['verification_report']['critical_errors'] == []
assert len(payload['verification_report']['gaps']) == 1
assert payload['repair_hints']
comparison = json.loads((run / 'certificate_audit/comparison.json').read_text(encoding='utf-8'))
assert comparison['matched_scalar_leaf_count'] == 1310
assert len(comparison['differences']) == 1
assert comparison['differences'][0]['path'] == '$.source_sha256'
assert comparison['all_mathematical_values_identical']
assert comparison['interpreter_metadata_identical']

manifest = run / 'CHECKSUMS.sha256'
entries = []
for artifact in sorted(run.rglob('*')):
    relative = artifact.relative_to(run).as_posix()
    if not artifact.is_file() or artifact == manifest or relative == 'log.md':
        continue
    if '__pycache__' in artifact.parts or relative == 'freeze.stdout.log':
        continue
    digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
    entries.append((digest, relative))
manifest.write_text(''.join(f'{digest}  {relative}\n' for digest, relative in entries),
                    encoding='utf-8')
for digest, relative in entries:
    assert hashlib.sha256((run / relative).read_bytes()).hexdigest() == digest
print(json.dumps({'run_id': run.name, 'verification_json_validated': True,
                  'manifest_entries_verified': len(entries),
                  'excluded_live_runner_log': 'log.md',
                  'verification_json_sha256': hashlib.sha256((run / 'verification.json').read_bytes()).hexdigest(),
                  'manifest': str(manifest)}, indent=2))
