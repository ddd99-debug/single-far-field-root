"""Uncertified numerical search for physical negative incident-direction current."""
import math, cmath, json

def hankel(r,N):
    e=cmath.exp(1j*r); h=[-1j*e/r, -e*(r+1j)/(r*r)]
    for l in range(1,N):h.append((2*l+1)/r*h[-1]-h[-2])
    return h

def bessel(a,l):
    lead=1.
    for j in range(1,l+1):lead*=a/(2*j+1)
    term=1.; total=1.
    for n in range(200):
        term*=-a*a/(2*(n+1)*(2*l+2*n+3)); total+=term
        if abs(term)<1e-17*max(1,abs(total)):break
    return lead*total

def legendre(t,N):
    P=[1.,t]; Q=[0.,1.]
    for l in range(1,N):
        P.append(((2*l+1)*t*P[-1]-l*P[-2])/(l+1))
        Q.append(((2*l+1)*(P[-2]+t*Q[-1])-l*Q[-2])/(l+1))
    return P,Q

def run(a):
    N=int(2*a+40); h=hankel(a,N); c=[-1j**l*(2*l+1)*bessel(a,l)/h[l] for l in range(N+1)]
    best=(1.,None)
    mus=[j/50 for j in range(-50,51)]
    polys=[legendre(t,N) for t in mus]
    for j in range(1,101):
        r=a+j/5; h=hankel(r,N+1)
        cc=[c[l]*h[l] for l in range(N+1)]
        cd=[c[l]*(l/r*h[l]-h[l+1]) for l in range(N+1)]
        for t,(P,Q) in zip(mus,polys):
            p=cmath.exp(1j*r*t)
            U=p+sum(x*y for x,y in zip(cc,P))
            dz=1j*p+t*sum(x*y for x,y in zip(cd,P))+(1-t*t)/r*sum(x*y for x,y in zip(cc,Q))
            val=(U.conjugate()*dz).imag
            if val<best[0]:best=(val,{'r':r,'mu':t,'U':[U.real,U.imag],'dz':[dz.real,dz.imag]})
    return {'a':a,'minimum_jz':best[0],'point':best[1]}

if __name__=='__main__':
    for a in [0.5,1,2,3,5,8,10,15,20]:print(json.dumps(run(a)),flush=True)
