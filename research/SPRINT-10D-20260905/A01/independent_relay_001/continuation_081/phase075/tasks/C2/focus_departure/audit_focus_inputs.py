from pathlib import Path
from fractions import Fraction as Q
from math import comb,ceil
import re,json
base=Path(__file__).parent;tasks=base.parents[1]
a1=(tasks/'A1'/'STATEMENT.md').read_text(encoding='utf-8-sig').replace('\u2212','-')
a2=(tasks/'A2'/'PROOF.md').read_text(encoding='utf-8-sig').replace('\u2212','-')
def extract(text,label):return [Q(x.strip()) for x in re.search(r'(?<![A-Za-z])'+re.escape(label)+r'=\[([^\]]+)\]',text).group(1).split(',')]
b3=json.loads((base/'beta3_width_certificate.json').read_text());e=json.loads((base/'escape_width_certificate.json').read_text());r=json.loads((base/'repair_width_certificate.json').read_text());a=json.loads((base/'quadrupole_width_certificate.json').read_text());s=json.loads((base/'quadrupole_starshape_certificate.json').read_text())
for sign,key in [('+','exact_beta_plus'),('-','exact_beta_minus')]:
    old=extract(a1,'beta'+sign);inc=extract(a1,'eta'+sign)
    assert len(old)==len(inc)==9
    assert list(map(Q,b3[key]))==[x+y for x,y in zip(old,inc)]
for data,plus0,plus1 in [(e,Q(1,2),Q(0)),(r,Q(7,10),Q(2,5))]:
    dp=[x-y for x,y in zip(map(Q,data['exact_beta_plus']),map(Q,b3['exact_beta_plus']))];dm=[x-y for x,y in zip(map(Q,data['exact_beta_minus']),map(Q,b3['exact_beta_minus']))]
    assert dp==[plus0,plus1]+[Q(0)]*7
    assert dm==[Q(0)]*8+[Q(-8,5)]
    assert Q(data['positive_axis_gap'])>Q(22,7) and Q(data['negative_axis_reverse_gap'])>Q(22,7)
for sign,key in [('+','frozen_base_plus'),('-','frozen_base_minus')]:assert list(map(Q,a[key]))==extract(a2,'beta'+sign)
for weights,key in [([59,-42,19,1,-11],'H_plus_degree8_Bernstein'),([-59,39,24,-78,35],'H_minus_degree8_Bernstein')]:
    co=list(map(Q,a[key]))
    for j in range(9):
        mu=Q(j-4,4);u=(mu+1)/2;P=[Q(1),mu,(3*mu**2-1)/2,(5*mu**3-3*mu)/2,(35*mu**4-30*mu**2+3)/8]
        exact=(1-mu**2)*sum(w*p for w,p in zip(weights,P))/100
        bern=sum(co[l]*comb(8,l)*u**l*(1-u)**(8-l) for l in range(9))
        assert exact==bern
for item in s['records']:
    S=item['scale_denominator'];lo=Q(item['radius_lower_numerator'],S);hi=Q(item['radius_upper_numerator'],S);m=Q(item['radius_mu_derivative_abs_upper_numerator'],S);q=Q(item['Q_lower_numerator'],S)
    assert lo>2 and q>0
    C=ceil((2*(hi+2)/lo+m*((hi+2)/lo+2*(hi+2)/lo**2))/(q/(hi*(hi+2))))
    assert C==item['origin_radial_eta_Lipschitz_integer']
out={'A1_beta3_exact_strings_audited':True,'both_escape_increments_audited':True,'both_axis_widths_exceed22over7':True,'A2_frozen_base_strings_match':True,'both_H_degree8_identities_checked_at9_exact_nodes':True,'starshape_derivative_bound_arithmetic_rechecked':True,'verifier_request':'NONE by C2; this is author arithmetic only'}
(base/'INPUT_AND_COST_AUDIT.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
