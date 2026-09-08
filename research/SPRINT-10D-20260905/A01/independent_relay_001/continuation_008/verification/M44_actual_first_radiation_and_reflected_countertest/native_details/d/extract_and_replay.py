"""Replay only supplied executable blocks; mathematical text is read directly."""
from pathlib import Path
import datetime
import hashlib
import json
import re
import subprocess
import sys

base = Path(__file__).resolve().parent
prompt = base.parent / 'prompt.md'
text = prompt.read_text(encoding='utf-8')
records = []
for name in ('certify_complex_dipole.py', 'exact_angular_checks.py'):
    pattern = r'^# Complete accompanying file: ' + re.escape(name) + r'\s*\n\s*```python\n(.*?)\n```'
    found = re.search(pattern, text, flags=re.MULTILINE | re.DOTALL)
    if found is None:
        raise ValueError(name)
    code = found.group(1) + '\n'
    script = base / name
    if script.exists():
        raise FileExistsError(script)
    script.write_text(code, encoding='utf-8', newline='\n')
    command = [sys.executable, '-X', 'utf8', str(script)]
    if name == 'certify_complex_dipole.py':
        command += ['--output', str(base / 'complex_dipole_certificate_replay.json')]
    start = datetime.datetime.now(datetime.timezone.utc).isoformat()
    result = subprocess.run(command, cwd=base, text=True, encoding='utf-8', capture_output=True)
    (base / (name + '.stdout.log')).write_text(result.stdout, encoding='utf-8')
    (base / (name + '.stderr.log')).write_text(result.stderr, encoding='utf-8')
    records.append({'script': name, 'script_sha256': hashlib.sha256(script.read_bytes()).hexdigest(), 'command': command, 'start': start, 'end': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'returncode': result.returncode})
    print(json.dumps(records[-1]), flush=True)
(base / 'replay_manifest.json').write_text(json.dumps({'prompt_sha256': hashlib.sha256(prompt.read_bytes()).hexdigest(), 'python': sys.version, 'records': records}, indent=2) + '\n', encoding='utf-8')
if any(r['returncode'] for r in records):
    raise SystemExit(1)
