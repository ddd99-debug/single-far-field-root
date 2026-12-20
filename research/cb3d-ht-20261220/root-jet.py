"""Check the finite coefficient and margin calculations in roots (B3)-(B5).
The existence and convergence of the series are separate analytic steps.
"""
import json
from pathlib import Path
from hashlib import sha256
import sympy as S

if not __debug__:
    raise RuntimeError("Please enable assertions.")
X,t,s,v=S.symbols("Y t s sigma",real=True)
R=8
r=X+R
def cut(f,n):
    return S.expand(sum(c*X**a*t**b for (a,b),c in S.Poly(f,X,t).terms() if a+b<=n))

# s=sin(phi). The determined coefficients through this order depend
# polynomially on s. The PDE is multiplied by r^2 (1-t^2).
def op(u):
    return S.expand((1-t*t)*(r*r*(S.diff(u,X,2)+u)+2*r*S.diff(u,X))
      +(1-t*t)**2*S.diff(u,t,2)-2*t*(1-t*t)*S.diff(u,t)
      +(1-s*s)*S.diff(u,s,2)-s*S.diff(u,s))

U=X**2+S.I*v*X**4+t*r*X**2*s
for b in (2,3,4):
    forcing=cut(op(U),2).coeff(t,b-2)
    U=S.expand(U-t**b*forcing/(b*(b-1)))
assert cut(op(U),2)==0
assert U.subs(t,0)==X**2+S.I*v*X**4
assert S.expand(S.diff(U,t).subs(t,0)-r*X**2*s)==0
assert cut(U,2)==X**2-R**2*t**2
assert S.expand(S.im(U)-v*S.re((X+S.I*R*t)**4))==0

def root(e):
    y=e*R*t
    for j in (2,3):
        err=S.expand(U.subs(X,y)).coeff(t,j+1)
        y=S.expand(y-err*t**j/(2*e*R))
    assert cut(U.subs(X,y),4)==0
    return y

a,b=root(1),root(-1)
assert S.expand(a.subs({t:-t,s:-s})-b)==0
g=cut(((a-b)/2)**2,4)
m=S.expand(R+(a+b)/2)
assert S.im(m)==0
assert S.im(g)==16384*v*t**4
assert S.im(g.subs(v,0))==0
assert S.expand(S.re(a-b).coeff(t,1))==2*R

# The far field is i*s0 + H, ||H||_infty < 1/10, s0=c*pi.
# Use pi>3 in both the leading magnitude and the error bound.
Q=S.Rational
margins={}
for c in (3,5):
    leading=Q(c*c,4)-c
    loss=Q(2*c,40)+Q(1,1200)+Q(1,10)
    assert S.sign(leading)==c-4
    gap=abs(leading)*3-loss
    assert gap>0
    margins[str(c)]=dict(sign=int(S.sign(leading)),absolute_gap_above=str(gap))
outer=1-Q(1,8)-Q(5,36)
assert outer>Q(2,3)
# Under B*rho <= 1 and B*a0 <= rho^2/4, the two errors
# are <= rho^2/6 and rho^2/4. The contour stays off the zeros.
contour=1-Q(1,6)-Q(1,4)
assert contour>=Q(1,2)
volume_over_pi=2*Q(31,4)**2*2*2
assert volume_over_pi==Q(961,2)
print(json.dumps(dict(source_sha256=sha256((Path(__file__).resolve().parent/'author'/'roots.md').read_bytes()).hexdigest(),
    data="L=4, R=8, delta=1, s=sin(phi), Y=r-8",
    verified_degrees={"U":4,"r":3,"m":3,"g":4},
    helmholtz_through_order_two="0",U=str(U),Y_plus=str(a),Y_minus=str(b),midpoint=str(m),
    squared_half_gap=str(g),imaginary_t4=str(S.im(g).coeff(t,4)),
    forward_optical_at_multiples_of_pi=margins,outer_above=str(outer),
    contour_min_over_rho_squared_at_least=str(contour),
    normalized_volume_difference_over_pi_at_least=str(volume_over_pi)),indent=2))
