"""Copy the two complete supplied computational source blocks, without processing proof text."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
source = root.parent / 'prompt.md'
raw = source.read_text(encoding='utf-8')
records = []
for name in ['check_polynomial.py', 'check_exact_algebra.py']:
    marker = '# Complete accompanying file: ' + name + '\n\n```python\n'
    if raw.count(marker) != 1:
        raise ValueError((name, raw.count(marker)))
    content = raw.split(marker, 1)[1].split('\n```', 1)[0] + '\n'
    dest = root / name
    with dest.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(content)
    records.append({'file': name, 'bytes': dest.stat().st_size,
                    'sha256': hashlib.sha256(dest.read_bytes()).hexdigest(),
                    'scope': 'Complete code-only block extracted from current supplied prompt; no frozen source read'})
with (root / 'EXTRACTION.json').open('x', encoding='utf-8', newline='\n') as stream:
    json.dump(records, stream, indent=2)
    stream.write('\n')
print(json.dumps(records, indent=2))
