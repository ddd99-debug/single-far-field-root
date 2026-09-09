"""Exploratory floating-point scan; no certificate is asserted."""
import cmath, json, math
from pathlib import Path

def q_qc(a, c, N=160):
    h0 = -1j * cmath.exp(1j*a)/a
    h1 = -cmath.exp(1j*a)*(1+1j/a)/a
    hs = [h0, h1]
    for n in range(1,N):
        hs.append((2*n+1)*hs[-1]/a-hs[-2])
    p0,p1 = 1.,c
    v0,v1 = 0.,1.
    q = 1/hs[0]+3j*p1/hs[1]
    qc=3j/hs[1]
    for n in range(1,N):
        p2=((2*n+1)*c*p1-n*p0)/(n+1)
        v2=((2*n+1)*(p1+c*v1)-n*v0)/(n+1)
        n2=n+1
        b=(2*n2+1)*(1j**n2)/hs[n2]
        q+=b*p2
        qc+=b*v2
        p0,p1=p1,p2
        v0,v1=v1,v2
    return -1j*q/a**2,-1j*qc/a**2

out=[]
for a in [0.25,0.5,1.,2.,3.,4.,5.,6.,8.,10.,15.,20.]:
    vals=[]
    for i in range(201):
        c=-1+i/100
        q,qc=q_qc(a,c,N=90)
        vals.append(((q.conjugate()*qc).imag,c))
    best=min(vals)
    rec={'radius':a,'minimum_phase_numerator':best[0],'c':best[1]}
    print(json.dumps(rec));out.append(rec)
Path(__file__).with_suffix('.log.json').write_text(json.dumps(out,indent=2))
