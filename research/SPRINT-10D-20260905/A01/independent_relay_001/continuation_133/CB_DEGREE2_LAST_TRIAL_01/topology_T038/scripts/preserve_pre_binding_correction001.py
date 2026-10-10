from pathlib import Path
from hashlib import sha256
import json
from datetime import datetime, timezone

base = Path(__file__).resolve().parents[1]
assert base.name == 'T038'
dest = base / 'pre_binding_correction001'
dest.mkdir(exist_ok=False)
records = []
for name in ['RESULT.md', 'FINAL_ADJUDICATION.md', 'REVIEW_COVERAGE.md', 'UNIQUENESS_HANDOFF.md']:
    p = base / name
    raw = p.read_bytes()
    q = dest / name
    with q.open('xb') as f:
        f.write(raw)
    records.append({'source': name, 'preserved_as': str(q.relative_to(base)).replace('\\','/'), 'bytes': len(raw), 'sha256': sha256(raw).hexdigest()})
record = {'at': datetime.now(timezone.utc).isoformat(), 'reason': 'ROOT_STEER_002 supplies a previously explicit old fixed n; preserve earlier conclusion and provenance wording before correcting current final metadata. No packet, family or review changed.', 'files': records}
with (dest / 'PRESERVATION_BINDING.json').open('x', encoding='utf-8', newline='\n') as f:
    json.dump(record,f,ensure_ascii=False,indent=2)
    f.write('\n')
print(json.dumps(record,ensure_ascii=False,indent=2))
