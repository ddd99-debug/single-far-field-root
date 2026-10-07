"""Finite rational identities used in continuation_010; no numerical PDE claim."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import sys


def df(n):
    ans = 1
    while n > 0:
        ans *= n
        n -= 2
    return ans


def sphere_average(powers):
    if any(p % 2 for p in powers):
        return F(0)
    ans = F(1, df(sum(powers) + 1))
    for p in powers:
        ans *= df(p - 1)
    return ans


def determinant(a):
    a = [row[:] for row in a]
    det = F(1)
    for col in range(len(a)):
        pivot = next(i for i in range(col, len(a)) if a[i][col])
        if pivot != col:
            a[pivot], a[col] = a[col], a[pivot]
            det = -det
        value = a[col][col]
        det *= value
        for j in range(col, len(a)):
            a[col][j] /= value
        for i in range(col + 1, len(a)):
            value = a[i][col]
            for j in range(col, len(a)):
                a[i][j] -= value * a[col][j]
    return det


q = [
    {(0, 0, 0): F(1)},
    {(2, 0, 0): F(1), (0, 2, 0): F(-1)},
    {(1, 1, 0): F(2)},
    {(1, 0, 1): F(2)},
    {(0, 1, 1): F(2)},
]
entries = [(0, 0), (1, 1), (0, 1), (0, 2), (1, 2)]
matrix = []
for i, j in entries:
    row = []
    for poly in q:
        total = F(0)
        for powers, coefficient in poly.items():
            p = list(powers)
            p[i] += 1
            p[j] += 1
            total += coefficient * sphere_average(p)
        row.append(total)
    matrix.append(row)

expected = [
    [F(1, 3), F(2, 15), F(0), F(0), F(0)],
    [F(1, 3), F(-2, 15), F(0), F(0), F(0)],
    [F(0), F(0), F(2, 15), F(0), F(0)],
    [F(0), F(0), F(0), F(2, 15), F(0)],
    [F(0), F(0), F(0), F(0), F(2, 15)],
]
checks = {
    "Hadamard_matrix_divided_by_4pi_gamma": matrix == expected,
    "rank_five_exact_determinant": determinant(matrix) == -F(4, 45) * F(2, 15) ** 3,
    "projection_Psi_conjPsi_squared":
        (F(1) - 2 * F(1, 3) + F(1, 5)) / (F(1) - F(1, 3)) == F(4, 5),
    "projection_Psi_z_conjPsi": (F(1, 3) - F(1, 5)) / F(1, 3) == F(2, 5),
    "second_graph_shift_f_squared": F(-1) + F(1) == 0,
    "third_graph_shift_fg": F(2) - F(2) == 0,
    "third_graph_shift_f_cubed_inverse_radius_squared": -F(8, 6) + F(8, 6) == 0,
    "third_graph_shift_f_cubed_constant": F(1, 6) - F(1, 6) == 0,
    "plane_monopole_to_dipole_squared_ratio": F(1, 4) / F(3, 4) == F(1, 3),
    "dipole_real_imag_gram_determinant_normalized": F(1) * F(1) - F(0) ** 2 == 1,
}
source = Path(__file__).resolve()
report = {
    "scope": "Finite exact rational identities only. Not a spectral computation, analytic convergence proof, numerical certificate, or original-target proof.",
    "checks": checks,
    "all_passed": all(checks.values()),
    "Hadamard_matrix_divided_by_4pi_gamma": [[str(x) for x in row] for row in matrix],
    "determinant": str(determinant(matrix)),
    "python": sys.version,
    "executable": sys.executable,
    "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
}
destination = source.parents[3] / "logs/relay001/continuation_010/exact_identities.json"
destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2))
if not report["all_passed"]:
    raise SystemExit(1)
