"""Exact independent P512 response input binding and PDE-error aggregation."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,sys
OUT=Path(__file__).resolve().parent; A2=OUT.parent.parent/'tasks'/'A2'
kind=sys.argv[1];assert kind in ['larger','post']
spec={'larger':('LARGER_CERT_INPUTS.json','ALL_ANGLE_NORMS_LARGER.json','PHYSICAL_NORM_ENCLOSURES_LARGER_P512.json',['TRACE_REFINED_P512_00.json','TRACE_LARGER_P512_01.json']),
      'post':('POST_CERT_INPUTS.json','ALL_ANGLE_NORMS_POST.json','PHYSICAL_NORM_ENCLOSURES_POST_P512.json',['TRACE_LARGER_P512_01.json','TRACE_POST_P512_01.json'])}[kind]
seen={}
def read(name):
    p=A2/name;seen[name]=hashlib.sha256(p.read_bytes()).hexdigest()
    return json.loads(p.read_text(),parse_float=str)
fixture,norms,actual=map(read,spec[:3]);norms=norms['records']
def bd(v,s):return F(int(v[s+'_num']),1<<v['denominator_power_two'])
def frac(v):return F(int(v['numerator']),int(v['denominator']))
rows=[]
for j,name in enumerate(spec[3]):
    tr=read(name);assert tr['dyadic_bits']==512 and tr['cells']==512 and tr['jet_order']==20
    source=read(tr['source'])[tr['case']]
    assert source['beta']==fixture[j]['beta'] and source['L']==fixture[j]['L']==96
    for side in ['plus','minus']:
        assert source[side]['control']==fixture[j][side]['control']
        assert source[side]['coeffs']==fixture[j][side]['coeffs']
    assert norms[j]['case']==actual['records'][j]['case']==j
    error=F(0)
    for s,out_s in zip(tr['records'],actual['records'][j]['side_bounds']):
        assert s['side']==out_s['side'] and s['M']==96
        q=bd(s['whole_wall_L2_upper'],'hi'); g=bd(s['whole_wall_gradient_L2_upper'],'hi')
        assert frac(out_s['q_upper'])==q and frac(out_s['G_upper'])==g
        assert frac(out_s['q_normal_error_upper'])==8*g+7*q
        assert frac(out_s['radial_derivative_error_L2_upper'])==9*g+7*q
        e=F(8448,7)*(g+q);assert frac(out_s['f_error_upper'])==e
        error+=e
    row=actual['records'][j]
    assert frac(row['sum_f_error_upper'])==error
    low=bd(norms[j]['trial_f_norm'],'lo')-error
    high=bd(norms[j]['trial_f_norm'],'hi')+error
    assert low==frac(row['physical_f_lower'])>0 and high==frac(row['physical_f_upper'])
    rows.append([low,high])
decrease=rows[0][0]-rows[1][1]
assert decrease==frac(actual['absolute_decrease_lower'])>0 and actual['strict_actual_decrease'] is True
result={'scope':'Exact input/output and physical error aggregation only; continuous jet implementation separately audited by ANALYSIS.',
        'input_hashes':seen,'trace_norm_trial_coefficients_agree':True,
        'complete_physical_intervals':[[str(x) for x in row] for row in rows],
        'strict_actual_decrease_lower':str(decrease),'display_only':[[float(x) for x in row] for row in rows],
        'display_decrease_only':float(decrease),'physical_scaling':'All norms and decrements divide by original fixed k.',
        'source_error_constant':'8 sqrt(4pi A)<8 sqrt(2048)pi<8*48*(22/7)=8448/7; A<512pi.',
        'both_signed_Green_terms_retained':True}
(OUT/f'p512_{kind}_aggregate_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
