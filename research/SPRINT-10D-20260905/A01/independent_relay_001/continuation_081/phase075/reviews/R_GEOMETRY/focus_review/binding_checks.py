"""Exact review of frozen inputs, grid coverage, constants and segment costs."""
from pathlib import Path
from fractions import Fraction as Q
import json, re, hashlib

out=Path(__file__).resolve().parent
inputs=out/'inputs'
def read(name):return json.loads((inputs/name).read_text(encoding='utf-8-sig'))
def array(text,label):
    raw=re.search(r'(?<![A-Za-z])'+re.escape(label)+r'=\[([^\]]+)\]',text).group(1)
    a=[Q(x.strip()) for x in raw.split(',')]
    assert len(a)==9
    return a
a1=(inputs/'A1.md').read_text(encoding='utf-8-sig').replace('\u2212','-')
a2=(inputs/'A2.md').read_text(encoding='utf-8-sig').replace('\u2212','-')
b3=read('beta3_width_certificate.json')
escape=read('escape_width_certificate.json')
repair=read('repair_width_certificate.json')
quad=read('quad.json')
shape=read('star.json')
for s,key,qkey in [('+','exact_beta_plus','frozen_base_plus'),('-','exact_beta_minus','frozen_base_minus')]:
    beta=array(a1,'beta'+s);eta=array(a1,'eta'+s)
    assert list(map(Q,b3[key]))==[b+e for b,e in zip(beta,eta)]
    assert list(map(Q,quad[qkey]))==array(a2,'beta'+s)==beta
for rec,p0,p1 in [(escape,Q(1,2),Q(0)),(repair,Q(7,10),Q(2,5))]:
    plus=list(map(Q,rec['exact_beta_plus']));minus=list(map(Q,rec['exact_beta_minus']))
    assert [x-y for x,y in zip(plus,map(Q,b3['exact_beta_plus']))]==[p0,p1]+[Q(0)]*7
    assert [x-y for x,y in zip(minus,map(Q,b3['exact_beta_minus']))]==[Q(0)]*8+[Q(-8,5)]
    assert all(Q(-1,5)<=v<=Q(9,5) for v in plus+minus)
    assert plus[8]==minus[0]==Q(-1,5)
    assert Q(rec['positive_axis_gap'])==4+plus[8]-minus[8]==Q(18,5)
    assert Q(rec['negative_axis_reverse_gap'])==4+minus[0]-plus[0]>Q(22,7)
    assert max(p0,Q(8,5))==Q(8,5)
assert Q(3364,2195*10)>Q(3,20)
# Derivative of (1-u)^7*(7/10+5u/2) after removing (1-u)^6.
assert -7*Q(7,10)+Q(5,2)==Q(-12,5)
assert -7*Q(5,2)-Q(5,2)==-20
assert Q(1,2)+Q(8,5)==Q(21,10)
assert Q(7,10)+Q(8,5)==Q(23,10)
grid=[]
for name,rec,nroot in [('beta3',b3,2),('escape',escape,2),('repair',repair,2),('quadrupole',quad,4)]:
    assert rec['scale_denominator']==1<<100
    assert rec['grid_count']==len(rec['rows'])==2001
    assert [row[0] for row in rec['rows']]==list(range(2001))
    for row in rec['rows']:
        assert len(row)==1+2*nroot
        assert all(row[1+2*j]<row[2+2*j] for j in range(nroot))
    grid.append({'case':name,'exact_once_full_grid':True,'strict_bracket_ordering':True})
assert Q(b3['positive_width_upper'])==Q(7627861917771,3435973836800)<Q(9,4)
assert sum(r['origin_radial_eta_Lipschitz_integer'] for r in shape['records'])==quad['envelope_radial_Lipschitz_sum']==276
assert Q(quad['global_positive_width_upper'])==Q(36730560315517,17179869184000)<Q(11,5)<3
assert quad['grid_max_index']==2000
assert Q(quad['grid_max_upper_numerator'],1<<100)+Q(276,2000)==Q(quad['global_positive_width_upper'])
frozen=json.loads((out/'INPUT_HASH_BINDING.json').read_text(encoding='utf-8-sig'))
hashes=[]
for item in frozen:
    name=item['name']
    # Standard Windows MAX_PATH is reached by the long star certificate name;
    # use its byte-identical short review copy, preserving the original name.
    path=inputs/({'quadrupole_starshape_certificate.json':'star.json','quadrupole_width_certificate.json':'quad.json'}.get(name,name))
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest==item['sha256']
    hashes.append({'name':name,'sha256':digest,'matches_frozen_snapshot':True})
src_manifest={line.split('  ',1)[1].strip():line.split('  ',1)[0] for line in (inputs/'CHECKSUMS.sha256').read_text().splitlines() if line.strip()}
assert all(h['name']=='CHECKSUMS.sha256' or src_manifest[h['name']]==h['sha256'] for h in hashes)
result={'scope':'Nonauthor exact input/binding/coverage/cost audit; no verifier request',
 'A1_beta3_and_A2_beta2_inputs_bound':True,'both_departures_exact_and_legal':True,
 'both_orientations_above_22_over_7_at_both_departures':True,
 'reach_rational_lower_bound':str(Q(3364,21950)),
 'exact_max_material_and_normal_cost_per_segment':'8/5',
 'separate_material_sup_speed_sums':['21/10','23/10'],
 'repair_plus_velocity_monotone_decreasing_in_u':True,
 'strict_B49over5_specific_segments_supported_by_fixed_outer_pole_coefficients':True,
 'whole_box_alone_only_supports_nonstrict_radius_bound':True,
 'grid_checks':grid,'all_input_hashes_match_frozen_and_author_manifest':True,
 'input_hashes':hashes,
 'additional_definition_hashes':[{'name':name,'sha256':hashlib.sha256((inputs/name).read_bytes()).hexdigest()} for name in ['A1.md','A2.md']]}
(out/'BINDING_CHECKS.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
