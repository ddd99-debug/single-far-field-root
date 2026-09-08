from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json
import sys

here = Path(__file__).resolve().parent
inputs = json.loads((here / 'INPUT_SNAPSHOTS.json').read_text(encoding='utf-8'))['inputs']
current = []
for item in inputs:
    snap = (here / item['snapshot']).read_bytes()
    assert sha256(snap).hexdigest() == item['sha256'], item['snapshot']
    author_now = Path(item['source']).read_bytes()
    current.append({'source': item['source'], 'snapshot': item['snapshot'],
                    'reviewed_sha256': item['sha256'],
                    'author_current_sha256': sha256(author_now).hexdigest(),
                    'author_unchanged_at_finalization': author_now == snap})
assert (here / 'AUTHOR_exact_angular_checks.json').read_bytes() == (here / 'exact_angular_checks.json').read_bytes()
artifacts = []
for path in sorted(here.iterdir()):
    if path.is_file() and path.name != 'AUDIT_MANIFEST.json':
        data = path.read_bytes()
        artifacts.append({'file': path.name, 'bytes': len(data), 'sha256': sha256(data).hexdigest()})
record = {
    'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'role': 'independent full mathematical audit, no native verifier call',
    'substantive_gaps_identified': 0,
    'actual_angular_replay_exit_code': 0,
    'angular_replay_author_byte_identical': True,
    'runtime_executable': sys.executable,
    'runtime_version': sys.version,
    'actual_forcing_nonrange_proved': False,
    'original_goal_solved': False,
    'native_submitted_by_reviewer': False,
    'input_binding_at_finalization': current,
    'artifacts': artifacts,
}
out = here / 'AUDIT_MANIFEST.json'
out.write_text(json.dumps(record, indent=2)+'\n', encoding='utf-8')
print(json.dumps({'status': 'PASS', 'author_unchanged_count': sum(x['author_unchanged_at_finalization'] for x in current),
                  'input_count': len(current), 'artifact_count': len(artifacts),
                  'audit_sha256': sha256((here / 'AUDIT.md').read_bytes()).hexdigest(),
                  'manifest_sha256': sha256(out.read_bytes()).hexdigest()}, indent=2))
