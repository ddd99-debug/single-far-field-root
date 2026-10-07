"""Exact algebra checks for the bounded transplantation attempt.

No packages, floating point, PDE discretization, or numerical certification.
The physical statements are proved in RESULT.md; these checks audit identities.
"""
from fractions import Fraction as Q
import json
from pathlib import Path


def rref(rows):
    rows = [[Q(x) for x in row] for row in rows]
    pivot = 0
    for col in range(len(rows[0]) - 1):
        nonzero = next((i for i in range(pivot, len(rows)) if rows[i][col]), None)
        if nonzero is None:
            continue
        rows[pivot], rows[nonzero] = rows[nonzero], rows[pivot]
        scale = rows[pivot][col]
        rows[pivot] = [x / scale for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot:
                scale = rows[i][col]
                rows[i] = [x - scale * y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return rows


def cadd(z, w):
    return (z[0] + w[0], z[1] + w[1])


def csub(z, w):
    return (z[0] - w[0], z[1] - w[1])


def cnorm(z):
    return z[0] * z[0] + z[1] * z[1]


checks = []

# Value and same-oriented normal derivative matching to unchanged U.
matching = rref([[1, 1, 1], [1, -1, 1]])
assert matching == [[Q(1), Q(0), Q(1)], [Q(0), Q(1), Q(0)]]
checks.append({"name": "two_nonzero_Cauchy_traces_force_identity", "rref": matching})

# Nontrivial complex repair: P_even + i P_odd.
c = (Q(1, 2), Q(1, 2))
e = (Q(1, 2), Q(-1, 2))
assert cadd(c, e) == (Q(1), Q(0))
assert csub(c, e) == (Q(0), Q(1))
assert cnorm(csub(c, e)) == 1
assert csub(c, e) != (Q(1), Q(0))
checks.append({"name": "unitary_complex_repair_preserves_plane_and_flux_but_changes_normal_trace",
               "coefficients": [c, e], "even_multiplier": cadd(c, e),
               "odd_multiplier": csub(c, e), "odd_norm_squared": cnorm(csub(c, e))})

# Pullbacks id, r_x, r_z, r_x r_z for d=e_z.
# The last two individually change the incident direction. They may cancel.
coefficients = [Q(1, 2), Q(1, 2), Q(1), Q(-1)]
frequencies = [(0, 0, 1), (0, 0, 1), (0, 0, -1), (0, 0, -1)]
class_sums = {}
for coefficient, frequency in zip(coefficients, frequencies):
    class_sums[frequency] = class_sums.get(frequency, Q(0)) + coefficient
assert class_sums == {(0, 0, 1): Q(1), (0, 0, -1): Q(0)}
checks.append({"name": "individual_isometry_stabilizer_inference_is_false",
               "coefficients": coefficients, "frequency_class_sums": {str(k): v for k, v in class_sums.items()}})

# In the explicit rounded shell, rho critical =3/2; F=0 then needs h=1/4.
# h(t)=1/2 chi(4t-2), chi(1/2)=1/2, so t=5/8.
rho = Q(3, 2)
t = Q(5, 8)
h = Q(1, 4)
assert 2 * rho - 3 == 0
assert (rho - 1) * (rho - 2) + h == 0
assert 4 * t - 2 == Q(1, 2)
assert Q(1, 2) < t < Q(3, 4)
assert 1 - t * t == Q(39, 64) > 0
checks.append({"name": "rounded_shell_only_radially_critical_boundary_is_tangentially_regular",
               "rho": rho, "t": t, "h": h, "one_minus_t_squared": 1 - t * t})

# Algebra behind the real two-copy optical defect, expanded from t and 1-t.
def pmul(p, q):
    output = [Q(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            output[i+j] += x*y
    return output

t_polynomial = [Q(0), Q(1)]
one_minus_t = [Q(1), Q(-1)]
t_squared = pmul(t_polynomial, t_polynomial)
other_squared = pmul(one_minus_t, one_minus_t)
norm_minus_A_A = [x+y for x, y in zip(t_squared, other_squared)]
norm_minus_A_A[0] -= 1
norm_minus_A_B = [2*x for x in pmul(t_polynomial, one_minus_t)]
assert norm_minus_A_A == [Q(0), Q(-2), Q(2)]
assert norm_minus_A_B == [-x for x in norm_minus_A_A]
checks.append({"name": "real_affine_norm_defect",
               "A_coefficients": norm_minus_A_A, "ReB_coefficients": norm_minus_A_B,
               "factor": "-2*t*(1-t)*(A-ReB) = -t*(1-t)*||f1-f2||^2"})

payload = {"arithmetic": "exact rational arithmetic; complex numbers as rational pairs",
           "scope": "Algebra audits only; no PDE solve and no claim about the original target",
           "checks": checks, "all_checks_passed": True}
output = json.dumps(payload, indent=2, default=str)
print(output)
Path(__file__).with_name("exact_transplant_checks.json").write_text(output + "\n", encoding="utf-8")
