from pathlib import Path
import json
import hashlib
import shutil

base = Path(__file__).resolve().parent
payload = json.loads((base / 'verification.json').read_text(encoding='utf-8'))
assert set(payload) == {'verification_report','verdict','repair_hints'}
report = payload['verification_report']
assert set(report) == {'summary','critical_errors','gaps'}
assert report['critical_errors'] == [] and report['gaps'] == []
assert payload['verdict'] == 'correct' and payload['repair_hints'] == ''
memory = base.parents[1] / 'memory' / base.name
snapshot = base / 'memory_snapshot'
snapshot.mkdir(exist_ok=True)
for name in ['meta.json','statement_checks.jsonl','reference_checks.jsonl',
             'verification_reports.jsonl','failed_checks.jsonl','events.jsonl']:
    shutil.copy2(memory / name, snapshot / name)
checks = []
for path in sorted(base.rglob('*')):
    if path.is_file() and path.name not in {'CHECKSUMS.sha256','log.md'}:
        checks.append((hashlib.sha256(path.read_bytes()).hexdigest(), path.relative_to(base).as_posix()))
checksum_file = base / 'CHECKSUMS.sha256'
checksum_file.write_text(''.join(digest+'  '+name+'\n' for digest,name in checks),encoding='utf-8')
for digest,name in checks:
    assert hashlib.sha256((base / name).read_bytes()).hexdigest() == digest
print(json.dumps({'verification_json_readback_valid':True,'verdict':payload['verdict'],
                  'checksummed_files':len(checks),'checksum_policy':'All run files except this manifest and the native mutable log.md',
                  'memory_snapshot_exported':True,'first_open_arrow':json.loads((base/'STATE_DELTA.json').read_text(encoding='utf-8'))['first_open_arrow']},indent=2))
