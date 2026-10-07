"""Independent finite rational audit of the A1 Hankel and tube majorants.

No author modules, floating-point arithmetic, external packages, or file writes.
Run with the existing installed Python interpreter; stdout is the certificate.
"""
from fractions import Fraction as F
from math import factorial
import json


def odd_double_factorial(n):
    value = 1
    for j in range(1, n + 1, 2):
        value *= j
    return value


def fraction_record(q):
    return {"numerator": str(q.numerator), "denominator": str(q.denominator)}


rows = []
for n in range(73):
    real = F(0)
    imag = F(0)
    for j in range(n + 1):
        term = F(factorial(n + j),
                 2 ** j * factorial(j) * factorial(n - j) * 6 ** (j + 1))
        phase = (j - n - 1) % 4
        if phase == 0:
            real += term
        elif phase == 1:
            imag += term
        elif phase == 2:
            real -= term
        else:
            imag -= term
    inverse_majorant = min(F(6), F(6 ** (n + 1), odd_double_factorial(2 * n - 1)))
    scaled_square_minus_one = (real * real + imag * imag) * inverse_majorant ** 2 - 1
    rows.append({
        "n": n,
        "finite_polynomial_real": fraction_record(real),
        "finite_polynomial_imaginary": fraction_record(imag),
        "reciprocal_majorant": fraction_record(inverse_majorant),
        "scaled_square_minus_one": fraction_record(scaled_square_minus_one),
        "nonnegative": scaled_square_minus_one >= 0,
    })

delta = F(1, 64)
radius_perturbation = delta * 8 * F(65, 64) ** 7
phase_perturbation = radius_perturbation * F(65, 64) + F(39, 5) * delta
ellipse_a = F(41, 40)
ellipse_b = F(9, 40)
tube_checks = {
    "radius_perturbation": fraction_record(radius_perturbation),
    "radius_perturbation_below_one_fifth": radius_perturbation < F(1, 5),
    "phase_perturbation": fraction_record(phase_perturbation),
    "phase_perturbation_below_half": phase_perturbation < F(1, 2),
    "ellipse_a": fraction_record(ellipse_a),
    "ellipse_b": fraction_record(ellipse_b),
    "ellipse_focus_identity": ellipse_a ** 2 - ellipse_b ** 2 == 1,
    "delta_below_b_squared": delta < ellipse_b ** 2,
    "one_plus_delta_below_a": 1 + delta < ellipse_a,
}
result = {
    "scope": "Exact finite n=0,...,72 reciprocal Hankel majorants at r=6; exact constants for the common complex tube. No whole-wall or physical theorem verdict.",
    "normalization": "h_n(r)=exp(i*r)*sum_{j=0}^n i^(j-n-1)*(n+j)!/(2^j*j!*(n-j)!*r^(j+1))",
    "all_hankel_majorants_hold": all(row["nonnegative"] for row in rows),
    "tube_checks": tube_checks,
    "rows": rows,
}
print(json.dumps(result, indent=2))
assert result["all_hankel_majorants_hold"]
assert all(value for value in tube_checks.values() if isinstance(value, bool))
