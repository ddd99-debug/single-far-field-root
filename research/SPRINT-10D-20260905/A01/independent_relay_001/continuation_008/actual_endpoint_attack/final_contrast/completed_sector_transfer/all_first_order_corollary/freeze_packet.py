"""Bind the complete existing sources; write only this new corollary packet."""
from pathlib import Path
from hashlib import sha256
import json

here=Path(__file__).resolve().parent
relay=here.parents[4]
assert relay.name=='independent_relay_001'
parent=here.parent

def rec(path):
    raw=path.read_bytes()
    return {'path':path.relative_to(relay).as_posix(),
            'bytes':len(raw),'sha256':sha256(raw).hexdigest()}

new_sources=[
 'continuation_006/second_order_independent_attack/HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md',
 'continuation_007/physical_two_jet/PHYSICAL_TWO_JET_EQUIVALENCE_FROZEN.md',
 'continuation_006/shape_incidence_continuation/FAR_FIELD_TOPOLOGY_ADDENDUM.md',
 'continuation_007/verification/M39_actual_second_order_far_field_equivalence/proof.md',
]
submitted=(relay/new_sources[3]).read_text(encoding='utf-8')
physical=(relay/new_sources[1]).read_text(encoding='utf-8')
assert submitted.startswith(physical), 'M39 submitted proof does not begin with the complete frozen physical proof'
base_binding=json.loads((parent/'SOURCE_BINDING.json').read_text(encoding='utf-8'))
records=[]
seen=set()
for old in base_binding['sources']:
    item=rec(relay/old['path'])
    assert item==old,(item,old)
    records.append(item); seen.add(item['path'])
for path in [parent/'ACTUAL_COMPLETED_CONTRAST.md',parent/'ANGULAR_SYMBOL_CLOSURE.md',
             parent/'STATEMENT.md',parent/'SOURCE_BINDING.json',parent/'FREEZE_MANIFEST.json']:
    item=rec(path)
    if item['path'] not in seen: records.append(item); seen.add(item['path'])
for name in new_sources:
    item=rec(relay/name)
    if item['path'] not in seen: records.append(item); seen.add(item['path'])

def write_new(name, data):
    path=here/name
    assert not path.exists(),path
    path.write_bytes((json.dumps(data,indent=2)+'\n').encode('utf-8'))

write_new('SOURCE_BINDING.json',{'kind':'complete carrying source bytes, not verdict premises',
    'sources':records,'M39_normalized_prefix_check':True,
    'prefix_meaning':'read_text normalizes line endings; original bytes are separately hashed',
    'new_numerical_or_native_run':False})
files=['PROOF.md','STATEMENT.md','SOURCE_AND_SCOPE.md','SOURCE_BINDING.json','freeze_packet.py']
write_new('FREEZE_MANIFEST.json',{'date':'2026-09-09',
    'status':'author-frozen complete all-first-order corollary; no native called here',
    'files':[rec(here/name) for name in files],
    'carrying_sources':records,'self_hash_excluded':True,
    'original_goal_completed':False})
print(json.dumps({name:rec(here/name) for name in ['PROOF.md','STATEMENT.md','FREEZE_MANIFEST.json']},indent=2))
