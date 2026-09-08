from pathlib import Path
import json,cmath
import numpy as np
from scipy.special import spherical_jn,spherical_yn,eval_legendre
base=Path(__file__).resolve().parent
rows=[]
for a in [0.5,1.,2.,3.,4.,5.,6.,8.,10.,15.,20.]:
    n=np.arange(0,150)
    h=spherical_jn(n,a)+1j*spherical_yn(n,a)
    for t in [-1.,-.8,-.5,0.,.5,.8,1.]:
        q=np.sum((1j)**n*(2*n+1)*(-1j)/(a*a*h)*eval_legendre(n,t))
        normal_modulus_derivative=-2*np.real(np.exp(-1j*a*t)*q)
        if normal_modulus_derivative>0.01:
            rows.append({'a':a,'cos_theta':t,'outward_derivative_abs_s_squared':float(normal_modulus_derivative)})
result={'scope':'Floating-point diagnostic only; not a finite-mode equality or certificate','positive_derivative_candidates':rows}
(base/'sphere_probe_raw.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))
