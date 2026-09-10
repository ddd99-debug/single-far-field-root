from pathlib import Path
import json

root = Path(__file__).resolve().parent
text = (root / 'prompt.md').read_text(encoding='utf-8-sig')
proof = text.split('. Proof:\n', 1)[1]
assert proof.startswith('# M101 complete scoped proof and sources\n')
out = root / 'packet'
out.mkdir(exist_ok=False)
(out / 'PROOF.md').write_bytes(proof.encode('utf-8'))
for name, language in [('decode_sources.py', 'python'), ('SOURCE_BYTES.json', 'text'), ('REPORT_VALUES.json', 'text')]:
    marker = '# Complete accompanying file: ' + name + '\n\n```' + language + '\n'
    body = proof.split(marker, 1)[1].split('\n```', 1)[0] + '\n'
    (out / name).write_bytes(body.encode('utf-8'))
print(json.dumps({'packet_directory': str(out), 'proof_characters': len(proof)}))
