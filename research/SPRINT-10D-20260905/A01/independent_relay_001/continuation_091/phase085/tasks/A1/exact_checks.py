"""Exact symbolic algebra diagnostics, not a scattering computation."""
import json
import sympy as s

x, t, k = s.symbols('x t k', real=True)
u, z = s.Function('u')(x), s.Function('z')(x)
ratio = z / (s.I * u)
identity = s.simplify(s.diff(u**2 * s.diff(ratio, x), x) - (u*s.diff(z,x,2)-z*s.diff(u,x,2))/s.I)
assert identity == 0

h, hprime, ampgrad, bgrad, phgrad, blap = s.symbols('h hprime ampgrad bgrad phgrad blap', real=True)
qb, b, Lqb = s.symbols('qb b Lqb')
u_series = qb*t - h*qb*t**2/2 + Lqb*t**3/6
# L(b qb) = b L(qb) - qb Delta(b) - 2 grad(b).grad(qb).
grad_log_qb = ampgrad - s.I*phgrad
z_series = s.I*b*qb*t - h*s.I*b*qb*t**2/2 + s.I*(b*Lqb-qb*blap-2*qb*bgrad*grad_log_qb)*t**3/6
quotient = s.series(z_series/(s.I*u_series),t,0,3).removeO().expand()
expected = b - t**2*(blap+2*bgrad*ampgrad-2*s.I*bgrad*phgrad)/6
quotient_check = s.simplify(quotient-expected)
assert quotient_check == 0

q,zeta,Lq,Lzeta=s.symbols('q zeta Lq Lzeta')
Us=q*t-h*q*t**2/2+Lq*t**3/6
Zs=zeta*t-h*zeta*t**2/2+Lzeta*t**3/6
coef4=s.expand(Us*Zs).coeff(t,4)
assert s.simplify(coef4-(q*Lzeta+zeta*Lq)/6-h**2*q*zeta/4)==0

alpha=8*s.pi**2*s.I/k
normalization_check=s.simplify(alpha/(4*s.pi)-2*s.pi*s.I/k)
assert normalization_check == 0

out={
  'kind':'exact symbolic diagnostics only',
  'scattering_solve':False,
  'floating_point_arithmetic':False,
  'quotient_divergence_identity':str(identity),
  'quotient_normal_series_difference':str(quotient_check),
  'product_fourth_coefficient':str(coef4),
  'incoming_normalization_difference':str(normalization_check),
  'all_assertions_passed':True,
}
print(json.dumps(out,indent=2))
