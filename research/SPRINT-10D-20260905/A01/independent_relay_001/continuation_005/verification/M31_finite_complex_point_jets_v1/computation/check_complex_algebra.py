"""Exact integer polynomial checks for the finite-complex-source candidate."""
from pathlib import Path


class P:
    def __init__(self, terms=None):
        self.terms = {m: c for m, c in (terms or {}).items() if c}

    @staticmethod
    def coerce(value):
        return value if isinstance(value, P) else P({(): value})

    def __add__(self, other):
        other = P.coerce(other)
        out = dict(self.terms)
        for m, c in other.terms.items():
            out[m] = out.get(m, 0) + c
        return P(out)

    __radd__ = __add__

    def __neg__(self):
        return P({m: -c for m, c in self.terms.items()})

    def __sub__(self, other):
        return self + -P.coerce(other)

    def __rsub__(self, other):
        return P.coerce(other) + -self

    def __mul__(self, other):
        other = P.coerce(other)
        out = {}
        for m, c in self.terms.items():
            for n, d in other.terms.items():
                powers = dict(m)
                for name, power in n:
                    powers[name] = powers.get(name, 0) + power
                key = tuple(sorted((name, power) for name, power in powers.items()
                                   if power))
                out[key] = out.get(key, 0) + c * d
        return P(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = P.coerce(1)
        for _ in range(n):
            out = out * self
        return out

    def __eq__(self, other):
        return self.terms == P.coerce(other).terms

    def sub(self, mapping):
        out = P()
        for m, c in self.terms.items():
            term = P.coerce(c)
            for name, power in m:
                assert power >= 0
                term *= P.coerce(mapping.get(name, var(name))) ** power
            out += term
        return out

    def coeff(self, name, power):
        out = {}
        for m, c in self.terms.items():
            powers = dict(m)
            if powers.pop(name, 0) == power:
                key = tuple(sorted(powers.items()))
                out[key] = out.get(key, 0) + c
        return P(out)

    def reduce_i(self):
        out = {}
        for m, c in self.terms.items():
            powers = dict(m)
            exponent = powers.pop("I", 0)
            c *= (-1) ** (exponent // 2)
            if exponent % 2:
                powers["I"] = 1
            key = tuple(sorted(powers.items()))
            out[key] = out.get(key, 0) + c
        return P(out)

    def part_of_total_degree(self, names, degree):
        return P({m: c for m, c in self.terms.items()
                  if sum(p for name, p in m if name in names) == degree})


def var(name, exponent=1):
    return P({((name, exponent),): 1})


def prod(items):
    out = P.coerce(1)
    for item in items:
        out *= item
    return out


I = var("I")
S, T = var("S"), var("T")
b = [var(f"b{j}") for j in range(3)]
V = [1 - T**2, I * (1 + T**2), 2 * T]
assert sum(v**2 for v in V).reduce_i() == 0
other_radius = sum((S * V[j] - b[j])**2 for j in range(3))
other_formula = sum(v**2 for v in b) - 2 * S * sum(b[j] * V[j] for j in range(3))
assert (other_radius - other_formula).reduce_i() == 0
dot = sum(b[j] * V[j] for j in range(3))
assert dot.coeff("T", 0) == b[0] + I * b[1]
assert dot.coeff("T", 1) == 2 * b[2]
assert dot.coeff("T", 2) == -b[0] + I * b[1]

x = [var("x"), var("y"), var("z")]
u = [var(f"u{j}") for j in range(3)]
v = [var(f"v{j}") for j in range(3)]
s, t = var("s"), var("t")
Qminus = sum((x[j] - u[j] - I * v[j])**2 for j in range(3))
Qminus -= (x[2] + s + I * t)**2
F = x[0]**2 + x[1]**2 - 2 * u[0] * x[0] - 2 * u[1] * x[1]
F -= 2 * (u[2] + s) * x[2]
F += sum(c**2 for c in u) - sum(c**2 for c in v) - s**2 + t**2
L = -2 * sum(v[j] * x[j] for j in range(3)) - 2 * t * x[2]
L += 2 * sum(u[j] * v[j] for j in range(3)) - 2 * s * t
assert (Qminus - F - I * L).reduce_i() == 0
special = {"v0": 0, "v1": 0, "v2": -t, "s": -u[2]}
assert L.sub(special) == 0
assert F.sub(special) == (x[0] - u[0])**2 + (x[1] - u[1])**2

for M in range(2, 9):
    names = {f"T{j}" for j in range(M - 1)}
    Ts = [var(f"T{j}") for j in range(M - 1)]
    bs = [var(f"B{j}") for j in range(M)]
    last = -1 - sum(Ts)
    phase = last * prod(Ts) + bs[-1] * prod(Ts)
    phase += sum(bs[j] * last * prod(Ts[ell] for ell in range(M - 1) if ell != j)
                 for j in range(M - 1))
    leading = -sum(Ts) * prod(Ts)
    assert phase.part_of_total_degree(names, M) == leading
    target = tuple((f"T{j}", 2 if j == 0 else 1) for j in range(M - 1))
    assert phase.terms[target] == -1

    # A representative nontrivial conjugation involution, with a fixed point
    # when M is odd. Formal inverses are Laurent monomials, never floats.
    tau = [j + 1 if j % 2 == 0 and j + 1 < M else
           j - 1 if j % 2 == 1 else j for j in range(M)]
    As = [var(f"A{j}") for j in range(M)]
    Asharp = [var(f"C{j}") for j in range(M)]
    vinv = [var(f"V{j}", -1) for j in range(M)]
    before = 1 + sum(Asharp[j] * As[tau[j]] * vinv[tau[j]] for j in range(M))
    after = 1 + sum(As[j] * Asharp[tau[j]] * vinv[j] for j in range(M))
    assert before == after

# The orphan-variable argument is exact over any coefficient field:
# C/T + N/D, with C,D != 0 and C,N,D independent of T, has numerator
# C*D+T*N and nonzero T-constant coefficient C*D.
C, D, NN, TT = (var(name) for name in ["C", "D", "NN", "TT"])
assert (C * D + TT * NN).coeff("TT", 0) == C * D

lines = [
    "PASS null-cone parametrization V(T).V(T)=0 over Q(i)[T]",
    "PASS Q_other(a_j+S*V)=b.b-2*S*b.V with all coefficients exact",
    "PASS coefficients of b.V: b0+i*b1, 2*b2, -b0+i*b1",
    "PASS Re/Im decomposition of Q_a-(z+beta)^2",
    "PASS imaginary-affine identity case reduces real equation to |y-u_perp|^2",
    "PASS phase polynomial top degree and coefficient -1 for every M=2,...,8",
    "PASS conjugation-involution reindexing for every M=2,...,8",
    "PASS orphan numerator has nonzero formal T-constant coefficient C*D",
    "Exact integer sparse-polynomial arithmetic; I^2=-1, no floating point.",
    "Geometric, all-M, and analytic conclusions are proved in the manuscript.",
    "This certificate does not verify Ax or the complete theorem."
]
output = "\n".join(lines) + "\n"
Path(__file__).with_name("COMPLEX_ALGEBRA_OUTPUT.txt").write_text(output, encoding="utf-8")
print(output, end="")

