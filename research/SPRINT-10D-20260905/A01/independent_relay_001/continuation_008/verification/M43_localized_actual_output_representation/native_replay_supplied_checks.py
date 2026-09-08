"""Replay only named supplied code blocks; do not segment mathematical proofs."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import datetime
from concurrent.futures import ThreadPoolExecutor

base = Path(__file__).resolve().parent
prompt = base / 'prompt.md'
text = prompt.read_text(encoding='utf-8')
names = ['certify_complex_dipole.py', 'exact_angular_checks.py',
         'exact_coefficient_checks_stdlib.py', 'exact_localized_kernel_checks.py',
         'actual_N_interval_evaluation_v3.py']
replay = base / 'replay'
replay.mkdir(exist_ok=True)
manifest = {'prompt_sha256': hashlib.sha256(prompt.read_bytes()).hexdigest(),
            'interpreter': sys.executable, 'python_version': sys.version,
            'started_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'source_policy': 'Named executable blocks copied from supplied prompt with LF line endings; no mathematical proof segmentation.',
            'scripts': []}
for name in names:
    marker = '# Complete accompanying file: ' + name
    position = text.index(marker)
    start = text.index('```python\n', position) + len('```python\n')
    end = text.index('\n```', start)
    source = text[start:end].rstrip('\n') + '\n'
    destination = replay / name
    destination.write_bytes(source.encode('utf-8'))
    entry = {'name': name, 'sha256': hashlib.sha256(destination.read_bytes()).hexdigest(),
             'source_start_line': text.count('\n', 0, start) + 1}
    manifest['scripts'].append(entry)
    if name == 'certify_complex_dipole.py':
        expected = 'complex_dipole_certificate.json'
    else:
        expected = name[:-3] + '.json'
    jmarker = '# Complete accompanying file: ' + expected
    jpos = text.index(jmarker)
    jstart = text.index('```text\n', jpos) + len('```text\n')
    jend = text.index('\n```', jstart)
    supplied = json.loads(text[jstart:jend])
    (replay / ('supplied_' + expected)).write_text(json.dumps(supplied, indent=2) + '\n', encoding='utf-8')

def run(entry):
    name = entry['name']
    command = [sys.executable, '-X', 'utf8', str(replay / name)]
    if name == 'certify_complex_dipole.py':
        command += ['--output', str(replay / 'complex_dipole_certificate.json')]
    entry['command'] = command
    with (replay / (name + '.stdout.log')).open('wb') as stdout, (replay / (name + '.stderr.log')).open('wb') as stderr:
        completed = subprocess.run(command, cwd=replay, stdout=stdout, stderr=stderr, check=False)
    entry['exit_code'] = completed.returncode
    print(json.dumps({'script': name, 'exit_code': completed.returncode}), flush=True)
    return entry

with ThreadPoolExecutor(max_workers=3) as pool:
    manifest['scripts'] = list(pool.map(run, manifest['scripts']))
manifest['finished_utc'] = datetime.datetime.now(datetime.timezone.utc).isoformat()
(base / 'REPLAY_MANIFEST.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
assert all(entry['exit_code'] == 0 for entry in manifest['scripts'])
