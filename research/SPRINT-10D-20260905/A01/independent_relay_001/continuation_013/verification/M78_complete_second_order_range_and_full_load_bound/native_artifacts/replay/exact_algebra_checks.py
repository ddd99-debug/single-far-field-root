"""Exact checks of second-order normalization; no frozen code imports."""
from fractions import Fraction as F
from pathlib import Path
import json

class Q:
    def __init__(self,r=0,i=0): self.r,self.i=F(r),F(i)
    def __add__(self,o):
        o=o if isinstance(o,Q) else Q(o)
        return Q(self.r+o.r,self.i+o.i)
    __radd__=__add__
    def __neg__(self): return Q(-self.r,-self.i)
    def __sub__(self,o): return self+-o if isinstance(o,Q) else self+Q(-o)
    def __rsub__(self,o): return Q(o)+-self
    def __mul__(self,o):
        o=o if isinstance(o,Q) else Q(o)
        return Q(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=o if isinstance(o,Q) else Q(o)
        den=o.r**2+o.i**2
        z=self*o.conj()
        return Q(z.r/den,z.i/den)
    def __pow__(self,n):
        z=Q(1)
        for _ in range(n): z=z*self
        return z
    def conj(self): return Q(self.r,-self.i)
    def norm2(self): return self.r**2+self.i**2
    def __eq__(self,o):
        o=o if isinstance(o,Q) else Q(o)
        return self.r==o.r and self.i==o.i

checks=0
samples=[]
# Rational circle and polar points; Ψ has modulus σ.
for psi in (Q(F(12,25),F(16,25)),Q(F(-3,5),F(4,5)),Q(0)):
    sig2=psi.norm2()
    for n in range(1,13):
        kap=F((-1)**n*(n+1),n+2)
        radius=F(n+3,2)
        kval=Q(F(n,3),F(2-n,5))
        pval=Q(F(2*n+1,7),F(n+4,9))
        lval=Q(F(1-n,4),F(3*n,8))
        speed=-(psi*kval+psi.conj()*kval.conj())/kap
        assert speed.i==0
        checks+=1
        derivative=pval+psi**2*lval
        full=-2*speed*derivative
        factored=(2/kap)*(psi.conj()*kval.conj()*pval
                  +psi*(kval*pval+sig2*kval.conj()*lval)
                  +psi**3*kval*lval)
        assert full==factored
        checks+=1
        accel=F(n-2,7)
        gamma=Q(accel)-2*speed-2*speed**2/radius
        direct=-2*speed*(derivative-kap*psi)
        direct=direct+(2*kap/radius)*speed**2*psi-kap*accel*psi
        adjusted=full-kap*gamma*psi
        assert direct==adjusted
        checks+=1

# Projection moments evaluated by exact polynomial integration.
moment2=F(2)-F(2,3)
moment4=F(2)-2*F(2,3)+F(2,5)
assert moment2==F(4,3)
assert moment4==F(16,15)
assert F(3,4)*moment4==F(4,5)
checks+=3

# Both dipole projections match once R² Im I_R is conserved.
moment=F(13,7)
c=-F(3,2)*moment
for radius,kap,re_i,dload in (
    (F(9,2),F(-2,9),F(5,3),Q(F(3,2),F(-2,7))),
    (F(31,4),F(4,31),F(-7,5),Q(F(-5,4),F(11,9)))):
    ival=Q(re_i,moment/radius**2)
    hload=(F(3,2)/kap)*ival
    yval=-1/(radius**2*kap)
    acoef=hload.r/kap
    bcoef=(F(5,4)/kap)*dload.conj()
    assert hload-kap*acoef==Q(0,c*yval)
    assert dload-(F(4,5)*kap)*bcoef.conj()==0
    checks+=2

# Exact arbitrary-radial-data Wronskian test, not a Bessel approximation.
for n in range(1,30):
    radius=F(n+1,3)
    jval,yval,jprime=F(n+2,5),F(3*n-1,7),F(2*n+3,11)
    yprime=(1/radius**2+jprime*yval)/jval
    hval,hprime=Q(jval,yval),Q(jprime,yprime)
    pcoef=Q(F(n-3,2),F(n+2,3))
    ucoef=Q(F(2-n,5),F(n+7,13))
    wave=pcoef*jval+ucoef*hval
    d_wave=pcoef*jprime+ucoef*hprime
    flux=radius**2*(wave.conj()*d_wave).i
    expected=ucoef.norm2()+(pcoef.conj()*ucoef).r
    assert flux==expected
    checks+=1

out={"arithmetic":"fractions.Fraction; exact Gaussian rational pair arithmetic",
     "assertions_passed":checks,
     "scope":"Finite exact algebra/normalization identities. Not an infinite-system numerical certificate or full second-order realization.",
     "projection_constants":{"central":"3/4","side_dipole":"4/5"},
     "quadratic_path":"R+epsilon*f+epsilon^2*g/2; U0+epsilon*(Wp-U0)+epsilon^2*Z/2",
     "tested":"full load; interpolation adjustment; low paired projections; radial flux"}
dest=Path(__file__).resolve().parent/"EXACT_ALGEBRA_OUTPUT.json"
dest.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps(out,indent=2))

