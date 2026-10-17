"""Acquire three requested fixed sources without changing any prior round."""
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import quote
import hashlib
import json
import subprocess

R = Path(__file__).resolve().parent
repo = R.parents[4]
G = R / 'native/generation'
refs = G / 'data/cb2d/CB2D-R001-20261016.refs'
commit = 'c66cf34a1c866971627fbbf57b34439e2fb70628'
paths = [
    'research/CB2D_UNIQUENESS/rounds/R002/results/lanes/I/ATOMIC_SOURCE_EXTENSION_001.md',
    'research/CB2D_UNIQUENESS/rounds/R002/results/lanes/N2b/ANGULAR_REGULARITY_FAILED_STEP_005.md',
    'research/CB2D_UNIQUENESS/rounds/R002/results/lanes/A/PHYSICAL_REGULARITY_BOUNDARY_002.md',
]

def now():
    return datetime.now(timezone.utc).isoformat()

def write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

target = R / 'SOURCE_REQUEST_002_ACTUAL_RETURN.json'
assert not target.exists(), 'Inspect an existing acquisition, never overwrite it.'
write(R / 'SOURCE_REQUEST_002_ACQUISITION_REQUEST.json', {
    'saved_before_acquisition_at_utc': now(), 'fixed_commit': commit, 'paths': paths,
    'native_request_sha256': hashlib.sha256((G / 'runtime/SOURCE_REQUESTS.md').read_bytes()).hexdigest(),
    'scope': 'Read-only exact committed diagnostics. New R005 copies only. Acquisition is not proof reading; no auxiliary physical experiment.'})
records = []
for index, path in enumerate(paths, 1):
    data = subprocess.check_output(['git', 'show', commit + ':' + path], cwd=repo)
    assert data == (repo / path).read_bytes(), path
    relative = path.split('research/CB2D_UNIQUENESS/rounds/', 1)[1]
    dest = refs / relative
    assert not dest.exists(), 'Already acquired; inspect before proceeding: ' + relative
    endpoint = 'repos/ddd99-debug/single-far-field-root/contents/' + quote(path, safe='/') + '?ref=' + commit
    argv = ['wsl', '-e', 'gh', 'api', endpoint, '-H', 'Accept: application/vnd.github.raw+json']
    ret = subprocess.run(argv, cwd=repo, capture_output=True, timeout=90)
    raw = R / f'SOURCE_REQUEST_002_REMOTE_{index}.bin'
    raw.write_bytes(ret.stdout)
    entry = {'repository_path': path, 'fixed_commit': commit,
        'local_reference': dest.relative_to(G).as_posix(),
        'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
        'status': 'ACQUIRED_NOT_READ', 'actual_read_at_utc': now(), 'argv': argv,
        'returncode': ret.returncode, 'remote_bytes': len(ret.stdout),
        'remote_sha256': hashlib.sha256(ret.stdout).hexdigest(), 'remote_raw_file': raw.name,
        'stderr': ret.stderr.decode('utf-8', errors='replace'),
        'fixed_commit_remote_byte_equal': ret.returncode == 0 and ret.stdout == data}
    records.append(entry)
    write(target, {'records': records, 'complete': False})
    assert entry['fixed_commit_remote_byte_equal'], 'Preserve mismatch and investigate.'
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
write(target, {'records': records, 'complete': True, 'all_remote_byte_equal': True})
write(refs / 'ADDITIONAL_SOURCE_INDEX_002.json', {
    'scope': 'Acquisition is not reading. Original index and older rounds unchanged.', 'records': records})
write(G / 'runtime/SOURCE_REQUEST_002_ACTUAL_RETURN.json', {
    'records': records, 'complete': True, 'all_remote_byte_equal': True})
print(json.dumps({'files': len(records), 'all_remote_byte_equal': True, 'acquired_at_utc': now()}))
