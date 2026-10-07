"""Independent exact rational-function check of the critical angular cancellations.

Uses closed Legendre linearization coefficients and leading polynomial degrees,
not the author's truncated series algorithm. No floating-point computation.
"""
from fractions import Fraction as Q
from pathlib import Path
import json

def trim(p):
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def padd(p,q):
    return trim([(p[i] if i<len(p) else Q(0))+(q[i] if i<len(q) else Q(0))
                 for i in range(max(len(p),len(q)))])
def pmul(p,q):
    out=[Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): out[i+j]+=a*b
    return trim(out)
class Rat:
    def __init__(self,num,den=None):
        self.num=trim([Q(v) for v in num])
        self.den=trim([Q(v) for v in ([1] if den is None else den)])
        assert self.den != [0]
    def __add__(self,other):
        other=rat(other)
        return Rat(padd(pmul(self.num,other.den),pmul(other.num,self.den)),pmul(self.den,other.den))
    __radd__=__add__
    def __neg__(self): return Rat([-v for v in self.num],self.den)
    def __sub__(self,other): return self+-rat(other)
    def __rsub__(self,other): return rat(other)+-self
    def __mul__(self,other):
        other=rat(other)
        return Rat(pmul(self.num,other.num),pmul(self.den,other.den))
    __rmul__=__mul__
    def __truediv__(self,other):
        other=rat(other)
        assert other.num != [0]
        return Rat(pmul(self.num,other.den),pmul(self.den,other.num))
    def __rtruediv__(self,other): return rat(other)/self
    def __pow__(self,exponent):
        assert exponent>=0
        out=rat(1)
        for _ in range(exponent): out=out*self
        return out
    def leading(self):
        if self.num==[0]: return None,Q(0)
        return len(self.num)-len(self.den),self.num[-1]/self.den[-1]
    def record(self):
        exponent,coefficient=self.leading()
        return {'power_at_infinity':exponent,'coefficient':str(coefficient),
                'numerator_degree':len(self.num)-1,'denominator_degree':len(self.den)-1,
                'numerator_leading':str(self.num[-1]),'denominator_leading':str(self.den[-1])}
def rat(v): return v if isinstance(v,Rat) else Rat([v])
n=Rat([0,1])
def coeffs(z):
    return {
      3:5*(z+1)*(z+2)*(z+3)/(2*(2*z+1)*(2*z+3)*(2*z+5)),
      1:3*z*(z+1)*(z+2)/(2*(2*z-1)*(2*z+1)*(2*z+5)),
     -1:3*(z-1)*z*(z+1)/(2*(2*z-3)*(2*z+1)*(2*z+3)),
     -3:5*z*(z-1)*(z-2)/(2*(2*z-3)*(2*z-1)*(2*z+1))}

# Verify the closed coefficients against exact three-step multiplication by t.
expanded={0:rat(1)}
for _ in range(3):
    out={}
    for shift,coef in expanded.items():
        z=n+shift
        out[shift+1]=out.get(shift+1,rat(0))+coef*(z+1)/(2*z+1)
        out[shift-1]=out.get(shift-1,rat(0))+coef*z/(2*z+1)
    expanded=out
expanded={s:Q(5,2)*v for s,v in expanded.items()}
expanded[1]=expanded[1]-Q(3,2)*(n+1)/(2*n+1)
expanded[-1]=expanded[-1]-Q(3,2)*n/(2*n+1)
c=coeffs(n)
for s in c: assert (expanded[s]-c[s]).num == [0]

g2={s:7*c[s]*c[s]/(2*n+2*s+1) for s in c}
s1=sum((s*v for s,v in g2.items()),rat(0))
s2=sum((s*s*v for s,v in g2.items()),rat(0))
bessel=sum(((1/(2*n-1)-1/(2*n+2*s-1))*v for s,v in g2.items()),rat(0))
assert s1.leading()==(-4,Q(-2709,512))
assert s2.leading()==(-1,Q(819,128))
assert bessel.leading()==(-4,Q(-819,256))

cross={}
expected={2:(Q(-945,256),Q(-567,1024)),4:(Q(-1575,1024),Q(315,512)),6:(Q(0),Q(1575,1024))}
for gap in (2,4,6):
    cm=coeffs(n-gap)
    principal=rat(0)
    correction=rat(0)
    for s in c:
        if s+gap not in cm: continue
        weight=7*c[s]*cm[s+gap]/(2*n+2*s+1)
        principal=principal+(Q(s)+Q(gap,2))*weight
        correction=correction+((1/(2*n-1)+1/(2*n-2*gap-1))/2-1/(2*n+2*s-1))*weight
    if gap==6: assert principal.num==[0]
    else: assert principal.leading()==(-4,expected[gap][0])
    assert correction.leading()==(-4,expected[gap][1])
    cross[str(gap)]={'principal':principal.record(),'bessel':correction.record()}

record={'scope':'Exact rational angular identities only; full PDE and remainder reviewed analytically.',
        'method':'Exact rational functions with polynomial leading-degree cancellation, closed Legendre coefficients independently verified by recurrence.',
        'single_principal':s1.record(),'second_moment':s2.record(),'single_bessel':bessel.record(),
        'mixed':cross,'all_assertions_passed':True,
        'remainder_reason':'Every nonzero rational function is analytic in 1/n after its leading monomial is removed near 1/n=0; leading exponent -4 therefore yields O(n^-5) remainder.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print('All exact rational-function assertions passed; no floating arithmetic used.')
print('Single principal: -2709/512 n^-4; Bessel: -819/256 n^-4.')
print('Mixed gaps 2,4,6: principal/Bessel coefficients match; gap6 principal is identically zero.')
