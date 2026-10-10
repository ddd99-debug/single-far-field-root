"""Tiny exact algebra only: E2 moments and finite constants, no scattering solve."""
import sympy as s
from pathlib import Path
import json

j,c=s.symbols('j c', real=True)
wp=3*(j+1)*(j+2)/(2*(2*j+1)*(2*j+3))
wm=3*j*(j-1)/(2*(2*j+1)*(2*j-1))
w0=j*(j+1)/((2*j-1)*(2*j+3))
assert s.factor(wp+wm+w0-1)==0
moments={}
for m in range(1,7):
    expr=s.cancel(wp*(2*j+3)**m+wm*(-2*j+1)**m)
    reduced=s.rem(s.Poly(expr,j),s.Poly(j*j+j-2*c,j)).as_expr().expand()
    assert not reduced.has(j)
    moments[str(m)]=str(reduced)

mu=s.symbols('mu')
f=s.Function('f')(mu)
L=lambda h:s.expand(-s.diff((1-mu*mu)*s.diff(h,mu),mu)/2)
T0=s.Rational(15,2)*(1+mu)**2
rhs=s.Rational(15,2)*((1+mu)**2*(f*L(f)-2*(1-mu)*f*s.diff(f,mu))+f*f*(1+mu)*(3*mu-1))
assert s.expand(f*L(f*T0)-rhs)==0

# Conservative rational bounds: 2<exp(1)<3, so exp(36)<=3^36;
# the old CB has strict lower bound 3888*exp(108)>3888*2^108.
# For useful comparison keep x=exp(36)>1 symbolic instead of this weak lower.
x=s.symbols('x',positive=True)
Lam=s.Integer(36)
Cpoly=(Lam**4+21*Lam**3+135*Lam**2+258*Lam+90)/72
D=s.Integer(234)
C=Cpoly*x
K=C+2*(D+C)**2
E=x*Lam*(Lam+3)/6
CN=2*E+Lam+2
CS=x*(2*Lam**3+9*Lam**2+6*Lam)/6
CK=30*(K+50000)
CQ=s.expand(CK+800*CN+450+30*CS)
CB=s.expand(9+3*x*((36*x+1)**2+72))

# x=e^36>2^36; prove a crude CQ < CB/100 at that range by
# termwise positive-coefficient domination after writing x=x0+y.
y=s.symbols('y',nonnegative=True)
diff=s.Poly(s.expand((CB-100*CQ).subs(x,s.Integer(2)**36+y)),y)
coeffs=diff.all_coeffs()
assert all(v>0 for v in coeffs)
out={
 'E2_unscaled_central_moments_c_equals_jj1_over2':moments,
 'differential_identity':'EXACT_ZERO',
 'C36_polynomial_factor':str(Cpoly),
 'C_N':str(CN), 'C_S':str(CS), 'C_K':str(s.expand(CK)),
 'C_quadratic':str(CQ), 'old_C_B':str(CB),
 'comparison':'C_quadratic < old_C_B/100 for x=exp(36)>2^36',
 'positive_difference_coefficients_x_shift_2power36':[str(v) for v in coeffs],
 'no_numeric_scattering':True,
}
outpath=Path(__file__).with_name('EXACT_QUADRATIC_ALGEBRA_RETURN.json')
outpath.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
