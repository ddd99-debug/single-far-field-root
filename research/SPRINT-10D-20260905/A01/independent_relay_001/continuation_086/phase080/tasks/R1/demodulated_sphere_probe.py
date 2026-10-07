"""Exploratory actual sphere full-series approximation, not a certificate."""
import cmath,json,math
from pathlib import Path

def q_sphere(a,mu,L):
    h0=-1j*cmath.exp(1j*a)/a
    h1=-cmath.exp(1j*a)*(1+1j/a)/a
    hs=[h0,h1]
    for l in range(1,L): hs.append((2*l+1)*hs[-1]/a-hs[-2])
    ps=[1.0,mu]
    for l in range(1,L): ps.append(((2*l+1)*mu*ps[-1]-l*ps[-2])/(l+1))
    return -1j/a**2*sum(1j**l*(2*l+1)*ps[l]/hs[l] for l in range(L+1))

rows=[]
for a in [.1,.5,1,2,3,5,8,10,15,20,30,50]:
    L=int(2*a+70)
    vals=[(q_sphere(a,-1+i/200,L)*cmath.exp(-1j*a*(-1+i/200)),-1+i/200) for i in range(401)]
    mn=min(vals,key=lambda z:z[0].real)
    rows.append({'a':a,'L':L,'min_real':mn[0].real,'at_mu':mn[1],
                 'imaginary_at_min':mn[0].imag,'max_real':max(v.real for v,m in vals)})
out={'classification':'FLOATING_DIAGNOSTIC_NOT_CERTIFICATE','scipy':'not installed; no installation attempted','rows':rows}
Path(__file__).with_name('demodulated_sphere_probe.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
