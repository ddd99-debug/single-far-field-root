"""Freeze the B1 complementary phase review inputs without author edits."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent.parent
AUTHOR = PHASE / 'tasks' / 'B1'
DEST = HERE / 'B1_PHASE_FROZEN_INPUT'
DEST.mkdir(exist_ok=True)
names = ['PHASE_SENSITIVE_RETURN.md', 'FIXED_GEOMETRY_RETURN.md', 'PROOF.md',
         'SOURCE_AUDIT.md', 'search_postrotation_raw.json', 'search_fixed_geometry_raw.json']
items = []
for name in names:
    data = (AUTHOR / name).read_bytes()
    target = DEST / name
    if target.exists():
        assert target.read_bytes() == data, 'Author changed after freeze: ' + name
    else:
        target.write_bytes(data)
    items.append({'source':'phase_081/tasks/B1/'+name, 'bytes':len(data),
                  'sha256':hashlib.sha256(data).hexdigest()})

deps = []
for rel in ['tasks/B1/sources/SCWGS11.txt', 'tasks/B2/STATEMENT_V2.md', 'tasks/B2/PROOF_V2.md',
            'reviews/PHYSICS/B2_REVIEW.md']:
    data = (PHASE / rel).read_bytes()
    deps.append({'source':'phase_081/'+rel, 'bytes':len(data),
                 'sha256':hashlib.sha256(data).hexdigest()})

record = {'captured_utc':datetime.now(timezone.utc).isoformat(),
          'inputs':items, 'dependencies':deps,
          'note':'B2 already independently reviewed; used without duplicate reconstruction. B1 full phase, fixed-geometry and convention proof read.'}
(HERE/'B1_PHASE_INPUT_BINDING.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,indent=2))
