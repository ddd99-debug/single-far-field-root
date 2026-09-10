from pathlib import Path
import hashlib, json, subprocess, sys

root = Path(__file__).resolve().parent
prompt = (root / 'prompt.md').read_text(encoding='utf-8-sig')
proof = prompt.split('. Proof:\n', 1)[1]
out = root / 'transport'
out.mkdir(exist_ok=False)
(out / 'PROOF.md').write_text(proof, encoding='utf-8', newline='\n')
for name in ('decode_sources.py', 'SOURCE_BYTES.json', 'REPORT_VALUES.json'):
    marker = '# Complete accompanying file: ' + name + '\n'
    tail = proof.split(marker, 1)[1]
    fence = tail.index('```')
    start = tail.index('\n', fence) + 1
    end = tail.index('\n```', start)
    data = tail[start:end] + '\n'
    (out / name).write_text(data, encoding='utf-8', newline='\n')
command = [sys.executable, '-Xutf8', '-B', str(out / 'decode_sources.py'), str(out / 'SOURCE_BYTES.json'), str(out / 'PROOF.md'), str(out / 'REPORT_VALUES.json'), str(root / 'restored')]
with (out / 'decoder.stdout.log').open('wb') as so, (out / 'decoder.stderr.log').open('wb') as se:
    result = subprocess.run(command, stdout=so, stderr=se, cwd=root)
receipt = {'input_prompt_sha256':hashlib.sha256((root/'prompt.md').read_bytes()).hexdigest(), 'command':command, 'exit_code':result.returncode}
(out / 'execution.json').write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
print(json.dumps(receipt, indent=2))
print((out / 'decoder.stdout.log').read_text())
print((out / 'decoder.stderr.log').read_text())
