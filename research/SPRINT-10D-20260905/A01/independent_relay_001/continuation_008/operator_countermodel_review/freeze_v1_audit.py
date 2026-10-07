"""Freeze only the fully reviewed four-weight v1 and its preserved initial design."""
from pathlib import Path
from datetime import datetime, timezone
from hashlib import sha256
import json

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'operator_countermodel'
assert not (HERE/'FREEZE_MANIFEST.json').exists()
snap=HERE/'snapshots_v1'
snap.mkdir(exist_ok=True)
records=[]
for name in ('proof.md','STATEMENT.md'):
    path=SOURCE/name
    data=path.read_bytes()
    target=snap/name
    assert not target.exists()
    target.write_bytes(data)
    records.append({'source':str(path),'bytes':len(data),'sha256':sha256(data).hexdigest(),
                    'snapshot':target.relative_to(HERE).as_posix()})
proof=(SOURCE/'proof.md').read_text(encoding='utf-8')
assert 'Fix θ=π/6' in proof and 'H=I+zP₀' in proof
assert 'w₃=1−t²+s' in proof and 'ε=1/100' in proof
assert '−2ab/(4π)<0' in proof
for row in records:
    assert sha256(Path(row['source']).read_bytes()).hexdigest()==row['sha256']
stamp=datetime.now(timezone.utc).isoformat()
index=f'''# Frozen v1 independent operator review

Frozen at {stamp}.

No material mathematical defect was found in the complete four-weight
v1 theorem, including distribution nullspaces, the unique matching
direction, reciprocal optical identities, nonzero individual columns,
joint rank three and all fixed smooth-norm local lower bounds.

The complete author proof was read and is bound to SHA-256
`{records[0]['sha256']}`; the complete statement is bound to
`{records[1]['sha256']}`.

- `AUTHOR_PROOF_AUDIT.md` is the full final author-source audit, including
  the individual-column spectral-sector proof and focused primary-source check.
- `FOUR_WEIGHT_INDEPENDENT_CHECK.md` contains the full independent core derivation.
- `INITIAL_THREE_WEIGHT_REVIEW.md` preserves the initial design and its
  actual joint first-order limitation; it was not silently overwritten.

This review is independent of the author proof, with the exchanged
formula checks and the initial-design finding explicitly disclosed.
It is not a native-verifier verdict. It makes no statement about the
proposed later negative-phase v2, which is outside this freeze.
Neither version is asserted to realize a physical obstacle. The
original coefficient-one plane-wave obstacle Goal remains unresolved.
'''
(HERE/'AUDIT.md').write_text(index,encoding='utf-8')
files=[]
for path in sorted(HERE.rglob('*')):
    if path.is_file():
        data=path.read_bytes()
        files.append({'path':path.relative_to(HERE).as_posix(),'bytes':len(data),
                      'sha256':sha256(data).hexdigest()})
record={'frozen_at_utc':stamp,'version':'four-weight positive-phase v1',
        'reviewer':'/root/azimuthal_audit',
        'finding':'No material mathematical defect found in the specified abstract operator theorem.',
        'initial_three_weight_limitation_preserved':True,
        'no_physical_obstacle_realization':True,'original_goal':'UNRESOLVED',
        'author_sources_unchanged':True,'new_native_requests':0,
        'later_negative_phase_v2_not_reviewed_here':True,
        'sources':records,'files':files}
manifest=HERE/'FREEZE_MANIFEST.json'
manifest.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
all_files=files+[{'path':manifest.name,'sha256':sha256(manifest.read_bytes()).hexdigest()}]
checks=HERE/'CHECKSUMS.sha256'
checks.write_text(''.join(f"{r['sha256']}  {r['path']}\n" for r in all_files),encoding='utf-8')
for line in checks.read_text(encoding='utf-8').splitlines():
    digest,name=line.split('  ',1)
    assert sha256((HERE/name).read_bytes()).hexdigest()==digest
print(json.dumps({'frozen_at_utc':stamp,'author_sources':records,
                  'hashes':{n:sha256((HERE/n).read_bytes()).hexdigest() for n in
                            ['AUDIT.md','AUTHOR_PROOF_AUDIT.md','FOUR_WEIGHT_INDEPENDENT_CHECK.md',
                             'INITIAL_THREE_WEIGHT_REVIEW.md','FREEZE_MANIFEST.json','CHECKSUMS.sha256']}},indent=2))
