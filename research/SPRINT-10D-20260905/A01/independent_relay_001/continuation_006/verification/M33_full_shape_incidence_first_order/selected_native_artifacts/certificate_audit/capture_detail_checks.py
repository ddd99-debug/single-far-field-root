"""Capture audit-only supplementary checks with raw byte logs."""
import datetime
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
command = [sys.executable, '-X', 'utf8', str(root / 'check_replay_details.py')]
with (root / 'details_stdout.log').open('wb') as stdout, (root / 'details_stderr.log').open('wb') as stderr:
    result = subprocess.run(command, stdout=stdout, stderr=stderr, check=False)
metadata = {
    'command': command,
    'exit_code': result.returncode,
    'completed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
}
(root / 'details_metadata.json').write_text(json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
print(json.dumps(metadata, indent=2))
sys.exit(result.returncode)
