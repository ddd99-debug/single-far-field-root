"""Exact standard-library algebra checks; no scattering computation or numerical claim."""
from fractions import Fraction as F
import json


def add(*ps):
    out = {}
    for p in ps:
        for key, val in p.items():
            out[key] = out.get(key, F(0)) + val
    return {key: val for key, val in out.items() if val}


def scale(p, value):
    return {key: val * value for key, val in p.items() if val * value}


def mul(p, q):
    out = {}
    for a, av in p.items():
        for b, bv in q.items():
            key = tuple(x + y for x, y in zip(a, b))
            out[key] = out.get(key, F(0)) + av * bv
    return {key: val for key, val in out.items() if val}


def deriv(p):
    # Monomial t^a sin(t)^b cos(t)^c, with integer a and nonnegative b,c.
    out = {}
    for (a, b, c), val in p.items():
        terms = []
        if a:
            terms.append(((a - 1, b, c), val * a))
        if b:
            terms.append(((a, b - 1, c + 1), val * b))
        if c:
            terms.append(((a, b + 1, c - 1), -val * c))
        for key, v in terms:
            out[key] = out.get(key, F(0)) + v
    return {key: val for key, val in out.items() if val}


def mon(a, b=0, c=0, coeff=1):
    return {(a, b, c): F(coeff)}


def at_j1_root(p):
    # Exact relation sin(rho)=rho*cos(rho), not an approximate root.
    out = {}
    for (a, b, c), val in p.items():
        key = (a + b, 0, b + c)
        out[key] = out.get(key, F(0)) + val
    return {key: val for key, val in out.items() if val}


j0 = mon(-1, 1)
j1 = add(mon(-2, 1), mon(-1, 0, 1, -1))
j2 = add(mon(-3, 1, 0, 3), mon(-1, 1, 0, -1), mon(-2, 0, 1, -3))
ode = add(deriv(deriv(j1)), mul(mon(-1, coeff=2), deriv(j1)),
          mul(add(mon(0), mon(-2, coeff=-2)), j1))
assert ode == {}
primitive = mul(mon(3, coeff=F(1, 2)), add(mul(j1, j1), scale(mul(j0, j2), -1)))
norm_residual = add(deriv(primitive), scale(mul(mon(2), mul(j1, j1)), -1))
assert norm_residual == {}
assert at_j1_root(j1) == {}
assert at_j1_root(deriv(j1)) == mon(0, 0, 1)
assert at_j1_root(primitive) == mon(3, 0, 2, F(1, 2))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def unit(u, v):
    z = 1 + u*u + v*v
    return [2*u/z, 2*v/z, (1-u*u-v*v)/z]


checks = 0
for i in range(-3, 4):
    for j in range(-3, 4):
        n = unit(F(i, 3), F(j, 4))
        d = unit(F(i+1, 5), F(j-1, 6))
        assert dot(n, n) == dot(d, d) == 1
        tangent_seed = [F(2), F(-3), F(5)]
        current = [x-dot(n, tangent_seed)*y for x, y in zip(tangent_seed, n)]
        assert dot(n, current) == 0
        a = [F(i+2), F(j-3), F(7)]
        k, qabs2 = F(7, 3), F(5, 2)
        B = [[(n[r]*current[s]+current[r]*n[s])/2
              -k*qabs2*(d[r]*n[s]+n[r]*d[s])/2 for s in range(3)]
             for r in range(3)]
        form = sum(a[r]*B[r][s]*a[s] for r in range(3) for s in range(3))
        assert form == dot(a, n)*dot(a, current)-k*qabs2*dot(a, d)*dot(a, n)
        assert sum(B[r][r] for r in range(3)) == -k*qabs2*dot(n, d)
        checks += 1

print(json.dumps({
    "status": "EXACT_ALGEBRA_CHECKS_PASSED",
    "arithmetic": "Python fractions.Fraction; formal trigonometric Laurent polynomials",
    "spherical_j1_ode_residual": "0 exactly",
    "radial_norm_primitive_residual": "0 exactly",
    "root_relation": "sin(rho)=rho*cos(rho), exact symbolic substitution",
    "j1_derivative_at_root": "cos(rho)",
    "radial_primitive_at_root": "rho^3*cos(rho)^2/2",
    "rational_tensor_spot_checks": checks,
    "proof_scope": "Formal ODE/primitive identities exact; tensor spot checks supplement the all-variable proof in PROOF.md.",
    "physical_scattering_computation": False,
    "original_terminal_problem": "UNRESOLVED"
}, indent=2))
