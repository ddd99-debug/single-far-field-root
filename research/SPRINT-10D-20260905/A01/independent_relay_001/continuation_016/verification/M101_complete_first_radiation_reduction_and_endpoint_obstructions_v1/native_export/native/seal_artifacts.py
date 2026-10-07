from pathlib import Path
import hashlib
import json

workspace = Path.cwd().resolve()
root = Path('\\\\?\\' + str(workspace))
run = root / 'results/20260910T191437Z_b0a8c46c42a6'
payload = json.loads((run / 'verification.json').read_text(encoding='utf-8'))
assert set(payload) == {'verification_report', 'verdict', 'repair_hints'}
assert set(payload['verification_report']) == {'summary', 'critical_errors', 'gaps'}
assert payload['verification_report']['critical_errors'] == []
assert payload['verification_report']['gaps'] == []
assert payload['verdict'] == 'correct' and payload['repair_hints'] == ''
snapshot = json.loads((run / 'FINDINGS_SNAPSHOT.json').read_text(encoding='utf-8'))
assert snapshot['failed_checks']['count'] == 0
for channel in ['statement_checks', 'reference_checks']:
    for item in snapshot[channel]['items']:
        assert item['record'].get('critical_errors', []) == []
        assert item['record'].get('gaps', []) == []
assert all(item['passed'] for item in json.loads((run / 'FINAL_READBACK.json').read_text()))
reproduction = json.loads((root / 'm101_compute/REPRODUCTION.json').read_text())
assert all(item['exit_code'] == 0 for item in reproduction['executions'])
assert all(item['all_bytes_equal'] and not item['complete_value_differences'] for item in reproduction['full_report_comparisons'])
selected = []
for directory in [run, root / 'm101_restored', root / 'm101_compute']:
    for path in directory.rglob('*'):
        if path.is_file() and path not in [run / 'CHECKSUMS.sha256', run / 'log.md']:
            selected.append(path)
lines = []
for path in sorted(selected, key=lambda p: p.relative_to(root).as_posix()):
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    lines.append(digest + '  ' + path.relative_to(root).as_posix())
checksum_file = run / 'CHECKSUMS.sha256'
checksum_file.write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
for line in checksum_file.read_text(encoding='utf-8').splitlines():
    digest, name = line.split('  ', 1)
    assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest, name
print(json.dumps({'output_schema_and_verdict_valid': True, 'checksummed_files': len(lines), 'all_checksums_readback_passed': True, 'verification_json_sha256': hashlib.sha256((run / 'verification.json').read_bytes()).hexdigest()}))
