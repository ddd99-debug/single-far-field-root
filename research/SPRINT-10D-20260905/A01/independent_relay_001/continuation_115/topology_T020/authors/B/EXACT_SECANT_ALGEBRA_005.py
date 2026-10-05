"""Tiny exact symbolic check: actual source secant jets and complete paired Q2.
No numerical anchor, PDE discretization, scan, or model/service request.
"""
import json
import sympy as s

t0 = s.symbols('t0', positive=True)
z, h, C, U = s.symbols('z h C U', real=True)
d0 = 1-t0
q2 = (t0+z/d0)**2+(t0*C*z)**2
q = s.sqrt(q2)
t = q/(d0+q)
phi = s.atan(t0*C*z/(t0+z/d0))

def at0(expr, var=z):
    return s.simplify(expr.subs(var, 0))

checks = {}
expected_t2 = t0*d0*C**2-2/d0
expected_phi2 = -2*C/(t0*d0)
checks['t_prime'] = s.simplify(at0(s.diff(t,z))-1)
checks['t_second'] = s.simplify(at0(s.diff(t,z,2))-expected_t2)
checks['phase_prime'] = s.simplify(at0(s.diff(phi,z))-C)
checks['phase_second'] = s.simplify(at0(s.diff(phi,z,2))-expected_phi2)
checks['phase_derivative_all_real_z'] = s.simplify(s.diff(phi,z)-t0**2*C/q2)
checks['C_zero_perfect_square'] = s.expand(q2.subs(C,0)-(t0+z/d0)**2)

# Exact fixed-wall source return in the SAME raw residual; G is factored on
# its REAL output coordinates, and no K(iP)=i K(P) rule is used.
tt=t0+h
beta=(1-tt)/d0
a=tt*s.cos(C*h)-beta*t0
b=-tt*s.sin(C*h)
Su=d0*a*U-beta*h*U
Sc=d0*a*C+b/t0
S2u=at0(s.diff(Su,h,2),h)/2
S2c=at0(s.diff(Sc,h,2),h)/2
checks['frozen_source_linear_u']=at0(s.diff(Su,h),h)
checks['frozen_source_linear_phase']=at0(s.diff(Sc,h),h)
checks['whole_secant_return_u_increment']=s.simplify(-S2u-(-U/d0+t0*d0*C**2*U/2))
checks['whole_secant_return_phase_increment']=s.simplify(-S2c-(C/t0+t0*d0*C**3/2))

# Same result from source path acceleration versus the true graph, retaining
# the complete graph acceleration as an unevaluated real vector.
checks['second_route_u']=s.simplify(expected_t2*U/2+S2u)
checks['second_route_phase']=s.simplify((expected_t2*C-expected_phi2)/2+S2c)

result={
 'scope':'Exact symbolic source identities only; no new PDE/domain/sign bound',
 'parameters':'formal t0 in (0,1), real C,U; no numeric substitution',
 'checks':{k:str(s.simplify(v)) for k,v in checks.items()},
 'all_zero':all(s.simplify(v)==0 for v in checks.values()),
 't_second':str(expected_t2),
 'phase_second':str(expected_phi2),
 'frozen_source_quadratic_u':str(s.simplify(S2u)),
 'frozen_source_quadratic_phase':str(s.simplify(S2c)),
 'C_zero_holomorphic_branch':'q=t0+z/(1-t0); its zero is not a square-root branch point'
}
print(json.dumps(result,indent=2))
assert result['all_zero']
