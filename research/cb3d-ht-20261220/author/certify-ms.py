"""Exact dyadic centres and interval checks. Python 3.12, numpy 2.3.5 for
loading the frozen archives, python-flint 0.7.1. No optimizer is rerun.
All tests exit nonzero on failure. Run without -O from this directory.
"""
import sys
if not __debug__:raise RuntimeError("assertions required")
import math, numpy as np
from flint import arb as R, acb as Z, ctx
ctx.prec=180
def exact(f):
    a,b=float(f).as_integer_ratio()
    return R(a)/b
def rat(a,b):return R(a)/b
pi=R.pi()
spec=[(83,15747,38,22),(29,16690,28,25),(29,16650,21,27),
      (29,18261,-26,47),(68,11820,-30,8),(29,2356,-34,18),(77,20538,37,42)]
h=rat(18,100);alpha=exact(.45); rad=rat(1,100)
for tag,(T,X,P,Q) in zip("ABCDEFG",spec):
    dat=np.load("ms"+tag+".npz",allow_pickle=False)
    A,d,L,jmax,lam,steps,n0,depth=map(exact,dat["params"])
    J=int(dat["params"][3]); n=int(dat["params"][6])
    p=list(map(exact,dat["p"]))
    co=[Z(exact(x.real),exact(x.imag)) for x in dat["c"]]
    assert A>0 and d>0 and depth>0 and len(co)==2*n*n
    assert len(p)==(J+1)*(J+2)//2 and jmax==J and n0==n
    def modes(t):
        i=0;v=[R(0) for _ in range(J+1)]
        for k in range(J+1):
            for m in range(k+1):
                v[m]+=p[i]*Z.spherical_y(k,m,t.acos(),0).real;i+=1
        return v
    def b(t):return t/(1+(t/d)**2).sqrt()
    t=rat(T,100);x=rat(X,10000);v=modes(t)
    def der(k):
        return sum(y*m**k*(m*x+k*pi/2).cos() for m,y in enumerate(v))
    rem=sum(abs(der(k))*h**k/math.factorial(k) for k in range(2,6))
    rem+=sum(abs(y)*m**6*(m*h).cosh() for m,y in enumerate(v))*h**6/720
    cost=rad*(J+1)/(4*pi).sqrt()*(J*h).exp()
    margin=h*abs(der(1))-abs(der(0))-rem-(1+(pi/2)**2).sqrt()-cost
    phase=alpha*t*b(t)/R(2).sinh()
    assert margin>0 and b(t)>h and phase<pi/2
    assert t*phase.cos()>phase.sin()+h.sinh()
    # Grid point (t,phi) on the stored shape. Rebuild source points exactly.
    t=rat(P,41);u=Q*pi/50
    f=sum(y*(m*u).cos() for m,y in enumerate(modes(t)))
    r=A*(b(t)*(1+alpha*t*f.tanh())).exp()
    w=(1-t*t).sqrt()
    a0,a1,a2=r*t,r*w*u.sin(),r*w*u.cos()
    V=Z(0,a2).exp()
    for i in range(n):
        tx=((2*i+1)*pi/(4*n)).sin()
        rs=A*(-b(tx)*(1+alpha*tx)-depth).exp()
        sx=rs*tx;rw=rs*(1-tx**2).sqrt()
        for j in range(2*n):
            th=(2*j+1)*pi/(4*n)
            sy,sz=rw*th.sin(),rw*th.cos()
            for si in (-1,1):
                for sj in (-1,1):
                    dist=((a0-si*sx)**2+(a1-sj*sy)**2+(a2-sz)**2).sqrt()
                    assert dist>0
                    V+=co[2*n*i+j]*Z(0,dist).exp()/dist
    assert abs(V)>1
    print("ms"+tag, "excess",margin.str(10),"physical-radius log clearance",(b(rat(T,100))-h).str(9),"wall defect",abs(V).str(10))
