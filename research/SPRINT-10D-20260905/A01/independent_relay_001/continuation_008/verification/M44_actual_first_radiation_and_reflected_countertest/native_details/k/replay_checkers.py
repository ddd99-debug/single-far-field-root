"""Replay exact submitted source blocks; mathematical proof is not parsed or segmented."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

task = Path(__file__).resolve().parent
prompt = task.parent / 'prompt.md'
text = prompt.read_text(encoding='utf-8')
bindings = []
for name in ('exact_shifted_kernel_checks.py', 'exact_localized_kernel_checks.py', 'exact_coefficient_checks_stdlib.py'):
    heading = '# Complete accompanying file: ' + name
    start = text.index('```python\n', text.index(heading)) + len('```python\n')
    end = text.index('\n```', start)
    source = text[start:end].rstrip('\n') + '\n'
    path = task / name
    path.write_text(source, encoding='utf-8', newline='\n')
    result = subprocess.run([sys.executable, '-X', 'utf8', str(path)], cwd=task,
                            capture_output=True, text=True, encoding='utf-8')
    (task / (name + '.stdout.log')).write_text(result.stdout, encoding='utf-8')
    (task / (name + '.stderr.log')).write_text(result.stderr, encoding='utf-8')
    bindings.append({'filename': name, 'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                     'exit_code': result.returncode, 'source_binding': heading,
                     'scope': 'Finite exact transcription/algebra checks only; analytic verification is independent.'})
output = {'prompt_sha256': hashlib.sha256(prompt.read_bytes()).hexdigest(),
          'python_executable': sys.executable, 'python_version': sys.version,
          'replays': bindings}
(task / 'REPLAY_BINDINGS.json').write_text(json.dumps(output, indent=2) + '\n', encoding='utf-8')
print(json.dumps(output, indent=2))
assert all(record['exit_code'] == 0 for record in bindings)
