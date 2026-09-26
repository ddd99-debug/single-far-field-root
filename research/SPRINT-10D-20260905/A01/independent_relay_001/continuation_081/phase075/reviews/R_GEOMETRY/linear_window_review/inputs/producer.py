"""Only assigned t=3/10; exact integer outward ray-root certificate."""
from pathlib import Path
from fractions import Fraction as Q
import json,time
from width_kernel import S,rat,root
base=Path(__file__).parent
old=json.loads((base.parent/'beta3_width_certificate.json').read_text())
bp=list(map(Q,old['exact_beta_plus']));bm=list(map(Q,old['exact_beta_minus']));t=Q(3,10)
bp[0]+=t*Q(7,10);bp[1]+=t*Q(2,5);bm[8]-=t*Q(8,5)
assert all(Q(-1,5)<=v<=Q(9,5) for v in bp+bm)
bi=list(map(rat,bp));mi=list(map(rat,bm));rows=[];maximum=-100*S;where=None;start=time.time()
for j in range(2001):
    eta=rat(Q(j-1000,1000));p=root(eta,2,bi);m=root(eta,-2,mi);bound=p[1]-m[0]
    if bound>maximum:maximum=bound;where=j
    rows.append([j,p[0],p[1],m[0],m[1]])
upper=Q(maximum,S)+Q(440,2000)
out={'scope':'Exact whole positive width at fixed t3/10; no response computation','t':str(t),'exact_beta_plus':list(map(str,bp)),'exact_beta_minus':list(map(str,bm)),'coefficient_box':True,'scale_denominator':S,'grid_count':2001,'grid_max_index':where,'grid_max_upper_numerator':maximum,'Lipschitz_bound':440,'nearest_grid_distance':'1/2000','positive_width_upper':str(upper),'positive_axis_gap':str(4+bp[8]-bm[8]),'less_than3':upper<Q(3),'linear_response_bracket_at_t3over10':str(-19+Q(207,25)**2*t),'seconds_noncertificate':time.time()-start,'rows':rows}
(base/'WIDTH_CERTIFICATE.json').write_text(json.dumps(out,indent=2));print(json.dumps({k:v for k,v in out.items() if k!='rows'},indent=2))
assert upper<Q(3),'Assigned bound failed; preserve output, no parameter tuning.'
