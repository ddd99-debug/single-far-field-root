from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT=Path(__file__).resolve().parent
RELAY=OUT.parent.parent
assert OUT.name=='canonical_growth_attack' and OUT.parent.name=='.runtime'
def info(raw):
    return {'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
def save(name,obj):
    target=OUT/name
    assert target.parent.resolve()==OUT and not target.exists()
    target.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
rows=[
    ('.runtime/next_global_attack/CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md',None,
     'Complete initial source read; revised Sections 6-7 finite-jet gate subsequently read'),
    ('.runtime/next_global_attack/CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY_V1_MISSING_FINITE_JET_GATE.md',None,
     'Preserved initial historical source; not authoritative for general mixed-jet quantifiers'),
    ('continuation_009/analytic_gauge_precheck/PROOF.md',
     '3e547fdbcd80af2aa9e95b8e48c79ad32ec09e8ed0ba36076d9f43a5522e463d',
     'Complete analytic canonical family proof; earlier author contribution disclosed'),
    ('continuation_008/third_order_attack/FINITE_ORDER_REALIZATION.md',
     'd970b94fd797fc595a023d5809c8b273c5ab77813f99938eb6d24081237d00b0',
     'Exact fixed canonical support, degree-n full load and radial interpolation'),
    ('continuation_008/third_order_attack/PROOF.md',
     'c0d6043285cafe9310278588a39539326a84e924e116fb82f3273104a773847e',
     'Actual cubic seed; whole third-order interpolation correction retained'),
    ('continuation_008/curved_incident_test/PROOF.md',
     '47ac819630a233ad47139d62344896cf1d644ca5f819cd8d083daf9aae6b7fab',
     'Actual quadratic seed and total versus incident radial normalization'),
    ('continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md',
     '7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11',
     'Actual first field azimuthal orders zero and two'),
    ('continuation_008/verification/M48_finite_order_realization_and_entire_space_countertests/proof.md',
     '3b133ba1f8296a2cfdf2080db3a544ff746b7cb11ad8032f118139a4fd4bc41b',
     'Complete carrying input available for next full native mathematical task; no replay'),
]
records=[]
checks=[]
for rel,expected,role in rows:
    p=RELAY/rel
    raw=p.read_bytes()
    stable=raw==p.read_bytes()
    row={'source':rel,**info(raw),'role':role,'stable_read':stable,'expected_sha256':expected}
    records.append(row)
    checks.append({'check':rel,'passed':stable and (expected is None or row['sha256']==expected)})
    if rel==rows[0][0]:
        target=OUT/'OBSERVED_CAUCHY_RANGE_AND_PARAMETER_DICHOTOMY.md'
        assert not target.exists()
        target.write_bytes(raw)
passed=all(x['passed'] for x in checks)
save('SOURCE_BINDING.json',{'observed_at_utc':datetime.now(timezone.utc).isoformat(),
    'sources':records,'checks':checks,'all_checks_pass':passed,
    'new_native_request':False,'numerical_experiment':False,
    'source_writes':False,'original_goal_status':'UNRESOLVED'})
assert passed
files={p.name:info(p.read_bytes()) for p in sorted(OUT.iterdir()) if p.is_file()}
save('FREEZE_MANIFEST.json',{'frozen_at_utc':datetime.now(timezone.utc).isoformat(),
    'scope':'Actual highest-azimuthal recurrence, analytic diagonal and a separate outgoing-singularity countertest',
    'status':'NEW_PRIVATE_COMPLETE_DERIVATION_NOT_FRESH_VERIFIED',
    'actual_common_entire_radius':'NOT_DETERMINED',
    'actual_lower_bound':'NOT_PROVED',
    'files':files,'all_source_bindings_pass':passed,
    'actions':{'native':False,'numerical':False,'Git':False,'B':False,
               'publication':False,'installation':False,'recursive_worker':False}})
out=OUT/'CHECKSUMS.sha256'
assert not out.exists()
out.write_text('\n'.join(info(p.read_bytes())['sha256']+'  '+p.name
    for p in sorted(OUT.iterdir()) if p.is_file())+'\n',encoding='ascii')
print(json.dumps({'status':'FROZEN','all_checks_pass':passed,
    'statement':info((OUT/'STATEMENT.md').read_bytes()),
    'main_proof':info((OUT/'HIGHEST_AZIMUTHAL_CHANNEL.md').read_bytes()),
    'countertest':info((OUT/'OUTGOING_DIAGONAL_COUNTERTEST.md').read_bytes()),
    'manifest':info((OUT/'FREEZE_MANIFEST.json').read_bytes())},indent=2))
