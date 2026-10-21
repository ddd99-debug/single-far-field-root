"""Read-only C157 log-coverage and exact assembly replay; not node reevaluation.

Uses exact Fraction conversions of archived float.hex values.  The original
3,538,944 surface evaluations and 8,192 point evaluations are NOT repeated.
The separate copied check_frequency_analytic_001.py was run in this directory.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "fetched" / "math"
NATIVE = HERE.parent / "fetched" / "coordinator" / "accepted_math_001" / "native_actual" / "results"
bindings = {}


def read(path):
    raw = path.read_bytes()
    bindings[str(path.relative_to(HERE.parent))] = {
        "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()
    }
    return raw


def obj(name):
    return json.loads(read(BASE / name))


def pair(v):
    return F(*v)


def hfloat(v):
    # Converting a hexadecimal binary64 representation to float and Fraction is
    # exact; no arithmetic involving that float is performed.
    return F(float.fromhex(v))


def hexrat(v):
    return F(int(v[0], 16), int(v[1], 16))


def sqrt_upper(x):
    den = 2 ** 100
    m = math.isqrt(x.numerator * den * den // x.denominator) + 1
    out = F(m, den)
    assert out * out > x
    return out


analytic = obj("FREQUENCY_ANALYTIC_001.json")
replayed_analytic = json.loads(read(HERE / "FREQUENCY_ANALYTIC_001.json"))
assert analytic == replayed_analytic
exact_input = read(BASE / "FREQUENCY_FIELD_EXACT_INPUT_005.json")
assert hashlib.sha256(exact_input).hexdigest() == analytic["input_sha256"]
assert pair(analytic["coefficient_l1"]) < 1820
assert pair(analytic["source_quartic_max"]) < 1

rows = [json.loads(line) for line in read(BASE / "FREQUENCY_SURFACE_RUN_001.jsonl").splitlines()]
assert rows[0]["event"] == "START"
stripes = rows[1:]
assert len(stripes) == 192
expected = [(axis, sign, stripe) for axis in range(3) for sign in (-1, 1) for stripe in range(32)]
assert [(r["axis"], r["sign"], r["stripe"]) for r in stripes] == expected
assert all(r["event"] == "STRIPE" for r in stripes)
assert rows[0]["total_nodes"] == 6 * (32 * 24) ** 2 == 3538944
surface = obj("FREQUENCY_SURFACE_ENCLOSURE_001.json")
assert surface["complete_stripes"] == 192
assert surface["total_nodes"] == 3538944
maxima = [max(hfloat(row["maxima_hex"][j]) for row in stripes) for j in range(3)]
assert maxima == [hfloat(v) for v in surface["node_maxima_hex"]]
assert bindings["fetched/math/FREQUENCY_SURFACE_RUN_001.jsonl"]["sha256"] == surface["log_sha256"]
assert surface["input_sha256"] == analytic["input_sha256"]

full = obj("FULL_BOX_CERTIFICATE_001.json")
ieee = obj("FREQUENCY_IEEE_AUDIT_001.json")
point_audit = obj("FREQUENCY_POINT_AUDIT_003.json")
e0, e1 = F(1, 10 ** 6), F(1, 10 ** 4)
assert hexrat(ieee["value_error_hex"]) < e0
assert hexrat(ieee["derivative_error_hex"]) < e1
assert hexrat(point_audit["node_error_hex"]) < F(1, 10 ** 7)
assert hexrat(point_audit["dct_total_error_hex"]) < F(1, 10 ** 7)
assert point_audit["node_to_coefficient_l1_factor"] == 961
assert ieee["input_sha256"] == point_audit["input_sha256"] == analytic["input_sha256"]

E0, E1 = pair(analytic["spatial_E0"]), pair(analytic["spatial_E1"])
V, W = pair(analytic["frequency_value_tail"]), pair(analytic["frequency_derivative_tail"])
m0, mu, mv = maxima[0] + e0, maxima[1] + e1, maxima[2] + e1
G = F(61, 10) * m0 + F(17, 5) * (E0 + V)
T = F(17, 5) * (F(61, 10) * sqrt_upper(mu * mu + mv * mv)
                 + F(17, 5) * sqrt_upper(F(2)) * (E1 + W))
physical_error = F(35, 2) * G + F(5, 4) * T
margin = F(4, 5) - physical_error
assert G == pair(full["G_upper"])
assert T == pair(full["T_upper"])
assert physical_error == pair(full["full_physical_error"])
assert margin == pair(full["strict_margin"])
assert margin > F(701, 1000)
assert G < F(2967, 10 ** 6) and T < F(582, 15625)
native = json.loads(read(NATIVE / "independent_assembly.json"))
assert G == F(native["G"]) and T == F(native["T"]) and margin == F(native["margin"])

point = obj("FREQUENCY_POINT_CERTIFICATE_002.json")
patches = [json.loads(line) for line in read(BASE / "FREQUENCY_POINT_RUN_001.jsonl").splitlines()]
assert len(patches) == 32
assert [p["patch"] for p in patches] == list(range(32))
ka, kb = F(304, 25), F(1001, 80)
EP = pair(analytic["point_interpolation_error"])
node_error = pair(point["node_error"])
dct_error = pair(point["dct_error"])
assert node_error == dct_error == F(1, 10 ** 7)
assert pair(point["interpolation_error"]) == EP
safe_lowers, raw_differences, recorded_lowers = [], [], []
for i, p in enumerate(patches):
    assert [pair(v) for v in p["kappa_interval"]] == [ka + (kb - ka) * i / 32, ka + (kb - ka) * (i + 1) / 32]
    assert hfloat(p["computed_node_max_hex"]) < 2
    coefficients = [[hfloat(v) for v in row] for row in p["computed_coefficients_hex"]]
    assert len(coefficients) == 16 and all(len(row) == 16 for row in coefficients)
    tail = sum((abs(coefficients[a][b]) for a in range(16) for b in range(16) if (a, b) != (0, 0)), F(0))
    raw = coefficients[0][0] - tail
    raw_differences.append(abs(raw - hfloat(p["raw_lower_hex"])))
    # Compute the exact coefficient lower bound independently, then pay the
    # complete already-proved node-to-coefficient and DCT/interpolation errors.
    safe_lowers.append(raw - 961 * node_error - dct_error - EP)
    recorded_lowers.append(pair(p["certified_lower"]))

assert max(raw_differences) < F(1, 10 ** 14)
assert min(safe_lowers) > F(4, 5)
assert min(recorded_lowers) == pair(point["real_lower"])
assert point["nodes"] == 32 * 16 * 16 == 8192
assert point["corrected_audit_sha256"] == bindings["fetched/math/FREQUENCY_POINT_AUDIT_003.json"]["sha256"]
assert point["input_sha256"] == analytic["input_sha256"]

out = {
    "status": "PASS_LIMITED_EXACT_REPLAY",
    "scope": "Exact source/analytic constants replay, complete log index coverage, exact coefficient bound reconstruction, and rational assembly only. No surface or point node evaluation rerun; not a new native review or Lean proof.",
    "arithmetic": "Python integer/Fraction arithmetic; archived float.hex parsing is exact. Diagnostics alone use float conversion.",
    "original_files_modified": False,
    "source_count": 2564,
    "analytic_constants_exactly_equal": True,
    "surface_stripes_covered_in_log": len(stripes),
    "surface_nodes_logged_not_reevaluated": 3538944,
    "point_patches_covered_in_log": len(patches),
    "point_nodes_logged_not_reevaluated": 8192,
    "matches_author_and_native_G_T_margin_exactly": True,
    "G": str(G), "T": str(T), "margin": str(margin),
    "point_lower_reconstructed_exact": str(min(safe_lowers)),
    "maximum_saved_raw_DCT_rounding_difference": str(max(raw_differences)),
    "diagnostics": {
        "G": float(G), "T": float(T), "margin": float(margin),
        "finite_approximant_real_lower": float(min(safe_lowers)),
        "max_saved_DCT_rounding": float(max(raw_differences)),
        "surface_value_roundoff": float(hexrat(ieee["value_error_hex"])),
        "surface_derivative_roundoff": float(hexrat(ieee["derivative_error_hex"])),
        "point_node_roundoff": float(hexrat(point_audit["node_error_hex"])),
        "point_DCT_roundoff": float(hexrat(point_audit["dct_total_error_hex"])),
    },
    "inputs": bindings,
}
outfile = HERE / "LIMITED_REPLAY_RESULT.json"
outfile.write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps({"status": out["status"], "diagnostics": out["diagnostics"], "output": str(outfile)}, indent=2))
