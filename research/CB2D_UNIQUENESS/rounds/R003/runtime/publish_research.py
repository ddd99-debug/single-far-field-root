"""Single-writer R003 research publication; never stages unrelated paths."""
import hashlib
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
ROUND = R.parent
REPO = R.parents[4]
PREFIX = 'research/CB2D_UNIQUENESS/rounds/R003/'
EXPECTED_HEAD = 'a418c46e7c75d61aa1e85224d27e6dea8e570128'
BRANCH = 'root/cb2d-r003-20261016'


def now():
    return datetime.now(timezone.utc).isoformat()


def write(name, data):
    (R / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def run(args):
    result = subprocess.run(args, cwd=REPO, capture_output=True)
    return {'argv': args, 'at_utc': now(), 'returncode': result.returncode,
            'stdout': result.stdout.decode('utf-8', errors='replace'),
            'stderr': result.stderr.decode('utf-8', errors='replace')}


def get(*args):
    return subprocess.check_output(['git', *args], cwd=REPO)


assert not (R / 'RESEARCH_PUBLICATION.json').exists(), 'Existing publication: inspect before retry.'
assert get('branch', '--show-current').decode().strip() == BRANCH
assert get('rev-parse', 'HEAD').decode().strip() == EXPECTED_HEAD
assert not get('diff', '--cached', '--name-only').strip(), 'Existing staged work must be inspected.'
paths = (R / 'PUBLICATION_PATHS.txt').read_text(encoding='utf-8').splitlines()
assert paths and len(paths) == len(set(paths))
assert all(p.startswith(PREFIX) and '..' not in p.split('/') for p in paths)
manifest = json.loads((ROUND / 'delivery/MANIFEST.json').read_text(encoding='utf-8'))
for path, expected in manifest['files'].items():
    data = (REPO / path).read_bytes()
    assert len(data) == expected['bytes']
    assert hashlib.sha256(data).hexdigest() == expected['sha256'], path
    assert hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest() == expected['git_blob']
assert set(paths) == set(manifest['files']) | {PREFIX + 'delivery/MANIFEST.json'}
assert json.loads((R / 'STOP_EVIDENCE.json').read_text())['owned_local_stop_checks_pass']
assert json.loads((R / 'FINAL_PACKET_AUDIT.json').read_text())['all_assembly_checks_pass']
secrets = re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|sk-[A-Za-z0-9_-]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|X-Amz-' + rb'Signature=|[?&]sig=[A-Za-z0-9%+/]{20,}|encrypted_content"\s*:\s*"|protected_payload"\s*:\s*"')
assert not [p for p in paths if secrets.search((REPO / p).read_bytes())], 'Unexpected sensitive/protected bytes.'
input_paths = (R / 'INPUT_PUBLICATION_PATHS.txt').read_text(encoding='utf-8').splitlines()
assert len(input_paths) == 10
for path in input_paths:
    assert path.startswith(PREFIX)
    assert get('show', EXPECTED_HEAD + ':' + path) == (REPO / path).read_bytes(), path
assert json.loads((R / 'ISOLATION_AUDIT.json').read_text(encoding='utf-8'))['old_rounds_all_unchanged']
add = ['git', 'add', '--pathspec-from-file=' + str(R / 'PUBLICATION_PATHS.txt')]
commit = ['git', '-c', 'user.name=ddd99-debug', '-c', 'user.email=291098338+ddd99-debug@users.noreply.github.com',
          'commit', '--quiet', '-m', 'CB2D R003: preserve scoped proofs, failed routes and unresolved checkpoint']
write('RESEARCH_PUBLICATION_REQUEST.json', {'saved_before_mutation_at_utc': now(),
      'round': 'CB2D-R003-20261016', 'branch': BRANCH, 'expected_parent': EXPECTED_HEAD,
      'selected_files': len(paths), 'manifest_sha256': hashlib.sha256((ROUND / 'delivery/MANIFEST.json').read_bytes()).hexdigest(),
      'commands': [add, commit], 'scope': 'Only explicit R003 allowlist; no force, no PR, no unrelated file mutations.'})
add_return = run(add)
write('RESEARCH_STAGE_RETURN.json', add_return)
assert add_return['returncode'] == 0
changes = get('diff', '--cached', '--name-status').decode().splitlines()
assert changes and all(line.startswith('A\t' + PREFIX) for line in changes), changes
for path in paths:
    assert get('show', ':' + path) == (REPO / path).read_bytes(), 'Staged bytes differ: ' + path
commit_return = run(commit)
write('RESEARCH_COMMIT_RETURN.json', commit_return)
assert commit_return['returncode'] == 0
sha = get('rev-parse', 'HEAD').decode().strip()
receipt = {'round': 'CB2D-R003-20261016', 'committed_at_utc': now(), 'branch': BRANCH,
           'research_commit': sha, 'parent': EXPECTED_HEAD, 'selected_files': len(paths),
           'new_files': len(changes), 'existing_input_files_byte_unchanged': len(input_paths),
           'local_manifest_and_staged_bytes_all_match': True,
           'sensitive_payload_scan_pass': True, 'push_status': 'PENDING_SEPARATE_RECEIPT',
           'stage_return': add_return, 'commit_return': commit_return}
write('RESEARCH_PUBLICATION.json', receipt)
print(json.dumps({'research_commit': sha, 'selected_files': len(paths), 'new_files': len(changes)}))
