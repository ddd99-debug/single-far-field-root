"""Reviewer-owned exact binding and pole-departure tests; no model calls."""
from pathlib import Path
from fractions import Fraction as Q
import json, re, hashlib

out=Path(__file__).resolve().parent
phase=out.parents[1]
cert=json.loads((phase/'tasks/C2/radial_width_certificate.json').read_text())
frozen=(phase.parent/'phase_074/SUBMITTED_STATEMENT_REQ2.md').read_text(encoding='utf-8-sig')
bp=[Q(x) for x in cert['exact_beta_plus']]
bm=[Q(x) for x in cert['exact_beta_minus']]
for sign, vals in [('+',bp),('-',bm)]:
    raw=re.search(r'beta'+re.escape(sign)+r'\^2=\[([^\]]+)\]',frozen).group(1)
    assert vals==[Q(x.strip()) for x in raw.split(',')]
rows=cert['rows']
assert [row[0] for row in rows]==list(range(2001))
assert all(pl<pu and ml<mu for j,pl,pu,ml,mu,bound in rows)
assert cert['scale_denominator']==1<<100
assert Q(185000,841)<220
assert Q(29,5)-2-Q(16,1)/Q(29,5)==Q(151,145)
assert Q(29,5)**2/(22*Q(22,7)**2)>Q(3,20)
ep=[Q(-6159317,125000000),Q(202073909,500000000)]+[Q(0)]*7
em=[Q(0),Q(-6777881,1000000000)]+[Q(0)]*5+[Q(-356188033,500000000),Q(0)]
b3p=[a+b for a,b in zip(bp,ep)]
b3m=[a+b for a,b in zip(bm,em)]
endp=b3p[:];endm=b3m[:]
endp[0]+=Q(1,2);endm[8]-=Q(8,5)
assert all(Q(-1,5)<=b<=Q(9,5) for v in [bp,bm,b3p,b3m,endp,endm] for b in v)
north=4+endp[8]-endm[8]
south=4+endm[0]-endp[0]
assert north==Q(18,5)
assert south==Q('3.38714675663511271')
assert min(north,south)>Q(22,7)
assert max(map(abs,ep+em))==Q(356188033,500000000)
assert Q(9,5)+2+max(map(abs,ep+em))==Q(2256188033,500000000)
assert Q(151,300)/Q(49,5)==Q(151,2940)
binding=json.loads((phase/'reviews/FIRST_ROUND_INPUT_BINDING.json').read_text())
hashes=[]
for item in binding['files']:
    if item['path'].startswith('tasks/C2/') or item['path']=='tasks/A1/STATEMENT.md':
        actual=hashlib.sha256((phase/item['path']).read_bytes()).hexdigest()
        assert actual==item['sha256'], item['path']
        hashes.append({'path':item['path'],'sha256':actual,'matches_frozen_binding':True})
record={
 'test_scope':'Exact input/grid/geometry/pole checks only; no PDE equality or endpoint certificate',
 'beta2_strings_match_immutable_phase074':True,
 'grid_complete_exactly_once':True,
 'all_bracket_endpoints_strictly_ordered':True,
 'radial_Lipschitz_arithmetic_valid':True,
 'A1_box_membership_and_material_costs_valid':True,
 'proposed_departure_from_beta3':{
  'plus_j0':str(endp[0]),'minus_j8':str(endm[8]),
  'positive_width_lower_bound_at_north_pole':str(north),
  'negative_width_lower_bound_at_south_pole':str(south),
  'both_strictly_greater_than_22_over_7':True,
  'box_convexity_certifies_whole_line_segment':True,
  'realizability_or_response_asserted':False},
 'normal_cost_ratio':str(Q(151,2940)),
 'box_boundary_wording_countertest':{
  'all_coefficients':'9/5','center':'2 e3','direction':'e3',
  'exact_origin_radius':'49/5','strict_radius_claim_false':True,
  'nonstrict_radius_bound_sufficient':True},
 'input_hash_binding':hashes}
(out/'EXACT_REVIEW_TESTS.json').write_text(json.dumps(record,indent=2))
print(json.dumps(record,indent=2))
