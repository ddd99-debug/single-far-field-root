"""Independent exact geometry binding for selected case4 -> width4 -> post route."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
OUT=Path(__file__).resolve().parent; ROOT=OUT.parent.parent; A2=ROOT/'tasks'/'A2'
names=['tasks/A2/FROZEN_ENDPOINTS.json','ESCAPE4_CORRECTION.json','POST_LARGER_CORRECTION.json',
       'tasks/A2/EXACT_LARGER_STEP.json','tasks/A2/EXACT_POST_STEP.json',
       'tasks/A2/LARGER_CERT_INPUTS.json','tasks/A2/POST_CERT_INPUTS.json']
old,large,post,large_step,post_step,large_inputs,post_inputs=[json.loads((ROOT/n).read_text(),parse_float=str) for n in names]
beta=lambda x:list(map(F,x))
old_b=[beta(x['beta']) for x in old]
assert len(old_b)==5
base,big,after=beta(large['beta_before']),beta(large['beta_after']),beta(post['after_beta'])
assert base==old_b[-1] and beta(post['before_beta'])==big
assert [beta(x['beta']) for x in large_inputs]==[base,big]
assert [beta(x['beta']) for x in post_inputs]==[big,after]
for r in large_inputs+post_inputs+[large['new_response'],post['new_response']]:
    b=beta(r['beta']);assert all(F(-1,5)<=x<=F(9,5) for x in b)
    assert beta(r['plus']['control'])==b[:9] and beta(r['minus']['control'])==b[9:]
assert beta(large['new_response']['beta'])==big and beta(post['new_response']['beta'])==after
route=old_b+[big,after]
costs=[]
for a,b in zip(route,route[1:]):
    assert all(F(-1,5)<=v<=F(9,5) for v in a+b)
    costs.append(max(abs(x-y) for x,y in zip(a,b)))
for s,a,b,src in [(large_step,base,big,'ESCAPE4_CORRECTION.json'),(post_step,big,after,'POST_LARGER_CORRECTION.json')]:
    eta=[x-y for x,y in zip(b,a)]
    assert eta==[F(int(n),int(d)) for n,d in s['eta']]
    assert max(map(abs,eta))==F(s['cost'])
    assert s['source_sha256']==hashlib.sha256((ROOT/src).read_bytes()).hexdigest()
    assert 4+b[8]-b[17]==F(s['positive_axis_width'])==4
    assert 4+b[9]-b[0]==F(s['negative_axis_width'])==F(20000000000000001,5000000000000000)
assert costs[-2]==2 and costs[-1]==F(817663844506709,2000000000000000)
result={'scope':'Exact selected-route geometry and cost, independently reconstructed from frozen decimal inputs; no physical norm certificate inferred.',
        'input_hashes':{n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names},
        'selected_route':'baseline -> four old finite steps -> width4 endpoint -> one post-update endpoint; width3.2 is a separate side branch.',
        'endpoint_count':len(route),'step_count':len(costs),'all_endpoints_and_segments_in_same_convex_box':True,
        'exact_step_parameter_speed_bounds':[str(x) for x in costs],
        'exact_cumulative_parameter_speed_bound':str(sum(costs,F(0))),
        'last_two_positive_axis_widths':'4','last_two_negative_axis_widths':'20000000000000001/5000000000000000',
        'both_widths_exceed_pi':True,'physical_units':'All widths, displacements and cumulative speeds divide by original fixed k.',
        'geometry_return':'Previously checked whole-family reach, support, origin radial normal, connected exteriors, exclusive balls and distinctness remain valid.',
        'limitation':'No sufficient spectral, equality or continued-contraction conclusion follows from these width lower bounds.'}
(OUT/'final_route_geometry_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
