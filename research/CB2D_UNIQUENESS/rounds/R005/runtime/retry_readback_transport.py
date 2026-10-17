"""Retry only failed fixed-commit reads; preserve every first response."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
DEST = R.parent / 'delivery/REMOTE_READBACK.json'
FIRST = R.parent / 'delivery/REMOTE_READBACK_FIRST_ATTEMPT.json'
RETRY = R / 'RESEARCH_READBACK_RETRY_RESULT.json'

def now():
    return datetime.now(timezone.utc).isoformat()

def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def wsl(path):
    assert path.drive.upper() == 'G:'
    return '/mnt/g/' + str(path)[3:].replace('\\', '/')

assert not FIRST.exists() and not RETRY.exists()
original = DEST.read_bytes()
first = json.loads(original)
pub = json.loads((R / 'RESEARCH_PUBLICATION.json').read_text())
assert first['commit'] == pub['research_commit']
failed = [row for row in first['files'] if not row['byte_equal']]
assert failed and all(row.get('gh_exit_code') != 0 for row in failed)
FIRST.write_bytes(original)
paths = R / 'RESEARCH_READBACK_RETRY_PATHS.txt'
paths.write_text('\n'.join(row['path'] for row in failed) + '\n', encoding='utf-8')
command = ['wsl', '-e', 'python3', wsl(R / 'remote_readback.py'),
           first['commit'], wsl(paths), wsl(RETRY)]
write(R / 'RESEARCH_READBACK_RETRY_REQUEST.json', {
    'saved_before_dispatch_at_utc': now(), 'fixed_commit': first['commit'],
    'first_receipt_sha256': hashlib.sha256(original).hexdigest(),
    'argv': command, 'failed_paths': [row['path'] for row in failed],
    'scope': 'Same authenticated exact-commit raw reads; no TLS override or remote mutation.'})
result = subprocess.run(command, capture_output=True)
write(R / 'RESEARCH_READBACK_RETRY_RESPONSE.json', {
    'observed_at_utc': now(), 'argv': command, 'returncode': result.returncode,
    'stdout': result.stdout.decode('utf-8', errors='replace'),
    'stderr': result.stderr.decode('utf-8', errors='replace')})
assert result.returncode == 0
retry = json.loads(RETRY.read_text(encoding='utf-8'))
assert retry['commit'] == first['commit'] and retry['all_byte_equal']
replacements = {row['path']: row for row in retry['files']}
assert set(replacements) == {row['path'] for row in failed}
resolved = dict(first)
resolved.update({'finished_at_utc': now(),
    'method': 'Authenticated exact-commit raw reads. Successful first reads retained; transport failures retried independently with original failures preserved.',
    'first_attempt_receipt': 'REMOTE_READBACK_FIRST_ATTEMPT.json',
    'retry_receipt': '../runtime/RESEARCH_READBACK_RETRY_RESULT.json',
    'files': [replacements.get(row['path'], row) for row in first['files']]})
resolved['all_byte_equal'] = all(row['byte_equal'] for row in resolved['files'])
assert resolved['all_byte_equal']
write(R / 'RESEARCH_READBACK_RESOLUTION.json', {
    'resolved_at_utc': now(), 'commit': first['commit'],
    'first_receipt_sha256': hashlib.sha256(original).hexdigest(),
    'retry_receipt_sha256': hashlib.sha256(RETRY.read_bytes()).hexdigest(),
    'retried_paths': list(replacements),
    'conclusion': 'One transient TLS handshake timeout was re-read successfully; committed bytes were never changed.'})
write(DEST, resolved)
print(json.dumps({'commit': first['commit'], 'files': len(resolved['files']),
                  'retried': len(replacements), 'all_byte_equal': True}))
