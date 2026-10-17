"""Read-only prior-round/preflight byte audit; writes only the R004 receipt."""
import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

R = Path(__file__).resolve().parent
REPO = R.parents[4]
PREFIX = 'research/CB2D_UNIQUENESS/rounds/R004/'


def shab(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(['git', *args], cwd=REPO)


baseline = json.loads((R/'OLD_ROUNDS_IMMUTABILITY_BASELINE.json').read_text(encoding='utf-8-sig'))
rows = []
for item in baseline['files']:
    path = REPO/item['path']
    actual = shab(path.read_bytes()) if path.is_file() else None
    rows.append({'path': item['path'], 'expected_sha256': item['sha256'],
                 'actual_sha256': actual, 'unchanged': actual == item['sha256']})

publication = json.loads((R/'PREFLIGHT_PUBLICATION.json').read_text(encoding='utf-8-sig'))
paths = (R/'PREFLIGHT_PATHS.txt').read_text(encoding='utf-8-sig').splitlines()
preflight = []
for path in paths:
    fixed = git('show', publication['preflight_commit'] + ':' + path)
    actual = (REPO/path).read_bytes()
    preflight.append({'path': path, 'byte_equal': fixed == actual,
                      'fixed_sha256': shab(fixed), 'actual_sha256': shab(actual)})

outside = [p for p in git('diff', '--name-only', 'HEAD').decode().splitlines()
           if not p.startswith(PREFIX)]
out = {'observed_at_utc': datetime.now(timezone.utc).isoformat(),
       'round': 'CB2D-R004', 'old_files_count': len(rows),
       'old_rounds_all_unchanged': all(x['unchanged'] for x in rows),
       'old_files': rows, 'preflight_commit': publication['preflight_commit'],
       'preflight_files': preflight,
       'all_frozen_preflight_bytes_unchanged': all(x['byte_equal'] for x in preflight),
       'tracked_changes_outside_R004': outside,
       'limit': 'Prior-round and frozen-preflight bytes plus tracked mutations are checked. Unrelated services are not continuously monitored.'}
(R/'ISOLATION_AUDIT.json').write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
keys = ['observed_at_utc', 'old_files_count', 'old_rounds_all_unchanged',
        'all_frozen_preflight_bytes_unchanged', 'tracked_changes_outside_R004']
print(json.dumps({k: out[k] for k in keys}))
raise SystemExit(0 if out['old_rounds_all_unchanged'] and
                 out['all_frozen_preflight_bytes_unchanged'] and not outside else 1)
