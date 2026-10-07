"""Independent minimal actual-primal/selected-W input and real eta binding."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
OUT=Path(__file__).resolve().parent; TASKS=OUT.parent.parent/'tasks'; A1=TASKS/'A1'; A2=TASKS/'A2'
paths=[A1/'MINIMAL_WIDTH4_INPUT.json',A2/'REFINED_ESCAPE_BEFORE.json',A2/'REFINED_LARGER_RESPONSE.json',A1/'FINAL_GEOMETRY_BINDING.json']
data,current,updated,geom=[json.loads(p.read_text(encoding='utf-8'),parse_float=str) for p in paths]
checks=[]
for side in ['plus','minus']:
    s=data['sides'][side]; c=current[side]; n=updated[side]
    before=list(map(F,s['current_control'])); after=list(map(F,s['new_control']))
    eta=[b-a for a,b in zip(before,after)]
    assert before==list(map(F,c['control'])) and after==list(map(F,n['control']))
    assert eta==list(map(F,s['eta']))
    for key,raw in [('current_coeffs',c),('new_coeffs',n)]:
        assert [[F(v) for v in z] for z in s[key]]==[[F(v) for v in z] for z in raw['coeffs']]
    for degree,z in enumerate(s['selected_derivative_coeffs']):
        exact=[sum((eta[j]*F(c['derivative_coeffs'][j][degree][part]) for j in range(9)),F(0)) for part in range(2)]
        assert list(map(F,z))==exact
    assert len(s['selected_derivative_coeffs'])==len(c['coeffs'])==97
    amplitude=max(map(abs,eta))
    first=4*max(abs(b-a) for a,b in zip(eta,eta[1:]))
    second=14*max(abs(eta[j+2]-2*eta[j+1]+eta[j]) for j in range(7))
    g=geom['control_bounds'][side]
    assert amplitude==F(g['eta_linf_bound'])
    assert first==F(g['eta_dmu_bound']) and second==F(g['eta_ddmu_bound'])
    assert first+second==F(g['great_circle_second_derivative_bound'])
    checks.append({'side':side,'current_new_primal_coefficients_match':True,'all97_selected_coefficients_equal_exact_real_eta_sum':True,
                   'eta_amplitude':str(amplitude),'eta_mu_bound':str(first),'eta_mumu_bound':str(second)})
for name,h in data['raw_input_sha256'].items():assert hashlib.sha256((A2/name).read_bytes()).hexdigest()==h
result={'scope':'Independent exact physical trial and real-control data binding; actual derivative validity additionally requires complete source-error certificate.',
        'input_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'checks':checks,
        'plane_convention':'Local exp(i r mu) and outgoing W share exp(plusminus2i), giving one global original unit plane.'}
(OUT/'width4_input_binding_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
