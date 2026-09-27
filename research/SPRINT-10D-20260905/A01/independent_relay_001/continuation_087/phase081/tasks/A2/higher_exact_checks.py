"""Exact local differential-algebra checks. No numerical scattering approximation."""
from fractions import Fraction as F
from math import factorial
import json

Z = (F(0), F(0))


def z(a, b=0):
    return (F(a), F(b))


def add(*xs):
    return (sum(x[0] for x in xs), sum(x[1] for x in xs))


def scale(c, x):
    return (c*x[0], c*x[1])


def mul(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def conj(x):
    return (x[0], -x[1])


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cdot(a, b):
    return add(*(scale(x, y) for x, y in zip(a, b)))


def project(n, v):
    nv = cdot(n, v)
    return [add(v[i], scale(-n[i], nv)) for i in range(3)]


def unit(u, v):
    den = 1+u*u+v*v
    return [2*u/den, 2*v/den, (1-u*u-v*v)/den]


directions = [unit(F(0), F(0)), unit(F(1, 2), F(1, 3)), unit(F(-2, 3), F(1, 4))]
coefficients = [z(2, -1), z(F(1, 3), 4), z(-2, F(5, 7))]
k = F(7, 3)
u = add(*coefficients)
grad = [add(*(mul(z(0, k*t[i]), c) for t, c in zip(directions, coefficients))) for i in range(3)]
hess = [[add(*(scale(-k*k*t[i]*t[j], c) for t, c in zip(directions, coefficients))) for j in range(3)] for i in range(3)]
assert add(*(hess[i][i] for i in range(3))) == scale(-k*k, u)

recursion_checks = 0
morawetz_checks = 0
for p in range(-2, 3):
    for q in range(-2, 3):
        n = unit(F(p, 3), F(q, 4))
        d = unit(F(1, 4), F(-1, 3))
        a = [F(p+1), F(q-2), F(3)]
        R = F(5, 2)
        H = 2/R
        an = dot(a, n)
        at = [a[i]-an*n[i] for i in range(3)]
        A, B = u, cdot(n, grad)
        gradA = project(n, grad)
        Hn = [cdot(n, row) for row in hess]
        gradB = [add(x, scale(1/R, y)) for x, y in zip(project(n, Hn), gradA)]
        lapA = add(scale(-k*k, u), scale(-1, cdot(n, Hn)), scale(-H, B))
        ikad = z(0, k*dot(a, d))
        Anew = add(cdot(at, gradA), scale(an, B), scale(-1, mul(ikad, A)))
        Bnew = add(cdot(at, gradB), scale(-H*an, B), scale(-1, mul(ikad, B)),
                   scale(-an, add(lapA, scale(k*k, A))), scale(-1/R, cdot(at, gradA)))
        Adirect = add(cdot(a, grad), scale(-1, mul(ikad, u)))
        Bdirect = add(cdot(n, [cdot(a, row) for row in hess]), scale(-1, mul(ikad, B)))
        assert Anew == Adirect
        assert Bnew == Bdirect
        recursion_checks += 1

        # Evaluate the unsimplified divergence of Q at X=R*n.
        X = [R*t for t in n]
        radial = cdot(n, grad)
        M = add(cdot(X, grad), mul(z(1, -k*R), u))
        grad_conjM = [add(mul(z(2, k*R), conj(grad[i])),
                          conj(cdot(X, hess[i])), mul(z(0, k*n[i]), conj(u))) for i in range(3)]
        divergence = 2*add(*(mul(x, y) for x, y in zip(grad_conjM, grad)))[0]
        divergence += 2*mul(conj(M), scale(-k*k, u))[0]
        gu2 = sum(mul(conj(v), v)[0] for v in grad)
        u2 = mul(conj(u), u)[0]
        divergence += 3*(k*k*u2-gu2)
        grad_u2 = [2*mul(conj(u), g)[0] for g in grad]
        grad_gu2 = [2*add(*(mul(conj(grad[j]), hess[i][j]) for j in range(3)))[0] for i in range(3)]
        divergence += dot(X, [k*k*grad_u2[i]-grad_gu2[i] for i in range(3)])
        residual = add(radial, mul(z(0, -k), u))
        positive_bulk = gu2-mul(conj(radial), radial)[0]+mul(conj(residual), residual)[0]
        assert divergence == positive_bulk
        assert positive_bulk >= 0
        morawetz_checks += 1

hankel_checks = 0
for ell in range(51):
    cs = [F(factorial(2*m)*factorial(ell+m), 2**(2*m)*factorial(m)**2*factorial(ell-m)) for m in range(ell+1)]
    assert cs[0] == 1
    for m in range(ell):
        assert cs[m+1] == F((2*m+1)*(ell*(ell+1)-m*(m+1)), 2*(m+1))*cs[m]
    for t in (F(1, 3), F(2), F(7, 2)):
        mod2 = sum(cs[m]*t**(-2*m-2) for m in range(ell+1))
        derivative = sum((-2*m-2)*cs[m]*t**(-2*m-3) for m in range(ell+1))
        assert derivative/(2*mod2) <= -1/t
        hankel_checks += 1

print(json.dumps({
    "status": "EXACT_DIFFERENTIAL_ALGEBRA_CHECKS_PASSED",
    "arithmetic": "fractions.Fraction and exact Gaussian rational pairs",
    "complete_boundary_recursion_checks": recursion_checks,
    "unsimplified_Morawetz_divergence_checks": morawetz_checks,
    "Hankel_log_derivative_rational_checks": hankel_checks,
    "Hankel_degrees_checked": "0 through 50; all-degree proof separately supplied",
    "field_scope": "Exact finite entire-plane-wave jets at a point, used solely to test differential identities",
    "physical_scattering_computation": False,
    "limitations": "Checks supplement the general symbolic proofs; no physical counterpair or finite-mode scattering equality asserted"
}, indent=2))
