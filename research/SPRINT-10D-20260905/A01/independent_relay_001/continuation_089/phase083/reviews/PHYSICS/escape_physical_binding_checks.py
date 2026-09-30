"""Independent exact geometry binding and final interval arithmetic only."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
OUT=Path(__file__).resolve().parent; ROOT=OUT.parent.parent; A2=ROOT/'tasks'/'A2'
files=[ROOT/'ESCAPE_CORRECTION.json', A2/'CERT_INPUTS_ESCAPE.json', A2/'EXACT_ESCAPE_STEP.json', A2/'PHYSICAL_NORM_ENCLOSURES_ESCAPE.json']
root,inputs,step,bounds=[json.loads(p.read_text(),parse_float=str) for p in files]
assert len(inputs)==6
betas=[list(map(F,z['beta'])) for z in inputs]
assert betas[-1]==list(map(F,root['beta_after']))
assert betas[-2]==list(map(F,root['beta_before']))
for j,b in enumerate(betas):
    assert all(F(-1,5)<=q<=F(9,5) for q in b)
    assert list(map(F,inputs[j]['plus']['control']))==b[:9]
    assert list(map(F,inputs[j]['minus']['control']))==b[9:]
delta=[x-y for x,y in zip(betas[-1],betas[-2])]
assert delta==[F(int(n),int(d)) for n,d in step['eta_numerator_denominator']]
assert step['source_sha256']==hashlib.sha256(files[0].read_bytes()).hexdigest()
def rational(q):return F(int(q['numerator']),int(q['denominator']))
records=bounds['records'];assert len(records)==6
checks=[]
for j,r in enumerate(records):
    assert r['case']==j
    lo=rational(r['physical_normalized_f_lower']); hi=rational(r['physical_normalized_f_upper'])
    err=rational(r['sum_f_error_upper'])
    assert err==sum((rational(s['f_error_upper']) for s in r['side_bounds']),F(0))
    assert lo==rational(r['trial_norm_lower'])-err
    assert hi==rational(r['trial_norm_upper'])+err
    assert 0<lo<=hi
    if j:
        previous=rational(records[j-1]['physical_normalized_f_lower'])
        decrement=previous-hi; asserted=bounds['checks'][j-1]
        assert asserted['from_case']==j-1 and asserted['to_case']==j
        assert decrement==rational(asserted['certified_absolute_decrease_lower'])>0
        assert asserted['strict_actual_decrease'] is True
        checks.append({'from':j-1,'to':j,'strict_decrement_lower':str(decrement)})
result={'scope':'Independent exact input binding and aggregation; continuous trial-wall certificate implementation separately audited by ANALYSIS.',
        'inputs':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files},'geometry_binding':'PASS',
        'all_six_endpoints_inside_frozen_box':True,'five_strict_interval_decreases':checks,
        'last_physical_interval':[str(rational(records[-1][key])) for key in ['physical_normalized_f_lower','physical_normalized_f_upper']],
        'physical_scaling':'Every far-field norm and decrement is divided by fixed original k.'}
(OUT/'escape_physical_binding_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
