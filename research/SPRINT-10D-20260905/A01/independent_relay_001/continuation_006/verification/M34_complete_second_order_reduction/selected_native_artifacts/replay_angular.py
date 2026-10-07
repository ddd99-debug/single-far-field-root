from pathlib import Path
import hashlib, json, subprocess, sys

base = Path(__file__).resolve().parent
packet = base / 'prompt.md'
data = packet.read_text(encoding='utf-8')
heading = '# Complete accompanying file: exact_angular_checks.py'
start = data.index('```python\n', data.index(heading)) + len('```python\n')
end = data.index('\n```', start)
source = data[start:end] + '\n'
out = base / 'replay_angular'
out.mkdir(exist_ok=True)
script = out / 'exact_angular_checks.py'
script.write_text(source, encoding='utf-8', newline='\n')
run = subprocess.run([sys.executable, '-X', 'utf8', str(script)], capture_output=True)
(out / 'stdout.log').write_bytes(run.stdout)
(out / 'stderr.log').write_bytes(run.stderr)
json_heading = '# Complete accompanying file: exact_angular_checks.json'
js = data.index('```text\n', data.index(json_heading)) + len('```text\n')
je = data.index('\n```', js)
expected = json.loads(data[js:je])
fresh = json.loads((out / 'exact_angular_checks.json').read_text(encoding='utf-8')) if run.returncode == 0 else None
binding = {
    'source_packet': str(packet),
    'packet_sha256': hashlib.sha256(packet.read_bytes()).hexdigest(),
    'script_heading': heading,
    'source_start_line': data[:start].count('\n')+1,
    'source_end_line': data[:end].count('\n')+1,
    'script_sha256': hashlib.sha256(script.read_bytes()).hexdigest(),
    'extraction': 'Only the explicitly named executable code fence; mathematical proof was read manually in textual order.',
    'interpreter': sys.executable,
    'exit_code': run.returncode,
    'matches_supplied_json_structurally': fresh == expected,
    'scope': 'Finite exact rational transcription checks, not an all-degree proof.'
}
(out / 'source_binding.json').write_text(json.dumps(binding, indent=2)+'\n', encoding='utf-8')
print(json.dumps(binding, indent=2))
if run.returncode != 0 or fresh != expected:
    raise SystemExit(1)
