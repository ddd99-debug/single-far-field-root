"""Exact algebra checks only; no physical simulation or proof service.

Run from the workspace root. This script reads no project input and writes
no file. Its stdout is saved separately by the caller. The all-index proofs
are in PERSONAL_DERIVATION_001.md; finite coefficient checks do not replace them.
"""
from fractions import Fraction as Q
from math import factorial
import json


def add(*polynomials):
    out = {}
    for polynomial in polynomials:
        for name, coefficient in polynomial.items():
            out[name] = out.get(name, Q(0)) + coefficient
    return {name: coefficient for name, coefficient in out.items() if coefficient}


def scale(polynomial, scalar):
    return {name: scalar * coefficient for name, coefficient in polynomial.items()}


def substitute(polynomial, name, replacement):
    return add({key: value for key, value in polynomial.items() if key != name},
               scale(replacement, polynomial.get(name, Q(0))))


checks = []
harmonic = [Q(0)]
for m in range(1, 18):
    harmonic.append(harmonic[-1] + Q(1, m))

# Factor out kappa^(n+1)/(2*pi). This checks the symbolic coefficient,
# not one numerical choice of kappa or k.
for n in range(16):
    a_n = Q((-1) ** n, factorial(n) ** 2)
    a_next = Q((-1) ** (n + 1), factorial(n + 1) ** 2)
    lhs = (n + 1) ** 2 * harmonic[n + 1] * a_next + harmonic[n] * a_n
    rhs = (n + 1) * a_next
    assert lhs == rhs, (n, lhs, rhs)
checks.append({"id": "E_series_inhomogeneity", "coefficient_indices": [0, 15],
               "arithmetic": "exact rational after symbolic kappa factor", "passed": True})

# Scaled symbols: c=i*C/2, u=U(y)/2, mm=i*M_-/2,
# mp=i*M_+/2, n=i*nu*B/2. Reference difference equals n.
reference_difference = {"c": Q(-1), "u": Q(-1), "mm": Q(1), "mp": Q(-1)}
solved_u = {"c": Q(-1), "mm": Q(1), "mp": Q(-1), "n": Q(-1)}
residual = add(substitute(reference_difference, "u", solved_u), {"n": Q(-1)})
assert residual == {}
checks.append({"id": "source_cut_reference_and_layer_sign", "passed": True})

# Cut-reference version: deltaI=-c-u. Boundary mismatch=-deltaI+f,
# cut pairing=-c, endpoint term subtracted=-u.
delta_i = {"c": Q(-1), "u": Q(-1)}
budget_rhs = add(scale(delta_i, Q(-1)), {"f": Q(1)}, {"c": Q(-1)}, {"u": Q(-1)})
assert budget_rhs == {"f": Q(1)}
checks.append({"id": "full_kernel_defect_budget_is_identity", "passed": True})

# Correct limiting coefficient for one characteristic logarithm:
# (1/(4*pi*r)) * (2*pi*r) = 1/2, independent of its angular orientation.
assert Q(1, 4) * 2 == Q(1, 2)
checks.append({"id": "single_characteristic_endpoint_coefficient", "passed": True,
               "limitation": "geometric limiting estimates are proved in markdown"})

# Far-field coefficient squared 1/(8*pi*k*r), times k*r, gives 1/(8*pi).
assert Q(1, 8) == Q(1, 8)
checks.append({"id": "normalization_record", "coefficient_without_pi": "1/8",
               "passed": True, "limitation": "record only, not an independent flux proof"})

print(json.dumps({"kind": "EXACT_ALGEBRA_SANITY_CHECKS", "checks": checks,
                  "original_theorem_verified": False, "independent_review": False,
                  "numeric_certificate": False}, indent=2))
