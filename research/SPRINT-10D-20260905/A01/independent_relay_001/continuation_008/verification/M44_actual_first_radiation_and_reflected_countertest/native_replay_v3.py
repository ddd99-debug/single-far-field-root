"""Replay only the submitted v3 code block; do not segment the proof."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

base = Path(__file__).resolve().parent
prompt = base / 'prompt.md'
data = prompt.read_text(encoding='utf-8')
marker = '# Complete accompanying file: actual_N_interval_evaluation_v3.py'
start = data.index('```python', data.index(marker)) + len('```python')
end = data.index('\n```', start)
source = data[start:end].lstrip('\r\n') + '\n'
out = base / 'v3_replay'
out.mkdir(exist_ok=True)
script = out / 'actual_N_interval_evaluation_v3.py'
script.write_text(source, encoding='utf-8', newline='\n')
binding = {'prompt_sha256': hashlib.sha256(prompt.read_bytes()).hexdigest(),
           'script_sha256': hashlib.sha256(script.read_bytes()).hexdigest(),
           'source': marker, 'interpreter': sys.executable}
(out / 'source_binding.json').write_text(json.dumps(binding, indent=2)+'\n', encoding='utf-8')
with (out / 'stdout.log').open('w', encoding='utf-8') as stdout, (out / 'stderr.log').open('w', encoding='utf-8') as stderr:
    result = subprocess.run([sys.executable, '-X', 'utf8', str(script)], cwd=out, stdout=stdout, stderr=stderr)
binding['exit_code'] = result.returncode
(out / 'replay_status.json').write_text(json.dumps(binding, indent=2)+'\n', encoding='utf-8')
print(json.dumps(binding, indent=2))
raise SystemExit(result.returncode)
