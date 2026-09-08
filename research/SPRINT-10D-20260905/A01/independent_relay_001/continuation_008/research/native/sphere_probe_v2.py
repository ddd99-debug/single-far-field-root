from pathlib import Path
import json,cmath,math
base=Path(__file__).resolve().parent
def hankels(a,N):
    h=[-1j*cmath.exp(1j*a)/a,-cmath.exp(1j*a)*(1+1j/a)/a]
    for n in range(1,N): h.append((2*n+1)*h[n]/a-h[n-1])
    return h
def legendre(t,N):
    p=[1.,t]
    for n in range(1,N): p.append(((2*n+1)*t*p[n]-n*p[n-1])/(n+1))
    return p
rows=[]
for a in [.5,1.,2.,3.,4.,5.,6.,8.,10.,15.,20.]:
    N=int(a)+70
    h=hankels(a,N)
    for t in [-1.,-.8,-.5,0.,.5,.8,1.]:
        p=legendre(t,N)
        q=sum((1j)**n*(2*n+1)*(-1j)/(a*a*h[n])*p[n] for n in range(N+1))
        derivative=-2*(cmath.exp(-1j*a*t)*q).real
        if derivative>.01: rows.append({'a':a,'cos_theta':t,'outward_derivative_abs_s_squared':derivative})
result={'scope':'Floating-point diagnostic only; not a finite-mode equality or certificate','positive_derivative_candidates':rows}
(base/'sphere_probe_v2_raw.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))
