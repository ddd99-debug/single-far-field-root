from pathlib import Path
import hashlib, json

root = Path(__file__).resolve().parent
text = (root / 'prompt.md').read_text(encoding='utf-8-sig')
statement, proof = text.split('. Proof:\n', 1)
statement = statement.split('. Statement: ', 1)[1]
transport = root / 'transport_v2'
transport.mkdir(exist_ok=False)
for name, value in [('STATEMENT.md', statement), ('PROOF.md', proof)]:
    (transport / name).write_text(value, encoding='utf-8', newline='\n')
for name, language in [('decode_sources.py', 'python'), ('SOURCE_BYTES.json', 'text'), ('REPORT_VALUES.json', 'text')]:
    marker = '# Complete accompanying file: ' + name
    block = proof.split(marker, 1)[1].split('```' + language + '\n', 1)[1].split('\n```', 1)[0]
    (transport / name).write_text(block + '\n', encoding='utf-8', newline='\n')
receipt = {p.name: {'bytes': p.stat().st_size, 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in transport.iterdir()}
(root / 'transport_extraction.json').write_text(json.dumps(receipt, indent=2), encoding='utf-8')
print(json.dumps(receipt, indent=2))
