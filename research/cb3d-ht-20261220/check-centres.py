"""A second evaluation of (32a) and the point tests, using the finite Rodrigues sum.
No acb.spherical_y, SciPy, search grid or optimizer. Floats set inputs and propose
printable endpoints only. All strict comparisons use interval arithmetic.
"""
from pathlib import Path
from math import factorial as fac
from itertools import product
import json
import sys
import numpy as np
from flint import arb, ctx

if not __debug__:
    sys.exit("Run without -O")
ctx.prec = 240
root = Path(__file__).resolve().parent
pi = arb.pi()

def dyadic(x):
    a, b = float(x).as_integer_ratio()
    return arb(a)/b

def lower(x):
    """Return a strict rational lower bound as a decimal string."""
    den = 1_000_000
    k = int(float(x) * den) - 1
    assert k > 0 and x > arb(k)/den
    return f"{k//den}.{k%den:06d}"

def Y(l, m, t):
    # Legendre via Rodrigues, differentiated m times. Include Condon-Shortley.
    P = arb(0)
    for j in range((l-m)//2+1):
        P += ((-1)**j * fac(2*l-2*j)*t**(l-2*j-m)
              / (fac(j)*fac(l-j)*fac(l-2*j-m)*2**l))
    return ((2*l+1)*fac(l-m)/(4*pi*fac(l+m))).sqrt()*P*(-(1-t*t).sqrt())**m

def evaluate(tag,T,X,P,Q):
    with np.load(root/"author"/("ms"+tag+".npz"), allow_pickle=False) as data:
        p, c, args = (data[key] for key in ("p", "c", "params"))
    assert p.dtype==args.dtype==np.float64 and c.dtype==np.complex128
    assert all(np.isfinite(x).all() for x in (p,c,args))
    R, delta, _, _, _, _, _, depth = map(dyadic,args)
    alpha=dyadic(.45)
    J, n = int(args[3]), int(args[6])
    assert J==args[3] and n==args[6] and R>0 and delta>0 and depth>0
    assert len(p)==(J+1)*(J+2)//2 and len(c)==2*n*n
    def b(t):
        return delta*t/(delta*delta+t*t).sqrt()
    def row(t):
        return [sum(dyadic(p[l*(l+1)//2+m])*Y(l,m,t) for l in range(m,J+1))
                for m in range(J+1)]
    t,x,h=arb(T)/100,arb(X)/10000,arb(9)/50
    coeff=row(t)
    def dr(j):
        return sum(co*m**j*(m*x+j*pi/2).cos() for m,co in enumerate(coeff))
    tay=sum(abs(dr(j))*h**j/fac(j) for j in range(2,6))
    tay+=sum(abs(co)*(m*h)**6*(m*h).cosh()/fac(6) for m,co in enumerate(coeff))
    pert=(J+1)*(J*h).exp()/(100*(4*pi).sqrt())
    excess=h*abs(dr(1))-abs(dr(0))-tay-pert-(1+pi*pi/4).sqrt()
    eta=alpha*t*b(t)/arb(2).sinh()
    tilt=t*eta.cos()-eta.sin()-h.sinh()
    assert eta>0 and eta<pi/2 and excess>arb(22)/100 and b(t)>h and tilt>0
    vol=8*pi*(R**3)*(1-alpha)*(delta*(1+delta*delta).sqrt()-delta*delta)
    if tag=="A":
        assert vol>282
    # Reconstruct the prescribed wall test and use the dot product for distances.
    u, phi=arb(P)/41,Q*pi/50
    G=sum(a*(j*phi).cos() for j,a in enumerate(row(u)))
    radius=R*(b(u)*(1+alpha*u*G.tanh())).exp()
    s=(1-u*u).sqrt()
    z=radius*s*phi.cos()
    vr,vi=z.cos(),z.sin()
    for idx,coef in enumerate(c):
        i,j=divmod(idx,2*n)
        v=((2*i+1)*pi/(4*n)).sin()
        theta=(2*j+1)*pi/(4*n)
        sr=R*(-b(v)*(1+alpha*v)-depth).exp()
        a,bb=dyadic(coef.real),dyadic(coef.imag)
        for eps,tau in product([-1,1],repeat=2):
            dot=eps*u*v+s*(1-v*v).sqrt()*(phi.cos()*theta.cos()+tau*phi.sin()*theta.sin())
            dsq=radius*radius+sr*sr-2*radius*sr*dot
            assert dsq>0
            r=dsq.sqrt()
            vr+=(a*r.cos()-bb*r.sin())/r
            vi+=(a*r.sin()+bb*r.cos())/r
    defect=(vr*vr+vi*vi).sqrt()
    assert defect>arb(1171)/1000
    return dict(file="ms"+tag+".npz", shape_degree=J, source_orbits=int(len(c)),
                T=T,X=X,P=P,Q=Q, volume_bound=lower(vol), excess=lower(excess),
                clearance=lower(b(t)-h), horizontal_margin=lower(tilt),
                point_defect=lower(defect))

tests=[("A",83,15747,38,22),("B",29,16690,28,25),("C",29,16650,21,27),
       ("D",29,18261,-26,47),("E",68,11820,-30,8),("F",29,2356,-34,18),("G",77,20538,37,42)]
print(json.dumps([evaluate(*line) for line in tests], indent=2))
