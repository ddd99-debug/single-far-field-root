"""Deliver frozen prior reviews only after independently frozen first judgments."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, os, subprocess

A = Path(__file__).resolve().parents[1]
R = A.parent
REPO = R.parents[3]
S = R / '.runtime/c018_native_lead_001/generation/staged_continuation/continuation_094'
FROZEN = 'b4967d7ef36138eab49376563c45348ac0b0be41'
sha = lambda raw: hashlib.sha256(raw).hexdigest()
request_bytes = (S / 'LATE_INPUT_REQUEST_002.json').read_bytes()
request = json.loads(request_bytes)
assert request['frozen_commit'] == FROZEN
receipt = {'observed_utc': datetime.now(timezone.utc).isoformat(), 'frozen': FROZEN,
           'request_sha256': sha(request_bytes), 'first_report_pins': {}, 'files': [],
           'isolation': 'C_TORUS must not use old reviews before its own FIRST_REPORT is frozen; no first report is changed.'}
for role in ['A_MATRIX', 'B_SECTION', 'E_TERMINAL', 'D_DEGREE']:
    raw = (S / 'reviews' / role / 'FIRST_REPORT.md').read_bytes()
    receipt['first_report_pins'][role] = {'sha256': sha(raw), 'bytes': len(raw)}
for row in request['requests']:
    source = row['repository_path']
    process = subprocess.run(['git', '--no-optional-locks', '-c', 'core.fsmonitor=false',
                              '-c', 'core.longpaths=true', 'show', FROZEN + ':' + source],
                             cwd=REPO, capture_output=True, check=True,
                             env=dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_LAZY_FETCH='1'))
    raw = process.stdout
    assert len(raw) == row['bytes'] and sha(raw) == row['sha256']
    role = source.split('/reviews/', 1)[1].split('/', 1)[0]
    assert role in ['ANALYSIS', 'PHYSICS']
    destination = S / 'input/late/candidate_001' / role / source.rsplit('/', 1)[1]
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        assert destination.read_bytes() == raw
    else:
        with destination.open('xb') as handle:
            handle.write(raw)
    receipt['files'].append({'repository_path': source, 'destination': str(destination.relative_to(S)),
                             'sha256': sha(raw), 'bytes': len(raw)})
for destination in [S / 'input/late/candidate_001/DELIVERY_RECEIPT.json', A / 'runtime/LATE_INPUT_DELIVERY_002.json']:
    with destination.open('x', encoding='utf-8') as handle:
        json.dump(receipt, handle, ensure_ascii=False, indent=2)
print(json.dumps(receipt, ensure_ascii=False, indent=2))
