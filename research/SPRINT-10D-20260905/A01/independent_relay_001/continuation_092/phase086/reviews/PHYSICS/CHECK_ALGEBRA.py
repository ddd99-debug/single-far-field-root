"""Supplemental exact review checks, not a scattering solve or theorem certificate.

The generic polynomial latitude test is auxiliary. The all-smooth-function
integration-by-parts proof is independently checked in FULL_REVIEW.md.
"""
import sympy as sp

u, k, t, r = sp.symbols('u k t r', positive=True, real=True)
c0, c1, c2, c3, m0, m1 = sp.symbols('c0 c1 c2 c3 m0 m1', real=True)
K = k*t
W = c0+c1*u+c2*u**2+c3*u**3
M = W/2+u*(2-u)*(m0+m1*u)
V = sp.expand(u*(2-u)*M)
A = sp.expand(u*W)
W0, W2 = W.subs(u,0), W.subs(u,2)

def check(name, expression):
    value = sp.simplify(sp.expand_trig(expression))
    if value != 0:
        raise AssertionError((name, value))
    print(name + ': EXACT_ZERO')

check('latitude_derivative_at_forward_pole', sp.diff(V,u).subs(u,0)-W0)
check('latitude_derivative_at_backward_pole', sp.diff(V,u).subs(u,2)+W2)
D1 = k*sp.integrate(A*sp.sin(K*u),(u,0,2))
r1 = (sp.diff(A,u).subs(u,2)*sp.sin(2*K)-sp.integrate(sp.diff(A,u,2)*sp.sin(K*u),(u,0,2)))/(k*t**2)
check('axial_IBP_remainder_sign', D1+2*W2*sp.cos(2*K)/t-r1)
H = k**2*sp.integrate(V*sp.cos(K*u),(u,0,2))
r2 = (-sp.diff(V,u,2).subs(u,2)*sp.sin(2*K)+sp.integrate(sp.diff(V,u,3)*sp.sin(K*u),(u,0,2)))/(k*t**3)
check('transverse_IBP_remainder_sign', H+(W2*sp.cos(2*K)+W0)/t**2-r2)
check('backward_endpoint_elimination', H-D1/(2*t)+W0/t**2+r1/(2*t)-r2)
fr, fi = sp.symbols('fr fi', real=True)
s = sp.exp(sp.I*k*r)*(fr+sp.I*fi)/(4*sp.pi*r)
check('outgoing_flux_4pi_normalization', sp.im(r**2*sp.conjugate(s)*sp.diff(s,r))-k*(fr**2+fi**2)/(16*sp.pi**2))
print('No floating-point evaluation, physical scattering computation, optimization, or theorem verification service was used.')
