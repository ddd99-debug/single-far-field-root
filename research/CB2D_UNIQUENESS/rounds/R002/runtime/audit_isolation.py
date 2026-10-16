"""Read-only checks of the frozen R001 files and exact four R002 inputs."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
REPO = R.parents[4]
COMMIT = '8da5b32783817210103ffea8e2ec253fa61604ff'
BASE = json.loads((R / 'R001_IMMUTABILITY_BASELINE.json').read_text(encoding='utf-8'))


def sha(data):
    return hashlib.sha256(data).hexdigest()


old = []
for item in BASE['files']:
    path = REPO / item['path']
    actual = sha(path.read_bytes()) if path.is_file() else None
    old.append({'path': item['path'], 'expected_sha256': item['sha256'],
                'actual_sha256': actual, 'unchanged': actual == item['sha256']})

inputs = []
for name in ['TASK.md', 'REVIEW_AND_MATHEMATICAL_START.md', 'SOURCE_MAP.json', 'MANIFEST.json']:
    path = 'research/CB2D_UNIQUENESS/rounds/R002/' + name
    expected = subprocess.check_output(['git', 'show', COMMIT + ':' + path], cwd=REPO)
    actual = (REPO / path).read_bytes()
    inputs.append({'path': path, 'commit': COMMIT, 'expected_bytes': len(expected),
                   'actual_bytes': len(actual), 'expected_sha256': sha(expected),
                   'actual_sha256': sha(actual), 'byte_equal': expected == actual})

tracked_changes = subprocess.check_output(['git', 'diff', '--name-only', 'HEAD'], cwd=REPO).decode().splitlines()
outside = [p for p in tracked_changes if not p.startswith('research/CB2D_UNIQUENESS/rounds/R002/')]
out = {'round': 'CB2D-R002-20261016', 'observed_at_utc': datetime.now(timezone.utc).isoformat(),
       'R001_all_unchanged': all(x['unchanged'] for x in old), 'R001_files': old,
       'input_all_byte_equal': all(x['byte_equal'] for x in inputs), 'inputs': inputs,
       'tracked_changes_outside_R002': outside,
       'scope': 'Read-only byte comparison of the initial R001 baseline and exact input blobs; does not assert independent monitoring of every unrelated service.'}
(R / 'ISOLATION_AUDIT.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'R001_files': len(old), 'R001_all_unchanged': out['R001_all_unchanged'],
                  'input_all_byte_equal': out['input_all_byte_equal'],
                  'tracked_changes_outside_R002': outside}, ensure_ascii=False))
raise SystemExit(0 if out['R001_all_unchanged'] and out['input_all_byte_equal'] and not outside else 1)
