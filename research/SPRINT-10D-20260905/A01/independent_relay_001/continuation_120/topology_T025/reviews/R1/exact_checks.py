"""R1: bounded exact rational algebra only. No PDE solve or floating point.

Independent implementation of the recurrences in EXACT_SEED_B.md, and
Legendre integrals used in PROOF_B.md. Uses only Python standard library.
"""
from fractions import Fraction as F
import json


def add(a, b):
    out = a.copy()
    for key, value in b.items():
        out[key] = out.get(key, F(0)) + value
    return {key: value for key, value in out.items() if value}


def scale(a, c):
    return {key: value * c for key, value in a.items() if value * c}


def mul(a, b):
    out = {}
    for x, v in a.items():
        for y, w in b.items():
            key = tuple(i + j for i, j in zip(x, y))
            out[key] = out.get(key, F(0)) + v * w
    return {key: value for key, value in out.items() if value}


def power(a, n):
    out = {(0,) * len(next(iter(a))): F(1)}
    for _ in range(n):
        out = mul(out, a)
    return out


# Elements (c0,c1) in Q[s,p][r]/(r^2-s*r+p).
zero = {}
one = {(0, 0): F(1)}
s = {(1, 0): F(1)}
p = {(0, 1): F(1)}


def r_times(pair):
    c0, c1 = pair
    return scale(mul(p, c1), -1), add(c0, mul(s, c1))


def next_pair(cur, prev, l):
    r2prev = r_times(r_times(prev))
    return tuple(add(scale(cur[i], 2 * l + 1), scale(r2prev[i], -1))
                 for i in range(2))


A = [(one, zero), (one, zero)]
B = [(zero, zero), (zero, scale(one, -1))]
for l in range(1, 6):
    A.append(next_pair(A[l], A[l - 1], l))
    B.append(next_pair(B[l], B[l - 1], l))

# Substitute s^2 = (2*p^2+35*p+75)/5, never approximate pi or a,b.
s2 = {(0,): F(15), (1,): F(7), (2,): F(2, 5)}


def substitute(poly):
    out = {}
    for (s_degree, p_degree), coeff in poly.items():
        assert s_degree % 2 == 0, (s_degree, p_degree)
        term = mul(power(s2, s_degree // 2), {(p_degree,): coeff})
        out = add(out, term)
    return out


expected = [[], [1], [9, 3], [],
            [-4725, -3150, -600, -32],
            [-382725, -255150, -48195, -2457, F(-9, 5)],
            [-39293100, -23856525, -3206385, 163863,
             F(189126, 5), F(5901, 5)]]
q_output = []
for l in range(7):
    q = substitute(add(mul(A[l][1], B[l][0]),
                       scale(mul(B[l][1], A[l][0]), -1)))
    want = {(i,): F(c) for i, c in enumerate(expected[l]) if c}
    assert q == want, (l, q, want)
    q_output.append({"l": l,
                     "Q_coefficients_ascending_p": [str(c) for c in expected[l]],
                     "matches": True})

q6_positive_bound = F(163863) * 5 + F(189126, 5) * 25 + F(5901, 5) * 125
assert q6_positive_bound == 1912470 < 3206385

# Independent Legendre recurrence and exact integration on [-1,1].
P = [{(0,): F(1)}, {(1,): F(1)}]
x = {(1,): F(1)}
for l in range(1, 4):
    P.append(scale(add(scale(mul(x, P[l]), 2*l+1),
                       scale(P[l-1], -l)), F(1, l+1)))


def derivative(a):
    return {(i-1,): i*c for (i,), c in a.items() if i}


def integrate(a):
    return sum((2*c/F(i+1) for (i,), c in a.items() if i % 2 == 0), F(0))


weight = {(1,): F(1), (3,): F(-1)}
integrals = {
    "mu(1-mu^2)(mu P3'-P3)": integrate(mul(weight, add(mul(x, derivative(P[3])), scale(P[3], -1)))),
    "mu(1-mu^2)P2'": integrate(mul(weight, derivative(P[2]))),
    "mu(1-mu^2)P4'": integrate(mul(weight, derivative(P[4]))),
    "mu P3 P2": integrate(mul(x, mul(P[3], P[2]))),
    "mu P3 P4": integrate(mul(x, mul(P[3], P[4]))),
    "mu P1": integrate(mul(x, P[1])),
    "P1 P3": integrate(mul(P[1], P[3])),
    "P1 P3^2": integrate(mul(P[1], mul(P[3], P[3]))),
    "P3^3": integrate(mul(P[3], mul(P[3], P[3]))),
    "mu(1-mu^2)P3'": integrate(mul(weight, derivative(P[3]))),
}
assert list(integrals.values()) == [F(4,7), F(4,5), F(0), F(6,35), F(8,63), F(2,3), F(0), F(0), F(0), F(0)]
assert mul(x, P[3]) == add(scale(P[2], F(3,7)), scale(P[4], F(4,7)))

print(json.dumps({
    "arithmetic": "exact fractions and finite polynomial recurrences only",
    "Q0_to_Q6": q_output,
    "Q6_positive_part_over_p_squared_bound": str(q6_positive_bound),
    "angular_integrals": {k: str(v) for k, v in integrals.items()},
    "mu_P3_product_identity": True,
    "all_assertions_passed": True,
    "limits": "No floating point, no scattering solve, no eigenvalue computation, no proof-service call."
}, indent=2))
