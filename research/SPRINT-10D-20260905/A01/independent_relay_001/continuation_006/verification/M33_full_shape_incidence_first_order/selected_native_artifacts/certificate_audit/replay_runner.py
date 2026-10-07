"""Audit runner: preserve the submitted certificate script's raw output."""
import datetime
import hashlib
import importlib.metadata
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
script = root / 'certify_complex_dipole.py'
command = [sys.executable, '-X', 'utf8', str(script), '--output', str(root / 'replayed_certificate.json')]
started = datetime.datetime.now(datetime.timezone.utc).isoformat()
with (root / 'replay_stdout.log').open('wb') as stdout, (root / 'replay_stderr.log').open('wb') as stderr:
    result = subprocess.run(command, stdout=stdout, stderr=stderr, check=False)
metadata = {
    'command': command,
    'started_at': started,
    'completed_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'exit_code': result.returncode,
    'python_version': sys.version,
    'python_flint_version': importlib.metadata.version('python-flint'),
    'submitted_script_sha256': hashlib.sha256(script.read_bytes()).hexdigest(),
    'rh_mode': 'AUDIT_RH',
    'history_visibility': 'submitted packet only',
}
(root / 'replay_metadata.json').write_text(json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
print(json.dumps(metadata, indent=2))
sys.exit(result.returncode)
