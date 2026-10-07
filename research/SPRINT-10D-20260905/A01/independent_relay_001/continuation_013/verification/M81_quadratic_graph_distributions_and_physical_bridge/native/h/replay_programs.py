"""Run current-input source in this fresh namespace and retain unmodified process streams."""
from pathlib import Path
from datetime import datetime, timezone
import json
import subprocess
import sys

root = Path(__file__).resolve().parent
records = []
for name in ['check_polynomial.py', 'check_exact_algebra.py']:
    started = datetime.now(timezone.utc).isoformat()
    command = [sys.executable, '-B', str(root / name)]
    proc = subprocess.run(command, cwd=root, capture_output=True)
    for suffix, data in [('stdout.txt', proc.stdout), ('stderr.txt', proc.stderr)]:
        with (root / (name + '.' + suffix)).open('xb') as stream:
            stream.write(data)
    records.append({'source': name, 'command': command,
                    'started_utc': started,
                    'finished_utc': datetime.now(timezone.utc).isoformat(),
                    'returncode': proc.returncode,
                    'stdout_bytes': len(proc.stdout), 'stderr_bytes': len(proc.stderr)})
with (root / 'REPLAY_PROCESS_LOG.json').open('x', encoding='utf-8', newline='\n') as stream:
    json.dump(records, stream, indent=2)
    stream.write('\n')
print(json.dumps(records, indent=2))
if any(r['returncode'] for r in records):
    raise SystemExit(1)
