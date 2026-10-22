"""W13: framed rigorous Airy certificate, default Pharos compute only.

Targets: |Ai(omega*(x+ip))|>1/8 for x in [-4,4], p in [0,1/2];
rigorous J(1/2), J'(1/2) enclosures. No floating sampling is a proof.
"""
from fractions import Fraction as F
from math import isqrt, factorial
from pathlib import Path
import json

# Every interval endpoint is an integer multiple of 10^-180. All operations
# round OUTWARDS by integer floor/ceiling. No floating-point arithmetic.
D = 10**180
def ceildiv(a, b):
    return -((-a)//b)

class I:
    def __init__(self, a=0, b=None, raw=False):
        if raw:
            self.lo, self.hi = a, b
        elif isinstance(a, I) and b is None:
            self.lo, self.hi = a.lo, a.hi
        else:
            a, b = F(a), F(a if b is None else b)
            self.lo = (a.numerator*D)//a.denominator
            self.hi = ceildiv(b.numerator*D, b.denominator)
        assert self.lo <= self.hi
    def __add__(a, b):
        b=I(b); return I(a.lo+b.lo, a.hi+b.hi, raw=True)
    __radd__=__add__
    def __neg__(a): return I(-a.hi,-a.lo,raw=True)
    def __sub__(a,b): return a+-I(b)
    def __rsub__(a,b): return I(b)+-a
    def __mul__(a,b):
        b=I(b); v=[a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi]
        return I(min(v)//D,ceildiv(max(v),D),raw=True)
    __rmul__=__mul__
    def inv(a):
        assert a.lo*a.hi>0, ('division by interval containing zero',a.out())
        if a.hi<0: return -(-a).inv()
        return I(D*D//a.hi,ceildiv(D*D,a.lo),raw=True)
    def __truediv__(a,b): return a*I(b).inv()
    def __rtruediv__(a,b): return I(b)*a.inv()
    def sq(a):
        if a.lo<=0<=a.hi: lo=0
        else: lo=min(a.lo*a.lo,a.hi*a.hi)//D
        return I(lo,ceildiv(max(a.lo*a.lo,a.hi*a.hi),D),raw=True)
    def sqrt(a):
        assert a.lo>=0
        low=isqrt(a.lo*D); high=isqrt(a.hi*D)
        if high*high<a.hi*D: high+=1
        return I(low,high,raw=True)
    def upper(a): return I(a.hi,a.hi,raw=True)
    def lower(a): return I(a.lo,a.lo,raw=True)
    def symmetric(a):
        m=max(abs(a.lo),abs(a.hi)); return I(-m,m,raw=True)
    def out(a,den=10**6):
        return [str(F((a.lo*den)//D,den)),
                str(F(ceildiv(a.hi*den,D),den))]
    def exp(a):
        def point(n):
            if n<0: return point(-n).inv()
            k=0
            while n> D*(2**k)//8: k+=1
            t=I(n,n,raw=True)/2**k
            term=I(1); sm=term
            for j in range(1,61):
                term=term*t/j; sm=sm+term
            # t<=1/8: omitted sum <=2(1/8)^61/61! <10^-100.
            assert F(2,8**61*factorial(61))<F(1,10**100)
            sm=sm+I(0,F(1,10**100))
            for _ in range(k): sm=sm.sq()
            return sm
        return I(point(a.lo).lo,point(a.hi).hi,raw=True)

class C:
    def __init__(self,r=0,i=0):
        if isinstance(r,C): self.r,self.i=r.r,r.i
        else: self.r,self.i=I(r),I(i)
    def __add__(a,b):
        b=C(b); return C(a.r+b.r,a.i+b.i)
    __radd__=__add__
    def __neg__(a): return C(-a.r,-a.i)
    def __sub__(a,b): return a+-C(b)
    def __rsub__(a,b): return C(b)+-a
    def __mul__(a,b):
        b=C(b); return C(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r)
    __rmul__=__mul__
    def norm2(a): return a.r.sq()+a.i.sq()
    def norm(a): return a.norm2().sqrt()
    def __truediv__(a,b):
        b=C(b); c=a*C(b.r,-b.i); n=b.norm2()
        return C(c.r/n,c.i/n)
    def __rtruediv__(a,b): return C(b)/a
    def error(a,e):
        e=I(e).symmetric(); return C(a.r+e,a.i+e)

def cube_root_3():
    l,h=D,2*D
    while h-l>1:
        m=(l+h)//2
        if m*m*m<=3*D**3: l=m
        else: h=m
    return I(l,h,raw=True)

def gamma_thirds(m):
    # Gamma((m+1)/3)=3 int_0^infty v^m exp(-v^3)dv, m=0,1.
    # Exact integrated alternating Taylor polynomial on [0,4].
    sm=F(0)
    for n in range(401):
        sm += (-1)**n * F(3*4**(3*n+m+1),(3*n+m+1)*factorial(n))
    rem=F(3*4**(3*401+m+1),(3*401+m+1)*factorial(401))
    assert rem<F(1,10**100)
    # Tail <= exp(-64)/16 (m=0), exp(-64)/4 (m=1).
    assert sum(F(64**j,factorial(j)) for j in range(101))>10**26
    return I(sm-rem,sm+F(1,10**26))

def atan_inv(n):
    sm=sum((-1)**j*F(1,(2*j+1)*n**(2*j+1)) for j in range(100))
    rem=F(1,201*n**201)
    return I(sm,sm+rem)

pi=16*atan_inv(5)-4*atan_inv(239)
c3=cube_root_3()
aa=1/(c3.sq()*gamma_thirds(1))
ap=-1/(c3*gamma_thirds(0))
omega=C(F(-1,2),I(3).sqrt()/2)

# A(z)=Ai(omega*z), A''=z A; Taylor recurrence c_(n+3)=c_n/((n+3)(n+2)).
coeff=[C(0) for _ in range(120)]
coeff[0]=C(aa); coeff[1]=omega*ap
for n in range(117): coeff[n+3]=coeff[n]/((n+3)*(n+2))
pure=[F(0) for _ in range(122)]
pure[0]=pure[1]=F(1)
for n in range(119): pure[n+3]=pure[n]/((n+3)*(n+2))
eps=F(1,10**35)
assert 2*(pure[120]*5**120+pure[121]*5**121)<eps
assert 2*(120*pure[120]*5**119+121*pure[121]*5**120)<eps

def airy_center(z):
    # All centers here have |z|<5. The two tails have ratio <1/2.
    y=C(0); dy=C(0)
    for a in reversed(coeff):
        dy=dy*z+y; y=y*z+a
    return y.error(eps),dy.error(eps)

def local_bound(y,dy,rho):
    # Integral equation on |h|<=rho, |z0+h|<=5:
    # M <= (|y0|+rho|y0'|)/(1-5rho^2/2).
    return ((y.norm().upper()+rho*dy.norm().upper())/
            (1-5*rho.sq()/2)).upper()

record={'arithmetic':'integer outward intervals on 10^-180 grid; no floats',
        'Ai0':aa.out(10**20),'Aip0':ap.out(10**20),'pi':pi.out(10**20)}
print('constants',record,flush=True)

# Cover every point of [-4,4] x [0,1/2] by 256*16 closed rectangles.
# Each has side 1/32, center offset modulus <=1/32.
rho=I(F(1,32)); strip_min=[]
for block in range(8):
    low=None
    for j in range(32):
        x=F(-4+block)+F(2*j+1,64)
        for k in range(16):
            p=F(2*k+1,64)
            y,dy=airy_center(C(x,p)); M=local_bound(y,dy,rho)
            lb=y.norm()-rho*(dy.norm().upper()+5*rho*M)
            low=lb.lo if low is None else min(low,lb.lo)
            assert lb.lo>D//8, (block,j,k,lb.out())
    strip_min.append(I(low,low,raw=True).out())
    print('strip',block,strip_min[-1],flush=True)
record['strip_A_lower']=strip_min

# Core integration at p=1/2: 1024 intervals of width 1/128.
Jcore=I(0); JPcore=I(0); core_rows=[]
rho=I(F(1,256)); h=rho.symmetric()
for block in range(8):
    js=I(0); ds=I(0)
    for j in range(128):
        x=F(-4+block)+F(2*j+1,256)
        y,dy=airy_center(C(x,F(1,2))); M=local_bound(y,dy,rho)
        yy=(y+dy*h).error(5*rho.sq()*M/2)
        dd=dy.error(5*rho*M)
        density=1/(8*pi*yy.norm2())
        derivative=2*(dd/yy).i*density
        js=js+density/128; ds=ds+derivative/128
    Jcore=Jcore+js; JPcore=JPcore+ds
    core_rows.append([js.out(),ds.out()])
    print('core',block,core_rows[-1],flush=True)
record['core_rows']=core_rows

# Negative-x tail: x=-y^2, 2<=y<=20, 2304 intervals of width 1/128.
# z=omega(-s+ip), sqrt(z)=exp(-i*pi/6)*sqrt(s-ip).
# zeta=(2/3)z^(3/2)=-(2i/3)(s-ip)^(3/2).
# DLMF 9.7.17 factor<=2 here. With two terms:
# |R_A|<=2*(385/10368)/|zeta|^2,
# |R_A'|<=2*(455/10368)/|zeta|^2.
Jtail=I(0); JPtail=I(0); tail_rows=[]
for block in range(2,20):
    js=I(0); ds=I(0)
    for j in range(128):
        y=I(F(block)+F(j,128),F(block)+F(j+1,128))
        s=y.sq(); p=I(F(1,2))
        R=(s.sq()+p.sq()).sqrt()
        u=((R+s)/2).sqrt(); v=p/(2*u)
        root=C(u,-v)
        zeta=C(-2*(s*v+p*u)/3,-2*(s*u-p*v)/3)
        zeta_abs2=4*(s.sq()+p.sq())*R/9
        erra=2*I(F(385,10368))/zeta_abs2
        errd=2*I(F(455,10368))/zeta_abs2
        S=(1-C(F(5,72))/zeta).error(erra.upper())
        T=(1+C(F(7,72))/zeta).error(errd.upper())
        dens=R.sqrt()*(2*zeta.r).exp()/(2*S.norm2())
        m=C(0,-1)*root*T/S
        js=js+(2*y*dens)/128
        ds=ds+(4*y*m.i*dens)/128
    Jtail=Jtail+js; JPtail=JPtail+ds
    tail_rows.append([js.out(),ds.out()])
    print('tail',block,tail_rows[-1],flush=True)
record['tail_rows']=tail_rows

# Analytic exterior budgets, proved in W13 text:
# x>=4: 0<=Jpart<=1/1000, |JPpart|<=1/100.
# y>=20: 0<=Jpart<=1/100000, |JPpart|<=1/1000.
J=Jcore+Jtail+I(0,F(101,100000))
JP=JPcore+JPtail+I(F(-11,1000),F(11,1000))
record['Jcore']=Jcore.out(); record['JPcore']=JPcore.out()
record['Jtail']=Jtail.out(); record['JPtail']=JPtail.out()
record['J_half']=J.out(); record['JP_half']=JP.out()
record['JP_plus_6J']= (JP+6*J).out()
assert JP.hi<0
assert (JP+6*J).lo>0
record['pass']=True
print('CERTIFICATE',json.dumps(record),flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
