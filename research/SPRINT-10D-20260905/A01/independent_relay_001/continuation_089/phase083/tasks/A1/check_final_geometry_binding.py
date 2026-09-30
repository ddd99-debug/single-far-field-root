"""Exact cross-binding of the parent-selected departure; no floating comparison."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
p=Path(__file__).resolve().parent;a2=p.parent/'A2'
paths=[a2/'REFINED_ESCAPE_BEFORE.json',a2/'REFINED_LARGER_RESPONSE.json',a2/'EXACT_LARGER_STEP.json']
old,new,st=[json.loads(x.read_text(encoding='utf-8')) for x in paths]
eta=[];bounds={}
for side in ['plus','minus']:
    b=[F(str(x)) for x in old[side]['control']]
    n=[F(str(x)) for x in new[side]['control']]
    assert len(b)==len(n)==9
    assert all(F(-1,5)<=x<=F(9,5) for x in b+n)
    e=[v-u for u,v in zip(b,n)];eta+=e
    d=[4*(e[i+1]-e[i]) for i in range(8)]
    dd=[14*(e[i+2]-2*e[i+1]+e[i]) for i in range(7)]
    bounds[side]={'eta_linf_bound':str(max(map(abs,e))),'eta_dmu_bound':str(max(map(abs,d))),'eta_ddmu_bound':str(max(map(abs,dd))),'great_circle_second_derivative_bound':str(max(map(abs,dd))+max(map(abs,d)))}
assert eta==[F(int(x),int(y)) for x,y in st['eta']]
pos=4+F(str(new['plus']['control'][8]))-F(str(new['minus']['control'][8]))
neg=4+F(str(new['minus']['control'][0]))-F(str(new['plus']['control'][0]))
assert pos==F(st['positive_axis_width']) and neg==F(st['negative_axis_width'])
record={'scope':'Exact coefficient/endpoints binding for selected width-4 departure; full geometric admissibility uses the established Bernstein-box theorem.','eta_matches_A2_exact_step':True,'coefficient_segment_in_frozen_box':True,'maximum_coefficient_speed':str(max(map(abs,eta))),'positive_axis_width':str(pos),'negative_axis_width':str(neg),'widths_exceed_pi_via_pi_less_than_22_over_7':pos>F(22,7) and neg>F(22,7),'control_bounds':bounds,'input_sha256':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in paths}}
(p/'FINAL_GEOMETRY_BINDING.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))
