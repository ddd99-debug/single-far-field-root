"""Read/hash source bindings; no numerical or native operation."""
from pathlib import Path
from hashlib import sha256
import json

here=Path(__file__).resolve().parent
relay=here.parents[1]
assert relay.name=='independent_relay_001'
names=[
 'continuation_006/shape_incidence_continuation/COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md',
 'continuation_006/shape_incidence_continuation/certify_complex_dipole.py',
 'continuation_006/shape_incidence_continuation/complex_dipole_certificate.json',
 'continuation_006/shape_incidence_continuation/CERTIFICATE_REPLAY.certificate.json',
 'continuation_006/second_order_independent_attack/HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md',
 'continuation_006/second_order_independent_attack/SECOND_ORDER_RANGE_AUDIT.md',
 'continuation_008/actual_bessel_symbol_attack/ACTUAL_BESSEL_SYMBOLS_v3.md',
 'continuation_007/physical_two_jet/PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md',
 'continuation_006/shape_incidence_continuation/FAR_FIELD_TOPOLOGY_ADDENDUM.md',
]
expected={
 names[0]:'7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11',
 names[4]:'b97a5ee872421dd6eb11edc417993307f53ae0ad650017310b975a25ccb58d49',
 names[5]:'a91253e626e5fb8b5ba34dfc1d0ab2ccd9bf376bbb3e4fa9349f8c8c6053fd65',
 names[6]:'9a448911dc743c859db28158b2dd1c2f57b93148ec1c3ec35baa762aa7e40968',
}
def rec(path):
    raw=path.read_bytes()
    return {'path':path.relative_to(relay).as_posix(),'bytes':len(raw),
            'sha256':sha256(raw).hexdigest()}
sources=[]
for name in names:
    item=rec(relay/name)
    if name in expected: assert item['sha256']==expected[name],item
    sources.append(item)
def new_json(name,obj):
    path=here/name
    assert not path.exists(),path
    path.write_bytes((json.dumps(obj,indent=2)+'\n').encode('utf-8'))
new_json('SOURCE_BINDING.json',{'kind':'complete carrying source bytes; no verdict premise',
    'sources':sources,'new_numerical_or_native_run':False,
    'linear_path_obstruction_used_as_existence_premise':False})
files=['PROOF.md','STATEMENT.md','SOURCE_AND_SCOPE.md','SOURCE_BINDING.json',
       'AUTHORING_FAILURE.md','freeze_packet.py']
new_json('FREEZE_MANIFEST.json',{'date':'2026-09-09',
    'status':'author-frozen complete curved-incident construction; no native called here',
    'files':[rec(here/name) for name in files],'carrying_sources':sources,
    'self_hash_excluded':True,'original_goal_completed':False})
print(json.dumps({name:rec(here/name) for name in ['PROOF.md','STATEMENT.md','FREEZE_MANIFEST.json']},indent=2))
