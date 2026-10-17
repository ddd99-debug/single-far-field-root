"""Resolve only failed fixed-commit raw representations against GitHub git blobs.

Preserve the complete first receipt; do not alter committed bytes or claim a
retry is the original response. Run under WSL Python with existing gh auth.
"""
import base64
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

R = Path(__file__).resolve().parent
REPO = R.parents[4]
DEST = R.parent/'delivery/REMOTE_READBACK.json'
FIRST = R.parent/'delivery/REMOTE_READBACK_FIRST_ATTEMPT.json'
assert not FIRST.exists()
original_bytes = DEST.read_bytes()
first = json.loads(original_bytes)
assert first['commit'] == json.loads((R/'RESEARCH_PUBLICATION.json').read_text())['research_commit']
failed = [x for x in first['files'] if not x['byte_equal']]
assert failed and len(failed) < len(first['files'])
FIRST.write_bytes(original_bytes)
(R/'RESEARCH_READBACK_RETRY_PATHS.txt').write_text('\n'.join(x['path'] for x in failed)+'\n', encoding='utf-8')

def now():
    return datetime.now(timezone.utc).isoformat()

def write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

commands = []
for row in failed:
    blob = subprocess.check_output(['git', 'rev-parse', first['commit']+':'+row['path']], cwd=REPO).decode().strip()
    contents = 'repos/ddd99-debug/single-far-field-root/contents/'+quote(row['path'], safe='/')+'?ref='+first['commit']
    endpoint = 'repos/ddd99-debug/single-far-field-root/git/blobs/'+blob
    commands.append({'path': row['path'], 'expected_blob': blob,
        'contents_command': ['gh', 'api', contents, '-H', 'Accept: application/vnd.github+json'],
        'blob_command': ['gh', 'api', endpoint, '-H', 'Accept: application/vnd.github+json']})
write(R/'RESEARCH_READBACK_RETRY_REQUEST.json', {'saved_before_dispatch_at_utc': now(),
    'fixed_commit': first['commit'], 'first_receipt_sha256': hashlib.sha256(original_bytes).hexdigest(),
    'commands': commands, 'scope': 'Read-only exact path-to-blob mapping and exact Git blob, no file mutation on remote.'})
responses = []
replacements = {}
for item in commands:
    expected = subprocess.check_output(['git', 'show', first['commit']+':'+item['path']], cwd=REPO)
    actuals = {}
    for kind in ['contents', 'blob']:
        result = subprocess.run(item[kind+'_command'], capture_output=True, timeout=75)
        actuals[kind] = {'returncode': result.returncode, 'observed_at_utc': now(),
            'stdout': result.stdout.decode('utf-8', errors='replace'),
            'stderr': result.stderr.decode('utf-8', errors='replace')}
    responses.append({'path': item['path'], 'actual_returns': actuals})
    write(R/'RESEARCH_READBACK_RETRY_RESPONSE.json', {'actual_returns': responses})
    assert all(x['returncode'] == 0 for x in actuals.values())
    metadata = json.loads(actuals['contents']['stdout'])
    blob = json.loads(actuals['blob']['stdout'])
    assert metadata['sha'] == blob['sha'] == item['expected_blob']
    assert blob['encoding'] == 'base64'
    data = base64.b64decode(blob['content'])
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == item['expected_blob']
    replacements[item['path']] = {'path': item['path'], 'commit': first['commit'],
        'method': 'GitHub Contents JSON path mapping at fixed commit, then Git Data base64 blob; all actual responses preserved',
        'read_at_utc': now(), 'blob_sha': blob['sha'], 'expected_bytes': len(expected), 'remote_bytes': len(data),
        'expected_sha256': hashlib.sha256(expected).hexdigest(), 'remote_sha256': hashlib.sha256(data).hexdigest(),
        'byte_equal': data == expected, 'raw_first_attempt': 'REMOTE_READBACK_FIRST_ATTEMPT.json',
        'raw_representation_mismatch_preserved': True}
assert all(row['byte_equal'] for row in replacements.values())
resolved = dict(first)
resolved.update({'finished_at_utc': now(),
    'method': 'First fixed-commit raw comparisons retained; failed raw representations resolved separately through verified fixed-commit path-to-Git-blob mapping.',
    'first_attempt_receipt': 'REMOTE_READBACK_FIRST_ATTEMPT.json',
    'files': [replacements.get(row['path'], row) for row in first['files']]})
resolved['all_byte_equal'] = all(row['byte_equal'] for row in resolved['files'])
write(R/'RESEARCH_READBACK_RESOLUTION.json', {'resolved_at_utc': now(), 'commit': first['commit'],
    'preserved_first_receipt_sha256': hashlib.sha256(original_bytes).hexdigest(),
    'resolved_files': list(replacements.values()),
    'conclusion': 'Repository Git blob bytes match. The raw HTTP representation mismatch remains recorded; no committed bytes were changed.'})
write(DEST, resolved)
print(json.dumps({'files': len(resolved['files']), 'resolved_raw_mismatches': len(replacements),
    'all_byte_equal': resolved['all_byte_equal'], 'fixed_commit': first['commit']}))
