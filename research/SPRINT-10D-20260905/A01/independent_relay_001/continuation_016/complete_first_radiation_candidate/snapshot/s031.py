"""Lane-confined exact adaptation and subprocess capture. No environment changes."""
from pathlib import Path
import hashlib
import json
import difflib
import subprocess
import sys
from datetime import datetime, timezone

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LANE = 'relay001/continuation_016_endpoint_residual'
REFS = ROOT / 'data' / (LANE + '.refs')
LOGS = ROOT / 'logs' / LANE
ARCHIVE = HERE / 'archive'
LOGS.mkdir(parents=True, exist_ok=True)
ARCHIVE.mkdir(parents=True, exist_ok=True)
src = REFS / 'native/certify_blocks.py'
raw = src.read_bytes()
archived = ARCHIVE / 'certify_blocks.original.py'
assert not archived.exists(), 'Never overwrite an archived original'
archived.write_bytes(raw)
old = 'logs/relay001/continuation_016_mellin_borel/block_'
new = 'logs/relay001/continuation_016_endpoint_residual/block_'
original = raw.decode('utf-8')
assert original.count(old) == 1
adapted = original.replace(old, new)
target = HERE / 'certify_blocks.py'
assert not target.exists(), 'Never overwrite an existing adaptation'
target.write_text(adapted, encoding='utf-8', newline='')
(ARCHIVE / 'certify_blocks.adaptation.diff').write_text(''.join(difflib.unified_diff(
    original.splitlines(keepends=True), adapted.splitlines(keepends=True),
    fromfile='staged/native/certify_blocks.py', tofile='matching-results/certify_blocks.py')),
    encoding='utf-8', newline='')
start = datetime.now(timezone.utc).isoformat()
cmd = [sys.executable, '-Xutf8', '-B', str(target), '02']
run = subprocess.run(cmd, cwd=ROOT, capture_output=True, check=False)
(LOGS / 'm02.stdout.txt').write_bytes(run.stdout)
(LOGS / 'm02.stderr.txt').write_bytes(run.stderr)
report = {'started_utc': start, 'ended_utc': datetime.now(timezone.utc).isoformat(),
          'command': cmd, 'cwd': str(ROOT), 'returncode': run.returncode,
          'original_sha256': hashlib.sha256(raw).hexdigest(),
          'adapted_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
          'stdout_sha256': hashlib.sha256(run.stdout).hexdigest(),
          'stderr_sha256': hashlib.sha256(run.stderr).hexdigest(),
          'scope': 'Exact M02 finite inverse only; no signed-source or physical conclusion.'}
(LOGS / 'm02_execution.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
if run.returncode:
    print(run.stderr.decode('utf-8', errors='replace'))
    raise SystemExit(run.returncode)
