"""Independent exact algebra for the frozen nonlinear rate-barrier review."""
from fractions import Fraction as F
from dataclasses import dataclass
from math import factorial
from pathlib import Path
import json

@dataclass(frozen=True)
class G:
    r:F=F(0)
    i:F=F(0)
    def __add__(self,b):
        b=cg(b); return G(self.r+b.r,self.i+b.i)
    __radd__=__add__
    def __neg__(self): return G(-self.r,-self.i)
    def __sub__(self,b): return self+-cg(b)
    def __mul__(self,b):
        b=cg(b); return G(self.r*b.r-self.i*b.i,self.r*b.i+self.i*b.r)
    __rmul__=__mul__
    def conj(self): return G(self.r,-self.i)
    def norm2(self): return self.r*self.r+self.i*self.i
    def __truediv__(self,b):
        b=cg(b); n=b.norm2(); z=self*b.conj(); return G(z.r/n,z.i/n)
def cg(b): return b if isinstance(b,G) else G(F(b))
I=G(F(0),F(1)); Z=G()
ja,ya,jb,yb=F(1,5),F(-3),F(2,7),F(-5,2)
ha,hb=G(ja,ya),G(jb,yb)
qa,qb=F(7,3),F(11,4)
u,v=-cg(qa)/ha,cg(qb)/hb
Delta=ja*yb-jb*ya
det=u.r*v.i-u.i*v.r
assert det==qa*qb*Delta/(ha.norm2()*hb.norm2())
row=(v.i/det,-v.r/det)
d2=row[0]**2+row[1]**2
assert d2==ha.norm2()**2*hb.norm2()/(qa**2*Delta**2)
C=G(F(4,5),F(3,5))
target=C*(cg(ja)/ha-cg(jb)/hb)
fa=row[0]*target.r+row[1]*target.i
assert fa==-(C.r*ja+C.i*ya)/qa
err=G(F(1,13),F(2,17))
response=row[0]*err.r+row[1]*err.i
assert response**2<=d2*err.norm2()

def pclean(p): return {n:v for n,v in p.items() if v!=Z}
def padd(p,q):
    o=dict(p)
    for n,c in q.items(): o[n]=o.get(n,Z)+c
    return pclean(o)
def pscale(p,c,shift=0): return pclean({n+shift:cg(c)*v for n,v in p.items()})
def pmul(p,q):
    o={}
    for n,c in p.items():
        for m,d in q.items(): o[n+m]=o.get(n+m,Z)+c*d
    return pclean(o)
def df(l): return factorial(2*l)//(2**l*factorial(l))
polys=[{0:-I},{0:cg(-1),1:-I}]
for l in range(1,12): polys.append(padd(pscale(polys[l],2*l+1,1),pscale(polys[l-1],-1)))
for l,p in enumerate(polys):
    mod=pmul(p,{n:c.conj() for n,c in p.items()})
    expected={2*j:cg(F(factorial(l+j)*factorial(2*j),factorial(l-j)*factorial(j)**2*2**(2*j))) for j in range(l+1)}
    assert mod==expected
    assert expected[2*l]==cg(df(l)**2)

gammas=[F(67,100),F(3,4),F(1),F(3,2)]
expchecks=[]
for gamma in gammas:
    exps=[gamma-F(2,3),2*gamma-F(4,3),gamma-F(1,3)]
    assert all(t>0 for t in exps)
    expchecks.append({'gamma':str(gamma),'three_exponents':[str(t) for t in exps]})
for l in range(1,12): assert df(l+2)==(2*l+1)*(2*l+3)*df(l)
out={
 'arithmetic':'exact rational and Gaussian-rational standard library',
 'real_two_column_determinant':str(det),
 'determinant_formula_correct':True,
 'first_inverse_row_norm_squared':str(d2),
 'inverse_row_formula_correct':True,
 'actual_incident_direction_coordinate':str(fa),
 'data_specific_coordinate_formula_correct':True,
 'residual_row_cauchy_bound_checked':True,
 'positive_hankel_modulus_checked_through_degree':12,
 'highest_modulus_coefficient_double_factorial_squared':True,
 'same_parity_factorial_spacing_checked':True,
 'exponent_checks':expchecks,
 'scope':'Finite exact algebra checks only; the all-degree proof and physical Taylor/outgoing remainder are assessed independently in RATE_BARRIER_REVIEW.md.'
}
Path(__file__).with_name('RATE_EXACT_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
