"""Nonauthor minimal-fixture, embedded-proof and exact outer-bound checks."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
OUT=Path(__file__).resolve().parent; A2=OUT.parent.parent/'tasks'/'A2'
def read(n):return json.loads((A2/n).read_text(encoding='utf-8'),parse_float=str)
fixture=read('RETAINED_FROZEN_ENDPOINTS.json')
large=read('LARGER_CERT_INPUTS.json');post=read('POST_CERT_INPUTS.json')
sources=[large[0],large[1],post[1]]
for j,(a,b) in enumerate(zip(fixture,sources)):
    assert a['case']==j and a['beta']==b['beta']
    for side in ['plus','minus']:
        assert a[side+'_control']==b[side]['control']
        assert a[side]['coeffs']==b[side]['coeffs']
        assert len(a[side]['coeffs'])==97
proof=(A2/'RETAINED_PROOF.md').read_text(encoding='utf-8')
embedded=['PROOF.md','RETAINED_STATEMENT.md','RETAINED_FROZEN_ENDPOINTS.json',
          'RETAINED_reproduce_wall.py','RETAINED_reproduce_norms.py','RETAINED_reproduce_aggregate.py',
          'TRACE_REFINED_P512_00.json','TRACE_LARGER_P512_01.json','TRACE_POST_P512_01.json',
          'ALL_ANGLE_NORMS_LARGER.json','ALL_ANGLE_NORMS_POST.json',
          'PHYSICAL_NORM_ENCLOSURES_LARGER_P512.json','PHYSICAL_NORM_ENCLOSURES_POST_P512.json']
for name in embedded:assert (A2/name).read_text(encoding='utf-8').strip() in proof
binding=read('RETAINED_PROOF_INPUT_BINDING.json')
for name,digest in binding['hashes'].items():assert hashlib.sha256((A2/name).read_bytes()).hexdigest()==digest
assert hashlib.sha256((A2/'PROOF.md').read_bytes()).hexdigest()==binding['preserved_old_proof_sha256']
fraction=lambda q:F(int(q['numerator']),int(q['denominator']))
fields=read('PHYSICAL_NORM_ENCLOSURES_LARGER_P512.json')['records']+[read('PHYSICAL_NORM_ENCLOSURES_POST_P512.json')['records'][1]]
coarse=[(F(36307,200),F(72617,400)),(F(450429,2500),F(1802631,10000)),(F(1786057,10000),F(1787143,10000))]
for record,(lo,hi) in zip(fields,coarse):
    assert lo<fraction(record['physical_f_lower'])<fraction(record['physical_f_upper'])<hi
assert coarse[0][0]>coarse[1][1] and coarse[1][0]>coarse[2][1]
costs=list(map(F,binding['step_costs']))
assert len(costs)==6 and sum(costs,F(0))==F(binding['total_cost'])==F(8454811863307847,2000000000000000)
result={'scope':'Independent exact packaging/fixture/statement bounds only; physical proof and continuous interval code have separate textual audits.',
        'input_hashes':{n:hashlib.sha256((A2/n).read_bytes()).hexdigest() for n in ['RETAINED_STATEMENT.md','RETAINED_PROOF.md','RETAINED_FROZEN_ENDPOINTS.json','RETAINED_PROOF_INPUT_BINDING.json']},
        'minimal_fixture_matches_full_selected_trials':True,'all_embedded_text_blocks_match':embedded,
        'all_binding_hashes_match':True,'coarse_statement_bounds_strictly_enclose_actual_intervals':True,
        'selected_six_step_cost':str(sum(costs,F(0)))}
(OUT/'retained_packet_binding_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
