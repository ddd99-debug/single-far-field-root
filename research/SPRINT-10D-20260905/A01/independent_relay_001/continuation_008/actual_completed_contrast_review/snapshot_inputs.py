from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
base=Path(__file__).resolve().parent
relay=base.parents[1]
mapping={
'angular_draft.md':'continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/ANGULAR_SYMBOL_CLOSURE.md',
'actual_draft.md':'continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/ACTUAL_COMPLETED_CONTRAST.md',
'statement_draft.md':'continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/STATEMENT.md',
'author_exact_angular_checks.py':'continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/exact_angular_checks.py',
'author_exact_angular_checks.json':'continuation_008/actual_endpoint_attack/final_contrast/completed_sector_transfer/exact_angular_checks.json',
'COMPLETED_SECTOR_TRANSFER.md':'continuation_008/completed_transfer_interface/COMPLETED_SECTOR_TRANSFER.md',
'DERIVATIVE_COROLLARY.md':'continuation_008/completed_transfer_interface/DERIVATIVE_COROLLARY.md',
'ACTUAL_BESSEL_SYMBOLS_v3.md':'continuation_008/actual_bessel_symbol_attack/ACTUAL_BESSEL_SYMBOLS_v3.md',
'FIRST_ENDPOINT_COEFFICIENTS.md':'continuation_008/actual_bessel_symbol_attack/FIRST_ENDPOINT_COEFFICIENTS.md',
'FIRST_BORN_ACTUAL_REDUCTION.md':'continuation_008/actual_endpoint_attack/final_contrast/FIRST_BORN_ACTUAL_REDUCTION.md',
'LOCALIZED_ACTUAL_OUTPUT_REPRESENTATION.md':'continuation_008/actual_endpoint_attack/LOCALIZED_ACTUAL_OUTPUT_REPRESENTATION.md',
'IDEAL_CUBIC_SECTOR_WATSON.md':'continuation_008/ideal_cubic_sector/IDEAL_CUBIC_SECTOR_WATSON.md',
'COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md':'continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md',
'SECOND_ORDER_RANGE_AUDIT.md':'continuation_006/second_order_independent_attack/SECOND_ORDER_RANGE_AUDIT.md',
'TRIPLE_FACTORIAL_DECOMPOSITION.md':'continuation_006/actual_noncancellation_followup/TRIPLE_FACTORIAL_DECOMPOSITION.md',
}
rows=[]
dest=base/'snapshots';dest.mkdir(parents=True,exist_ok=True)
for name,relative in mapping.items():
    source=relay/relative
    b=source.read_bytes();b.decode('utf-8-sig')
    out=dest/name
    if out.exists():raise RuntimeError(out)
    out.write_bytes(b)
    rows.append({'source':relative,'snapshot':out.relative_to(base).as_posix(),
                 'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
target=base/'SNAPSHOT_BINDING.json'
if target.exists():raise RuntimeError(target)
target.write_text(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),
 'status':'Author assembly snapshot before final freeze; later final bytes must be compared.',
 'files':rows},indent=2)+'\n',encoding='utf-8')
replay=base/'replay';replay.mkdir(exist_ok=True)
(replay/'exact_angular_checks.py').write_bytes((dest/'author_exact_angular_checks.py').read_bytes())
print(json.dumps(rows[:5],indent=2))
