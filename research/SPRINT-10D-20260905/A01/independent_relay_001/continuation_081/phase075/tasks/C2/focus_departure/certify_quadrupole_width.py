"""Exact four-envelope all-amplitude/all-rotation positive-width certificate."""
from pathlib import Path
from fractions import Fraction as Q
import json,time
from width_kernel import S,rat,F,bp_s,bm_s
base=Path(__file__).parent
shape=json.loads((base/'quadrupole_starshape_certificate.json').read_text())
hp=list(map(Q,shape['records'][0]['H_degree8_Bernstein_exact']));hm=list(map(Q,shape['records'][1]['H_degree8_Bernstein_exact']))
bp=list(map(Q,bp_s));bm=list(map(Q,bm_s))
cases=[('plus_low',2,[b-2*h for b,h in zip(bp,hp)]),('plus_high',2,[b+2*h for b,h in zip(bp,hp)]),('minus_low',-2,[b-2*h for b,h in zip(bm,hm)]),('minus_high',-2,[b+2*h for b,h in zip(bm,hm)])]
cases=[(name,c,list(map(rat,b))) for name,c,b in cases]
def bracket(mu,c,b):
    lo=S;hi=11*S
    assert F((lo,lo),mu,c,b)[1]<0
    assert F((hi,hi),mu,c,b)[0]>0
    for _ in range(38):
        mid=(lo+hi)//2;v=F((mid,mid),mu,c,b)
        if v[1]<0:lo=mid
        elif v[0]>0:hi=mid
        else:raise RuntimeError('Indeterminate sign, no guessed root')
    return lo,hi
started=time.time();rows=[];upper=-100*S;where=None
for j in range(2001):
    mu=rat(Q(j-1000,1000));roots=[bracket(mu,c,b) for _,c,b in cases]
    bound=max(roots[0][1],roots[1][1])-min(roots[2][0],roots[3][0])
    if bound>upper:upper=bound;where=j
    rows.append([j,*[x for pair in roots for x in pair]])
lip=sum(row['origin_radial_eta_Lipschitz_integer'] for row in shape['records'])
bound=Q(upper,S)+Q(lip,2000)
assert bound<Q(11,5)<Q(3)
out={'scope':'Exact all-mode positive discrepancy envelope for entire A2 |t|<=2 and every relative azimuth rotation; no response computation','frozen_base_plus':bp_s,'frozen_base_minus':bm_s,'H_plus_degree8_Bernstein':list(map(str,hp)),'H_minus_degree8_Bernstein':list(map(str,hm)),'scale_denominator':S,'grid_count':2001,'envelope_radial_Lipschitz_sum':lip,'grid_max_index':where,'grid_max_upper_numerator':upper,'global_positive_width_upper':str(bound),'less_than_11_over_5':True,'less_than_pi':True,'seconds_noncertificate':time.time()-started,'rows':rows}
(base/'quadrupole_width_certificate.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
