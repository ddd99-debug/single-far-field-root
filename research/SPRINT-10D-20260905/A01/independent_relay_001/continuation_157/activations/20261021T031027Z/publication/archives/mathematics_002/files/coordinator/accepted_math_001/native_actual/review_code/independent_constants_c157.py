"""Independent exact interval anchor and geometric constant verification."""
from pathlib import Path
from fractions import Fraction as F
import sys, math, json, os, time
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results/20261021T061334Z_982b7f567516'
S=OUT/'scratch';sys.path.insert(0,str(S))
import certify_surface_002 as anchor
DEN=2**100

def down(x): return F((x.numerator*DEN)//x.denominator,DEN)
def up(x): return -down(-x)
class I:
    def __init__(self,l,h=None):self.l=down(F(l));self.h=up(F(l if h is None else h))
    def __add__(self,o):
        o=iv(o);return I(self.l+o.l,self.h+o.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,o):return self+-iv(o)
    def __rsub__(self,o):return iv(o)+-self
    def __mul__(self,o):
        o=iv(o);v=[a*b for a in (self.l,self.h) for b in (o.l,o.h)];return I(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=iv(o);assert o.l>0 or o.h<0
        return self*I(1/o.h,1/o.l)
    def __rtruediv__(self,o):return iv(o)/self
    def sqrt(self):
        assert self.l>=0
        a=math.isqrt(self.l.numerator*DEN*DEN//self.l.denominator)
        b=math.isqrt(self.h.numerator*DEN*DEN//self.h.denominator)+1
        return I(F(a,DEN),F(b,DEN))

def iv(x):return x if isinstance(x,I) else I(x)
def atan(x,n):
    v=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n)),F(0))
    r=(-1)**n*x**(2*n+1)/F(2*n+1)
    return I(min(v,v+r),max(v,v+r))

PI=16*atan(F(1,5),50)-4*atan(F(1,239),16)

def trig(t):
    # The integer is merely a chosen exact multiple: correctness does not
    # depend on floating nearest-integer rounding.
    m=round(float((t.l+t.h)/(PI.l+PI.h)/2))
    r=t-2*m*PI
    assert max(abs(r.l),abs(r.h))<4
    mid=(r.l+r.h)/2;rad=(r.h-r.l)/2
    # Polynomial interval evaluation at a rational midpoint, plus rigorous
    # Lagrange remainder and the real sin/cos Lipschitz input allowance.
    arg=I(mid);sq=arg*arg
    sin=arg;st=arg;cos=I(1);ct=I(1)
    for j in range(1,40):
        st=-st*sq/F((2*j)*(2*j+1));sin=sin+st
        ct=-ct*sq/F((2*j-1)*(2*j));cos=cos+ct
    err=F(4)**80/F(math.factorial(80))+rad
    return I(sin.l-err,sin.h+err),I(cos.l-err,cos.h+err)

def main():
    start=time.time();d=json.loads((S/'FINITE_FIELD_EXACT_INPUT_001.json').read_text())
    exact=anchor.fraction_checks(d)
    saved=json.loads((S/'SURFACE_ENCLOSURE_004.json').read_text())
    assert exact==saved['exact']
    mesh=anchor.lebesgue_check()
    assert mesh['computed_max_hex']==saved['lebesgue']['computed_max_hex']
    rs=((I(5).sqrt()-1)/2).sqrt();rho=F(153,200);kap=F(19737,1600)
    y=rs/rho;value=I(1)
    for source,coeff in zip(d['sources_hex'],d['coefficients_hex']):
        x,z,w=[F(float.fromhex(t)) for t in source]
        re,im=[F(float.fromhex(t)) for t in coeff]
        rr=(I(x*x+w*w)+(y-z)*(y-z)).sqrt()
        sn,cs=trig(kap*rr)
        value=value+(re*cs-im*sn)/(4*PI*rr)
    assert value.l>F(9,10)
    orig=json.loads((S/'FINITE_POINT_CERTIFICATE_002.json').read_text())
    assert F(*orig['real_lower'])<=value.l<=value.h<=F(*orig['real_upper'])
    # Independent rational verification of the geometric and PDE constants.
    lo=F(785,1000);hi=F(787,1000);R=F(89,100);delta=F(234,1000)
    assert lo**4+lo**2<1<hi**4+hi**2
    assert F(393,500)**4+F(393,500)**2<1
    assert R**4/3+R**2>1
    assert F(79,100)**2/3+F(79,100)<1
    assert 4*F(22,7)*R**3/lo<F(17,5)**2
    assert 9/F(79,100)<F(17,5)**2
    assert (F(100,77)-1)*lo>delta
    assert 1+(13*R)**2<144 and 24/lo<31
    assert 2*R/lo+(I(R/lo).sqrt()).h<F(17,5)
    assert F(17,60)*(13/delta+1/delta**2+31/delta)<60
    assert F(17,60)*F(17,5)/delta<5
    assert R+F(1640,12)<138 and 1+13*R+F(1640*13,12)<1790
    assert F(17,5)*138<470 and F(17,5)*1790<6100
    alpha=F(750001,1000000)
    assert lo/F(77,100)-alpha*hi>F(2,5)
    assert (13+F(1640,12)*(13/F(2,5)+1/F(2,5)**2))*hi/F(19,25)**2<7500
    assert hi*F(22,7)*F(49,20)<F(61,10) and F(49,20)**2>6
    assert R**3/F(393,500)<F(9,10)
    assert F(393,500)/F(77,100)>F(51,50)
    aa=F(169,10000);bb=F(8,5);xx=F(53,10)
    assert sum((xx**j/F(math.factorial(j)) for j in range(30)),F(0))>(aa+2*bb)/aa
    assert 2*F(22,7)*F(9,10)*xx/bb<19
    assert 4*F(22,7)*F(9,10)/(aa*(aa+2*bb))<210
    assert F(22,5)**2>19 and F(29,2)**2>210
    assert (13*F(22,5)+F(29,2))/12<6
    assert 6+31*F(11,30)<F(35,2) and F(17,5)*F(11,30)<F(5,4)
    result=dict(pid=os.getpid(),elapsed=time.time()-start,python=sys.executable,
                anchor_real_interval=[[value.l.numerator,value.l.denominator],[value.h.numerator,value.h.denominator]],
                anchor_real_diagnostic=[float(value.l),float(value.h)],
                exact_anchor_source_and_analytic_checks_match=True,lebesgue16_mesh_matches=True,
                geometric_and_PDE_constant_checks=True,arithmetic='Fraction intervals rounded outward to 100-bit dyadics; integer sqrt; Machin pi; Taylor plus Lagrange remainder')
    (OUT/'independent_constants.json').write_text(json.dumps(result,indent=2),encoding='utf8')
    print(json.dumps(result),flush=True)

if __name__=='__main__':main()
