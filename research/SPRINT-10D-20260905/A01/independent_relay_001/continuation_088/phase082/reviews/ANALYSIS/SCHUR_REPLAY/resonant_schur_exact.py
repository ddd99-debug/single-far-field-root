"""Finite exact interval/rational algebra for the actual l=0,3 seed block.

This does not solve or truncate the full nonlinear far-field residual.
It evaluates only a rigorously isolated leading finite-dimensional block.
"""
from fractions import Fraction as Q
from math import isqrt, factorial
from pathlib import Path
import json

class I:
    def __init__(self,lo,hi=None):
        lo,hi=Q(lo),Q(lo if hi is None else hi)
        scale=1<<180
        # Outward dyadic rounding prevents enormous exact denominators.
        lower=(lo.numerator*scale)//lo.denominator
        upper=-((-hi.numerator*scale)//hi.denominator)
        self.lo,self.hi=Q(lower,scale),Q(upper,scale)
    def __add__(s,t):
        t=t if isinstance(t,I) else I(t)
        return I(s.lo+t.lo,s.hi+t.hi)
    __radd__=__add__
    def __neg__(s): return I(-s.hi,-s.lo)
    def __sub__(s,t): return s+-as_i(t)
    def __rsub__(s,t): return as_i(t)+-s
    def __mul__(s,t):
        t=as_i(t); v=[s.lo*t.lo,s.lo*t.hi,s.hi*t.lo,s.hi*t.hi]
        return I(min(v),max(v))
    __rmul__=__mul__
    def inv(s):
        assert s.lo*s.hi>0
        return I(1/s.hi,1/s.lo)
    def __truediv__(s,t): return s*as_i(t).inv()
    def __rtruediv__(s,t): return as_i(t)*s.inv()
    def __pow__(s,n):
        if n<0:return s.inv()**(-n)
        out=I(1)
        for _ in range(n):out=out*s
        return out
    def sign(s):
        return '+' if s.lo>0 else '-' if s.hi<0 else '?'
    def data(s):
        floor=s.lo.numerator//s.lo.denominator
        coarse=[floor,floor+1] if s.hi<floor+1 else None
        return {'lo':str(s.lo),'hi':str(s.hi),'coarse_unit_interval':coarse,'display':[float(s.lo),float(s.hi)],'sign':s.sign()}
def as_i(x): return x if isinstance(x,I) else I(x)
def sqrt_q(q,bits=180):
    n=isqrt((q.numerator << (2*bits))//q.denominator)
    return I(Q(n,1<<bits),Q(n+1,1<<bits))
def sqrt_i(v): return I(sqrt_q(v.lo).lo,sqrt_q(v.hi).hi)
def atan_inv(n,terms):
    s=sum(((-1)**j)*Q(1,(2*j+1)*n**(2*j+1)) for j in range(terms))
    t=((-1)**terms)*Q(1,(2*terms+1)*n**(2*terms+1))
    return I(min(s,s+t),max(s,s+t))
pi=16*atan_inv(5,38)-4*atan_inv(239,12)
tan_four=Q(120,119)
assert (tan_four-Q(1,239))/(1+tan_four*Q(1,239))==1
length=2*pi
sigma=(-15+sqrt_i(40*length**2-375))/4
x=(-length+sqrt_i(length**2+4*sigma))/2
y=x+length
assert x.lo>0 and x.hi<1 and (y*y).hi<56

def sl(l,z):
    real,imag=I(0),I(0)
    for m in range(l+1):
        c=Q(factorial(l+m),factorial(m)*factorial(l-m)*2**m)/z**m
        if m%4==0:real+=c
        elif m%4==1:imag+=c
        elif m%4==2:real-=c
        else:imag-=c
    return real,imag
det={}
for ell in [1,2,4,5,6]:
    xr,xi=sl(ell,x); yr,yi=sl(ell,y)
    value=xr*yi-xi*yr
    assert value.sign()!='?'
    det[str(ell)]=value.data()

ratio=(6*y*y-15)/(6*x*x-15)*(x/y)**4
gamma=x*x/(y*y*ratio*ratio)
def H(ell,z):
    return {2:-15/z,4:-90/z+945/z**3,6:-273/z+16380/z**3-135135/z**5}[ell]
weights={ell:gamma*H(ell,y)-H(ell,x) for ell in [2,4,6]}

def add(a,b):
    out=[Q(0)]*max(len(a),len(b))
    for i,c in enumerate(a):out[i]+=c
    for i,c in enumerate(b):out[i]+=c
    return out
def scale(a,c):return [c*t for t in a]
def mul(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,c in enumerate(a):
        for j,d in enumerate(b):out[i+j]+=c*d
    return out
def diff(a):return [Q(i)*a[i] for i in range(1,len(a))]
def integral(a):return sum(Q(2)*c/Q(i+1) for i,c in enumerate(a) if i%2==0)
def legendre(l):
    p0,p1=[Q(1)],[Q(0),Q(1)]
    if l==0:return p0
    for n in range(1,l):
        p2=scale(add(scale([Q(0)]+p1,Q(2*n+1)),scale(p0,-Q(n))),Q(1,n+1))
        p0,p1=p1,p2
    return p1

gaunt={}; eig={}
for m in range(4):
    p=legendre(3)
    for _ in range(m):p=diff(p)
    density=mul(p,p)
    for _ in range(m):density=mul(density,[Q(1),Q(0),Q(-1)])
    den=integral(density)
    coefficients={ell:integral(mul(density,legendre(ell)))/den for ell in [2,4,6]}
    value=sum((weights[ell]*coefficients[ell] for ell in [2,4,6]),I(0))
    assert value.sign()!='?'
    gaunt[str(m)]={str(ell):str(c) for ell,c in coefficients.items()}
    eig[str(m)]={'multiplicity':1 if m==0 else 2,**value.data()}

out={
 'scope':'Exact leading resonant block only; full physical residual retained outside this calculation',
 'arithmetic':'Fractions and rigorous interval operations; displayed decimals are not proof',
 'pi_bound':pi.data(),'x':x.data(),'y':y.data(),
 'nonresonant_low_degree_determinants_without_positive_factor':det,
 'all_shell_resonant_degrees':[0,3],
 'high_degree_exclusion':'y^2<56 and l(l+1)>=56 for l>=7',
 'R3':ratio.data(),'gamma':gamma.data(),
 'dimensionless_even_control_weights':{str(l):v.data() for l,v in weights.items()},
 'normalized_Gaunt_coefficients':gaunt,
 'normalized_degree3_eigenvalues':eig,
 'radial_row':'EXACTLY_ZERO by analytic complete-wall calculation, not rounded numerically',
 'leading_full_resonant_block_rank':7,
 'leading_full_resonant_block_dimension':8,
}
base=Path(__file__).resolve().parent
(base/'RESONANT_SCHUR_EXACT.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
summary={k:out[k] for k in ['scope','all_shell_resonant_degrees','normalized_Gaunt_coefficients','radial_row','leading_full_resonant_block_rank','leading_full_resonant_block_dimension']}
summary['x_display']=out['x']['display']
summary['eigenvalue_signs']={m:v['sign'] for m,v in eig.items()}
summary['eigenvalue_displays']={m:v['display'] for m,v in eig.items()}
print(json.dumps(summary,indent=2))
