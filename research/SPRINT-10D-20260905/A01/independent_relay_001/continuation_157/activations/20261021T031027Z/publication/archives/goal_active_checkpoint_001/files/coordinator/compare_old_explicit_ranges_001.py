"""Exact scope comparison only. Does not reprove C155 or assert spectral events."""
from fractions import Fraction as F
from pathlib import Path
import json,hashlib,datetime,os
s=F(51519,10000)
poly=2*s**3-15*s**2+24*s+1
assert s>4 and poly<0
# G increasing on (4,infinity); actual s_* > s. r_c^4=4/[s_*(s_*-3)^2].
assert 4/(s*(s-3)**2)<F(16,25)**4
# cosh(1/5)>=1+(1/5)^2/2, hence D0^2<=7/3-4/125<(38/25)^2.
D0sq=F(7,3)-F(4,125)
assert D0sq<F(38,25)**2
assert 2/(1+F(38,25))>F(89,100)**2
# exp(-1/20)>1-1/20 gives b0>1691/2000.
b0lower=F(89,100)*F(19,20); assert b0lower==F(1691,2000)
rcupper=F(16,25); ro_upper=rcupper/b0lower
assert ro_upper<F(19,25)
rn_upper=F(147,125)*rcupper
assert rn_upper<ro_upper
# Even combining rho<r_c/b0 with old curved energy cannot make its explicit
# all-ratio threshold reach 16. No unknown C153 H(d) is estimated here.
k_old_sq_upper=((F(22,7)/(1-ro_upper))**2+6)/F(79,100)
assert k_old_sq_upper<16**2
margin=16**2*F(79,100)-(F(22,7)/F(23,100))**2-6
assert margin>0
res={'status':'EXACT_SCOPE_COMPARISON_ONLY','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pid':os.getpid(),
's_root_lower':str(s),'G_at_lower':str(poly),'r_c_strict_upper':str(rcupper),
'b0_strict_lower':str(b0lower),'rho_open_strict_upper':str(ro_upper),
'old_explicit_all_ratio_k_squared_upper':str(k_old_sq_upper),'new_box_energy_gap_lower':str(margin),
'not_claimed':['located surviving resonance','enumeration of collision set','value of unknown C153 high-frequency threshold','world novelty'],
'source_script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
out=Path(__file__).with_name('OLD_RANGE_COMPARISON_001.json');out.write_text(json.dumps(res,indent=2),encoding='utf8');print(json.dumps(res))
