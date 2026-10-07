"""Floating-point scout only; no claims of certification. Standard library only."""
import cmath, json

def coeff(a, N):
    h=[-1j/a, -(a+1j)/(a*a)]
    for l in range(1,N): h.append((2*l+1)/a*h[-1]-h[-2])
    return [-1j**(l+1)*(2*l+1)/(a*a*h[l]) for l in range(N+1)]

def field(c,t):
    P=[1.,t]; Q=[0.,1.]
    for l in range(1,len(c)-1):
        P.append(((2*l+1)*t*P[-1]-l*P[-2])/(l+1))
        Q.append(((2*l+1)*(P[-2]+t*Q[-1])-l*Q[-2])/(l+1))
    g=sum(z*p for z,p in zip(c,P)); q=sum(z*p for z,p in zip(c,Q))
    return (g.conjugate()*q).imag, g, q

out=[]
for a in [0.2,0.5,1,2,3,4,5,6,8,10,12,15,20,30]:
    c=coeff(a, min(150,int(2*a+55)))
    best=min((field(c,t/200)[0],t/200) for t in range(-199,200))
    out.append({'a':a,'min_phase_current':best[0],'mu':best[1]})
print(json.dumps(out,indent=2))
