from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
base=Path(__file__).resolve().parent
relay=base.parents[1]
sources=[
'continuation_008/curved_incident_test/PROOF.md',
'continuation_008/curved_incident_test/STATEMENT.md',
'continuation_008/curved_incident_test/SOURCE_BINDING.json',
'continuation_008/curved_incident_test/FREEZE_MANIFEST.json',
'continuation_008/third_order_attack/PROOF.md',
'continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md',
'continuation_006/second_order_independent_attack/HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md',
'continuation_006/second_order_independent_attack/SECOND_ORDER_RANGE_AUDIT.md',
'continuation_008/actual_bessel_symbol_attack/ACTUAL_BESSEL_SYMBOLS_v3.md',
'continuation_007/physical_two_jet/PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md']
rows=[]
for i,rel in enumerate(sources):
    source=relay/rel;b=source.read_bytes();b.decode('utf-8-sig')
    out=base/'snapshots'/f'{i:02d}_{source.parent.name}_{source.name}'
    out.parent.mkdir(exist_ok=True)
    if out.exists():raise RuntimeError(out)
    out.write_bytes(b)
    rows.append({'source':rel,'snapshot':out.relative_to(base).as_posix(),
                 'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
out=base/'INITIAL_BINDING.json'
if out.exists():raise RuntimeError(out)
out.write_text(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),
 'status':'Curved incident proof frozen; third-order proof initial complete read, final freeze to check.',
 'files':rows},indent=2)+'\n',encoding='utf-8')
print(json.dumps(rows[:5],indent=2))
