"""Exact finite-block audit; standard library only, no floating-point values.

The analytic infinite-dimensional construction is proved in blueprint.md.
This executable supplements only its Gaussian-rational matrix identities.
"""
from fractions import Fraction as F
from itertools import permutations, combinations
from pathlib import Path
import json


class G:
    def __init__(self, real=0, imag=0):
        self.r, self.i = F(real), F(imag)

    def __add__(self, other):
        return G(self.r + other.r, self.i + other.i)

    def __neg__(self):
        return G(-self.r, -self.i)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        return G(self.r * other.r - self.i * other.i,
                 self.r * other.i + self.i * other.r)

    def conj(self):
        return G(self.r, -self.i)

    def __eq__(self, other):
        return self.r == other.r and self.i == other.i

    def serial(self):
        return {"real": str(self.r), "imag": str(self.i)}


Z, O, I = G(), G(1), G(0, 1)
P = [[O, Z, Z], [Z, Z, O], [Z, O, Z]]
Q = [[G(F(1, 3)), G(0, F(-2, 3)), G(0, F(2, 3))],
     [G(0, F(-2, 3)), G(F(2, 3)), G(F(1, 3))],
     [G(0, F(2, 3)), G(F(1, 3)), G(F(2, 3))]]
eye = [[G(int(r == c)) for c in range(3)] for r in range(3)]


def transpose(a):
    return [list(row) for row in zip(*a)]


def adjoint(a):
    return [[x.conj() for x in row] for row in transpose(a)]


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), Z)


def product(a, b):
    return [[dot(row, col) for col in transpose(b)] for row in a]


def action(a, v):
    return [dot(row, v) for row in a]


def difference(a, b):
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def determinant(a):
    n = len(a)
    result = Z
    for perm in permutations(range(n)):
        inversions = sum(perm[i] > perm[j] for i in range(n) for j in range(i + 1, n))
        term = G(-1 if inversions % 2 else 1)
        for row, col in enumerate(perm):
            term = term * a[row][col]
        result = result + term
    return result


v, vb = [O, I, Z], [O, -I, Z]
D = difference(Q, P)
checks = {}
checks["P_symmetric"] = P == transpose(P)
checks["Q_symmetric"] = Q == transpose(Q)
checks["P_unitary"] = product(P, adjoint(P)) == eye
checks["Q_unitary"] = product(Q, adjoint(Q)) == eye
checks["same_v_action"] = action(D, v) == [Z, Z, Z]
checks["different_conjugate_v_action"] = action(D, vb) != [Z, Z, Z]
checks["difference_nonzero"] = D != [[Z] * 3 for _ in range(3)]
checks["all_two_by_two_minors_zero"] = all(
    determinant([[D[r][c] for c in cols] for r in rows]) == Z
    for rows in combinations(range(3), 2)
    for cols in combinations(range(3), 2))
determinants = {}
for name, matrix in [("iP_minus_I", P), ("iQ_minus_I", Q)]:
    val = determinant(difference([[I * x for x in row] for row in matrix], eye))
    determinants[name] = val.serial()
    checks[name + "_invertible"] = val != Z

assert all(checks.values()), checks
report = {
    "arithmetic": "exact pairs of fractions.Fraction; no floating-point computation",
    "checks": checks,
    "determinants": determinants,
    "Q_minus_P_on_conjugate_v": [x.serial() for x in action(D, vb)],
    "scope": "finite block only; see blueprint.md for analytic operator proof",
}
output = json.dumps(report, indent=2) + "\n"
(Path(__file__).resolve().parent / "exact_matrix_audit.json").write_text(output, encoding="utf-8")
print(output, end="")
