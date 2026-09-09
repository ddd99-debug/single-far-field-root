"""Exact arithmetic checks for PROOF.md; no scattering/nodal computation."""
from fractions import Fraction as F
import json

N = 10**8
# sqrt(N)=10**4 exactly; pi<4 and sqrt(2)<2 were used analytically.
checks = {
    "cell_bound": 2 * F(1, 10**4) + F(5, N) < F(1, 4000),
    "field_error": F(9, 4000) < F(1, 160),
    "gradient_error": F(10, 4000) < F(1, 40),
    "root_1_derivative": F(309, 2312) > F(1, 20),
    "root_2_derivative": F(681, 8712) > F(1, 20),
    "sine_quarter_lower_bound": F(1, 4) - F(1, 4)**3 / 6 > F(1, 5),
    "middle_annulus_margin": F(1, 40) > F(9, 4000),
    "endpoint_margin": F(1, 80) > F(1, 160),
}
assert all(checks.values())
print(json.dumps({
    "kind": "exact rational arithmetic only",
    "N": N,
    "quadrature_terms_not_enumerated": N**2,
    "checks": checks,
    "claims_not_tested": [
        "PDE lemmas", "far-field equality", "full theorem", "native verification"
    ]
}, indent=2))
