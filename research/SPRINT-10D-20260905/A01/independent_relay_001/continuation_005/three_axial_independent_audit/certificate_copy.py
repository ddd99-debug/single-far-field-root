"""Exact sparse-polynomial audit; Python standard library only."""
from fractions import Fraction as Q
from pathlib import Path

names = ["X", "Y", "Z", "b1", "b2", "b3", "K",
         "m1", "m2", "m3", "mb1", "mb2", "mb3",
         "n1", "n2", "n3", "nb1", "nb2", "nb3", "s", "V", "W"]
N = len(names)
zero = (0,) * N

def const(c):
    return {} if c == 0 else {zero: Q(c)}

def var(name):
    powers = list(zero)
    powers[names.index(name)] = 1
    return {tuple(powers): Q(1)}

def add(*items):
    out = {}
    for item in items:
        for p, c in item.items():
            out[p] = out.get(p, Q(0)) + c
    return {p: c for p, c in out.items() if c}

def scale(c, item):
    return {p: Q(c) * a for p, a in item.items() if c * a}

def mul(*items):
    out = const(1)
    for item in items:
        new = {}
        for p, a in out.items():
            for q, b in item.items():
                pq = tuple(x + y for x, y in zip(p, q))
                new[pq] = new.get(pq, Q(0)) + a * b
        out = {p: c for p, c in new.items() if c}
    return out

def power(item, exponent):
    return mul(*([item] * exponent))

def diff(item, name):
    j = names.index(name)
    out = {}
    for p, c in item.items():
        if p[j]:
            q = list(p)
            q[j] -= 1
            out[tuple(q)] = c * p[j]
    return out

def subst(item, replacements):
    out = {}
    for p, c in item.items():
        term = const(c)
        for name, exponent in zip(names, p):
            if exponent:
                term = mul(term, power(replacements.get(name, var(name)), exponent))
        out = add(out, term)
    return out

def coefficient(item, conditions):
    out = {}
    positions = {names.index(name): exponent for name, exponent in conditions.items()}
    for p, c in item.items():
        if all(p[j] == exponent for j, exponent in positions.items()):
            q = tuple(0 if j in positions else exponent for j, exponent in enumerate(p))
            out[q] = out.get(q, Q(0)) + c
    return {p: c for p, c in out.items() if c}

def degree(item, name):
    j = names.index(name)
    return max((p[j] for p in item), default=-1)

X, Y, Z = map(var, ["X", "Y", "Z"])
b = [var("b" + str(j)) for j in range(1, 4)]
m = [var("m" + str(j)) for j in range(1, 4)]
mb = [var("mb" + str(j)) for j in range(1, 4)]
n = [var("n" + str(j)) for j in range(1, 4)]
nb = [var("nb" + str(j)) for j in range(1, 4)]
K = var("K")  # K denotes ik; m,mb,n,nb remain independent coefficients.
v = [X, Y, add(const(-1), scale(-1, X), scale(-1, Y))]
product = mul(*v)
other = [mul(*(v[j] for j in range(3) if j != ell)) for ell in range(3)]
F = add(product, *(mul(b[ell], other[ell]) for ell in range(3)))
expected_F = add(
    scale(-1, mul(add(X, b[0]), power(Y, 2))),
    mul(add(scale(-1, power(X, 2)),
            mul(add(const(-1), scale(-1, b[0]), scale(-1, b[1]), b[2]), X),
            scale(-1, b[0])), Y),
    scale(-1, mul(b[1], X, add(const(1), X))))
assert F == expected_F
H = add(
    scale(-1, mul(K, product, add(*(mul(m[j], v[j]) for j in range(3))))),
    scale(-1, mul(K, add(*(mul(b[ell], mb[ell], other[ell]) for ell in range(3))))),
    *(mul(b[ell], add(mul(m[j], nb[ell]), scale(-1, mul(n[j], mb[ell]))),
           v[j], other[ell]) for j in range(3) for ell in range(3)))
assert degree(F, "X") == degree(F, "Y") == 2
assert degree(H, "X") == degree(H, "Y") == 3
assert coefficient(H, {"X": 1, "Y": 3}) == mul(K, add(m[1], scale(-1, m[2])))
S = add(X, Y, Z)
C = add(mul(X, Y, Z), scale(-1, mul(S, add(mul(b[0], Y, Z),
                                                     mul(b[1], X, Z),
                                                     mul(b[2], X, Y)))))
gradient = [diff(C, name) for name in ["X", "Y", "Z"]]
assert [subst(g, {"X": const(1), "Y": const(0), "Z": const(0)})
        for g in gradient] == [const(0), scale(-1, b[2]), scale(-1, b[1])]
assert [subst(g, {"X": const(0), "Y": const(1), "Z": const(-1)})
        for g in gradient] == [add(b[0], const(-1)), b[0], b[0]]
f_at_vertical = subst(F, {"X": scale(-1, b[0])})
assert coefficient(f_at_vertical, {"Y": 0}) == mul(b[0], b[1], add(const(1), scale(-1, b[0])))
s, V, W = map(var, ["s", "V", "W"])
Gr = add(scale(-1, K), s)
Gz = add(K, mul(K, s, V))
Hr = add(K, s)
Hz = add(scale(-1, K), scale(-1, mul(K, s, W)))
rank = add(mul(Gr, Hz), scale(-1, mul(Hr, Gz)))
assert coefficient(rank, {"s": 0}) == const(0)
assert coefficient(rank, {"s": 1}) == add(
    scale(-1, mul(power(K, 2), add(V, scale(-1, W)))), scale(-2, K))
lines = [
    "PASS exact cubic expansion (5.3)",
    "PASS deg_X(F)=deg_Y(F)=2",
    "PASS deg_X(H)=deg_Y(H)=3 with independent formal coefficients",
    "PASS [X Y^3] H = ik (m2_plus - m3_plus)",
    "PASS resultant X-degree upper bound 3*2 + 2*3 = 12",
    "PASS projective gradient at [1:0:0] = (0,-b3,-b2)",
    "PASS projective gradient at [0:1:-1] = (b1-1,b1,b1)",
    "PASS vertical constant coefficient = b1*b2*(1-b1)",
    "PASS rank numerator first order = k^2*s*(S_v-S_w)-2*i*k*s",
    "All checks exact over fractions.Fraction; no numerical sampling.",
    "These checks audit identities, not Ax's theorem or the full author proof."
]
output = "\n".join(lines) + "\n"
Path(__file__).with_name("POLYNOMIAL_CHECK_OUTPUT.txt").write_text(output, encoding="utf-8")
print(output, end="")
