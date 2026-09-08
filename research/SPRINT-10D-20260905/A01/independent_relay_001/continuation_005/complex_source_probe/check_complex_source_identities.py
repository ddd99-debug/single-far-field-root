"""Exact symbolic audit of the single-complex-source obstruction."""
from pathlib import Path

names = ["eta", "a", "k", "B", "R", "E", "xi"]
n = len(names)

def const(c):
    return {} if not c else {(0,) * n: c}

def var(name):
    p = [0] * n
    p[names.index(name)] = 1
    return {tuple(p): 1}

def add(*items):
    out = {}
    for item in items:
        for p, c in item.items():
            out[p] = out.get(p, 0) + c
    return {p: c for p, c in out.items() if c}

def scale(c, p):
    return {m: c * v for m, v in p.items() if c * v}

def mul(*items):
    out = const(1)
    for item in items:
        new = {}
        for p, c in out.items():
            for q, d in item.items():
                r = tuple(a + b for a, b in zip(p, q))
                new[r] = new.get(r, 0) + c * d
        out = {p: c for p, c in new.items() if c}
    return out

def power(p, m):
    return mul(*([p] * m)) if m else const(1)

def partial(p, name):
    j = names.index(name)
    out = {}
    for exponents, c in p.items():
        if exponents[j]:
            q = list(exponents)
            q[j] -= 1
            out[tuple(q)] = c * exponents[j]
    return out

eta, a, k, B, R, E, xi = map(var, names)
def derivative(p):
    # E=exp(2*k*eta), B=C^2; other variables are constants here.
    return add(partial(p, "eta"), mul(const(2), k, E, partial(p, "E")))

reduced_phase = add(
    mul(k, add(a, scale(-1, eta)), add(mul(k, R), scale(-1, eta))),
    scale(-1, mul(k, add(R, scale(-1, power(eta, 2))))),
    mul(a, add(const(1), scale(-1, mul(k, eta)))))
linear_coefficient = add(mul(power(k, 2), add(a, scale(-1, eta))), scale(-1, k))
quadratic = add(a, scale(-2, mul(k, a, eta)), scale(2, mul(k, power(eta, 2))))
assert reduced_phase == add(mul(linear_coefficient, R), quadratic)
obstruction = add(mul(linear_coefficient, B, E), quadratic)
third = derivative(derivative(derivative(obstruction)))
assert third == mul(const(4), B, power(k, 4), E,
                    add(scale(2, mul(k, a)), scale(-2, mul(k, eta)), const(-5)))
assert add(derivative(third), scale(-2, mul(k, third))) == \
       mul(const(-8), B, power(k, 5), E)
geometry_real = add(
    mul(add(power(xi, 2), power(a, 2)), add(power(a, 2), scale(-1, power(eta, 2)))),
    mul(power(xi, 2), power(eta, 2)),
    scale(-1, power(a, 4)),
    scale(-1, mul(power(a, 2), add(power(xi, 2), scale(-1, power(eta, 2))))))
assert not geometry_real
jacobian_numerator = add(
    mul(power(xi, 2), add(power(a, 2), scale(-1, power(eta, 2)))),
    mul(power(eta, 2), add(power(xi, 2), power(a, 2))))
assert jacobian_numerator == mul(power(a, 2), add(power(xi, 2), power(eta, 2)))
lines = [
    "PASS oblate-coordinate squared-radius identity after multiplying by a^2",
    "PASS coordinate Jacobian numerator = a^2*(xi^2+eta^2)",
    "PASS a*xi*Theta' reduction = [k^2*(a-eta)-k]*R+a-2*k*a*eta+2*k*eta^2",
    "PASS E''' = 4*C^2*k^4*exp(2*k*eta)*(2*k*a-2*k*eta-5)",
    "PASS E''''-2*k*E''' = -8*C^2*k^5*exp(2*k*eta)",
    "Exact integer sparse-polynomial arithmetic; no sampled parameter values.",
    "For k>0,C>0, the last expression is nonzero for every real eta.",
    "Branch geometry and the C1 surface implication are proved in the manuscript."
]
output = "\n".join(lines) + "\n"
Path(__file__).with_name("COMPLEX_SOURCE_IDENTITY_OUTPUT.txt").write_text(output, encoding="utf-8")
print(output, end="")
