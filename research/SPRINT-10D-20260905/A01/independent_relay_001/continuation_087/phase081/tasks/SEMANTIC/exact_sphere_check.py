"""Exact rational checks for the SEMANTIC physical constant-channel test.

Only Python standard library. No data fitting or truncated scattering claim.
Taylor bounds certify elementary scalar signs used by the closed-form proof.
"""
from fractions import Fraction
from math import factorial
import json
from pathlib import Path


def alternating_interval(kind, x=3, n=30):
    assert kind in ("sin", "cos") and n >= 2
    offset = 1 if kind == "sin" else 0
    value = sum(((-1) ** j * Fraction(x ** (2*j+offset), factorial(2*j+offset))
                 for j in range(n+1)), Fraction())
    term = (-1) ** (n+1) * Fraction(x ** (2*(n+1)+offset), factorial(2*(n+1)+offset))
    assert Fraction(x*x, (2*(n+1)+offset+1)*(2*(n+1)+offset+2)) < 1
    return min(value, value+term), max(value, value+term)


def product(a, b):
    values = [x*y for x in a for y in b]
    return min(values), max(values)


def serial(interval):
    return {"exact_lower": str(interval[0]), "exact_upper": str(interval[1]),
            "decimal_for_display_only": [float(interval[0]), float(interval[1])]}


sin3 = alternating_interval("sin")
cos3 = alternating_interval("cos")
assert sin3[0] > 0 and cos3[1] < 0
negative_cos = (-cos3[1], -cos3[0])
scaled_re_f0 = product(sin3, negative_cos)
assert scaled_re_f0[0] > 0
mean_a = Fraction(1)-Fraction(1, 3)
assert mean_a*mean_a == Fraction(4, 9)
result = {
    "scope": "Exact scalar certificate supporting actual-ball closed-form constant-channel proof; not original pair construction",
    "normalization": "u_s=e^(ikr) Fg/(4*pi*r)+O(r^-2)",
    "sin_3": serial(sin3),
    "cos_3": serial(cos3),
    "k_times_Re_f0_divided_by_16_pi_squared": serial(scaled_re_f0),
    "k_times_boundary_error_lower_bound_divided_by_2_sqrt_pi": serial(sin3),
    "abstract_kernel_constant_term_lower_bound": str(mean_a*mean_a),
    "all_assertions_passed": True,
    "not_claimed": ["Original uniqueness", "distinct same-data obstacles", "numerical scattering solution"]
}
out = Path(__file__).with_name("exact_sphere_check.json")
out.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print(json.dumps(result, indent=2))
