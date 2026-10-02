"""Small exact rational/polynomial diagnostics only. No numerical scattering."""
from fractions import Fraction as F
from pathlib import Path
import json

# Polynomials in x,y,u,v, exact rational coefficients; sparse monomial maps.
def add(a, b):
    c = dict(a)
    for m, q in b.items():
        c[m] = c.get(m, F(0)) + q
        if not c[m]:
            del c[m]
    return c
def scale(a, q):
    return {m:q*c for m,c in a.items() if q*c}
def mul(a,b):
    c={}
    for m,q in a.items():
        for n,r in b.items():
            mn=tuple(x+y for x,y in zip(m,n))
            c[mn]=c.get(mn,F(0))+q*r
    return {m:q for m,q in c.items() if q}
def square(a): return mul(a,a)
x,y,u,v=[{tuple(int(i==j) for i in range(4)):F(1)} for j in range(4)]
den=add(square(u),square(v))
lhs=mul(den,add(square(add(x,mul(u,y))),square(mul(v,y))))
rhs=add(square(add(mul(den,y),mul(u,x))),mul(square(v),square(x)))
assert add(lhs,scale(rhs,-1)) == {}
ratio2=F(1,100)/(F(81,10000)+F(1,100))
assert ratio2==F(100,181)

# Formal polynomial in E: (E^2+1)^2-(2E)^2=(E^2-1)^2.
def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x0 in enumerate(a):
        for j,y0 in enumerate(b): c[i+j]+=x0*y0
    return c
left=[a-b for a,b in zip(conv([1,0,1],[1,0,1]),[0,0,4,0,0])]
right=conv([-1,0,1],[-1,0,1])
assert left==right

# Scalar diagnostic at isolated chamber resonance. Choose rational positive
# s and an arbitrary complex exterior scalar; no physical realization claimed.
s=F(2,3); q=F(7,5); aa=q/s; bb=F(0)
assert -s*bb==0
assert -s*aa == -q
assert -s*s == F(-4,9)

out={
  'quadratic_identity_cleared_denominator':'PASS: zero polynomial',
  'uniform_seed_ratio_squared':str(ratio2),
  'hyperbolic_transfer_identity':'PASS: T^2-S^2=K^2 after E=exp(KL)',
  'scalar_resonance_diagnostic':{'a':str(aa),'b':str(bb),'det':str(-s*s)},
  'scope':'algebra only; no field, geometry, tail, eigenvalue or inverse certification',
  'floating_scattering_calls':0,'optimization_calls':0,'parameter_scans':0,
}
print(json.dumps(out,indent=2))
