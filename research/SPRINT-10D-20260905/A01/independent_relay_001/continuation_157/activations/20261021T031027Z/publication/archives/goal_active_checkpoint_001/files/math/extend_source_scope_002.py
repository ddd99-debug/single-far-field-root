"""Add actually read coordinator sources; preserve first reading-ledger snapshot."""
from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent;R=O.parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
old=O/'SOURCE_USE_LEDGER.json';rec=json.loads(old.read_text())
rec['preceding_ledger_sha256']=sha(old)
names=['SOURCE_REPRESENTATION_REPAIR_003.md','FULL_BOX_RESIDUAL_CHEBYSHEV_PLAN_004.md',
       'WEIGHTED_NODE_MAX_BOUND_005.md','PHYSICAL_POINT_KERNEL_BOUND_006.md',
       'PHYSICAL_POINT_KERNEL_CHECK_006.json','check_physical_kernel_006.py',
       'FULL_BOX_POINT_DOMAINS_007.md']
for n in names:
    p=R/'data/c157.coordinator'/n
    rec['sources'].append(dict(path='data/c157.coordinator/'+n,sha256=sha(p),bytes=p.stat().st_size,
        actual_mathematical_read_scope='FULL; actually consumed in this author context, not inferred from hash restoration',
        application='Same-route approximation or exact certificate bounds; coordinator is coauthor, not independent reviewer'))
rec['scope_extension']='All original mandatory mathematical reads remain as recorded; new coordinator proofs checked in full.'
(O/'SOURCE_USE_LEDGER_002.json').write_text(json.dumps(rec,indent=2),encoding='utf8')
print(json.dumps(dict(sources=len(rec['sources']),prior_preserved=True)))
