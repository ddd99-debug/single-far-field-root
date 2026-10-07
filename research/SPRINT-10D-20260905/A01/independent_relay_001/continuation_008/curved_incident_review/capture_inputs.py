from pathlib import Path
from datetime import datetime, timezone
import hashlib,json

here=Path(__file__).resolve().parent
relay=here.parents[1]
sources=[
 ('author_PROOF.draft.md','continuation_008/curved_incident_test/PROOF.md','Complete current draft read'),
 ('M33_COMPLEX_FIRST_ORDER.md','continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md','Complete proof re-read'),
 ('M36_PAIRED_BLOCK.md','continuation_007/outer_second_order_block/COMPLETE_PAIRED_BLOCK_AND_TWO_JET.md','Complete proof re-read; resonance cross-check'),
 ('M39_PHYSICAL_TWO_JET.md','continuation_007/physical_two_jet/PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md','Complete proof re-read; exact DtN and shape argument'),
 ('M39_COLLAR_SUPPLEMENT.md','continuation_007/physical_two_jet_hostile_review/COLLAR_AND_STRONG_TAYLOR_SUPPLEMENT.md','Complete supplement re-read; reviewer authored earlier'),
 ('HOMOGENEOUS_KERNEL.md','continuation_006/second_order_independent_attack/HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md','Complete proof re-read; only unconditional transfer signs are used here'),
 ('ACTUAL_BESSEL_SYMBOLS_v3.md','continuation_008/actual_bessel_symbol_attack/ACTUAL_BESSEL_SYMBOLS_v3.md','Earlier reviewer-authored complete proof; normalized fixed-radius limits used'),
]
rows=[]
for name,source,scope in sources:
    raw=(relay/source).read_bytes();dest=here/'source_snapshots'/name
    dest.parent.mkdir(parents=True,exist_ok=True)
    assert not dest.exists(),str(dest)
    dest.write_bytes(raw)
    rows.append({'source':source,'snapshot':dest.relative_to(here).as_posix(),'bytes':len(raw),
                 'sha256':hashlib.sha256(raw).hexdigest(),'review_scope':scope})
for name in ('certify_complex_dipole.py','complex_dipole_certificate.json'):
    p=relay/'continuation_006/shape_incidence_continuation'/name;raw=p.read_bytes()
    rows.append({'source':p.relative_to(relay).as_posix(),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),
        'review_scope':'Existing carrying finite certificate/source hash rechecked; not replayed in this bounded review'})
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'/root/azimuthal_audit',
 'disclosure':'Prior author of M33 and Bessel symbols and prior reviewer/author of collar supplement; independent reviewer of this new curved-incident construction, not history-blind of dependencies',
 'sources':rows}
p=here/'INITIAL_SOURCE_BINDINGS.json';assert not p.exists()
p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'observed_utc':out['observed_utc'],'sources':len(rows),'author_proof_sha256':rows[0]['sha256']}))
