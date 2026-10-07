"""Exact auxiliary arithmetic for the written one-way nodal packet.

This checks displayed constants only. It is not a curved-trace verifier,
finite spectral scan, or proof of a complete bounded-boundary assertion.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import platform
import sys

ROOT = Path(__file__).resolve().parent
checks = []

def record(name, actual, expected):
    ok = actual == expected
    checks.append({"name": name, "actual": str(actual),
                   "expected": str(expected), "equal": ok})
    if not ok:
        raise AssertionError(name)

def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))

w1 = (F(3,5), F(0), F(4,5))
w2 = (F(0), F(0), F(1))
raw_n = (F(-3), F(0), F(1))
a = F(4,5)
transverse_radius = F(3,5)
slope = F(3)

record("omega_1_squared_norm", dot(w1, w1), F(1))
record("omega_2_squared_norm", dot(w2, w2), F(1))
record("minimum_z_component", min(w1[2], w2[2]), a)
record("raw_normal_squared_norm", dot(raw_n, raw_n), F(10))
record("raw_normal_dot_omega_1", dot(raw_n, w1), F(-1))
record("raw_normal_dot_omega_2", dot(raw_n, w2), F(1))
record("x_phase_on_graph_from_atom_1_in_units_k",
       w1[0] + slope*w1[2], F(3))
record("x_phase_on_graph_from_atom_2_in_units_k",
       w2[0] + slope*w2[2], F(3))
record("z_derivative_at_origin_in_units_ik", w1[2]-w2[2], F(-1,5))
record("cap_transverse_radius_squared",
       transverse_radius**2, 1-a*a)
record("sufficient_slope_threshold", a/transverse_radius, F(4,3))
record("actual_slope_strictly_exceeds_threshold",
       slope > a/transverse_radius, True)
record("jet_cost_integer_left", 6*5**10, 58593750)
record("jet_cost_integer_right", 6**10, 60466176)
record("jet_cost_key_inequality", F(5,6)**10 < F(1,6), True)
record("N9_real_moment_bound",
       -F(1,2)+F(3,2)*F(5,6)**10 <= -F(1,4), True)

result = {
    "scope": "exact rational auxiliary arithmetic only",
    "python_version": platform.python_version(),
    "python_executable": sys.executable,
    "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "checks": checks,
    "check_count": len(checks),
    "all_equal": all(c["equal"] for c in checks),
    "not_checked": [
        "general curved graph trace injectivity",
        "complete bounded strict-cap zero wall existence or impossibility",
        "global common factor and its Fourier support",
        "original fixed-plane physical inverse-scattering goal",
    ],
}
text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
(ROOT / "EXACT_ALGEBRA.json").write_text(text, encoding="utf-8")
print(text, end="")


