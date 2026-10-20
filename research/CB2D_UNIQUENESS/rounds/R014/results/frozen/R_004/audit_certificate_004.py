"""R004 participating exact endpoint and version audit.

Does not execute or modify either coordinator script. The reproduction was
run separately with path-only edits. All output remains in this lane.
The fixed-point intervals below use integers, exact rational nodes, and
outward integer division. Float outputs are treated as exact dyadic points.
This extra endpoint check is R author work, not a fresh final acceptance.
"""
from pathlib import Path
from fractions import Fraction as F
import datetime, difflib, hashlib, json, math, sys, time

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/R014_R"
CLOCK = json.loads((ROOT / "input/RUN_CLOCK.json").read_text())
assert time.time() < CLOCK["hard_end_epoch"] - 300
START = datetime.datetime.now(datetime.timezone.utc).isoformat()
original = ROOT / "input/coordinator/coordinator_certificate_012/SYMBOL_CONTOUR_CERTIFICATE.json"
repeated = OUT / "reproduction_004/SYMBOL_CONTOUR_CERTIFICATE.json"
a = json.loads(original.read_text(encoding="utf-8"))
b = json.loads(repeated.read_text(encoding="utf-8"))
excluded = {"started_at_utc", "completed_at_utc", "code_sha256"}
assert set(a) == set(b)
for key in a:
    if key not in excluded:
        assert a[key] == b[key], key

oldscript = ROOT / "input/coordinator/certificate_scripts/certify_symbol_011.py"
newscript = ROOT / "input/coordinator/certificate_scripts/certify_symbol_012.py"
s11, s12 = oldscript.read_text(encoding="utf-8"), newscript.read_text(encoding="utf-8")
assert s12 == s11.replace("coordinator_certificate_011", "coordinator_certificate_012").replace(
    "  out.append(value)\nma=", "  out.append(value)\n return out\nma=")
diff = "".join(difflib.unified_diff(s11.splitlines(True), s12.splitlines(True),
                                   fromfile=str(oldscript.relative_to(ROOT)),
                                   tofile=str(newscript.relative_to(ROOT))))
(OUT / "IMPLEMENTATION_DIFFERENCE_004.diff").write_text(diff, encoding="utf-8")
assert hashlib.sha256(newscript.read_bytes()).hexdigest() == a["code_sha256"]
for key, entries in a["source_intervals"].items():
    assert key in {"q2", "q6"} and len(entries) == 41
    for re, im in entries:
        for lo, hi in (re, im):
            assert F(lo) <= F(hi)
intervals = [(F(lo), F(hi)) for lo, hi in a["polynomial_coefficient_intervals"]]
assert len(intervals) == 161
assert all(lo <= hi for lo, hi in intervals)
mid = [(lo + hi) / 2 for lo, hi in intervals]
rad = [(hi - lo) / 2 for lo, hi in intervals]
tail = [F(v) for v in a["full_source_tail_moments"]]
err0 = F(a["source_coefficient_and_tail_error_in_P"])
err1 = F(a["source_derivative_error_in_P"])
M2 = F(a["full_P_second_derivative_bound"])
assert err0 == sum(rad) + tail[0]
assert err1 == sum(n * v for n, v in enumerate(rad)) + tail[1] + 80 * tail[0]
assert M2 == sum(n*n*max(abs(lo), abs(hi)) for n, (lo, hi) in enumerate(intervals)) + tail[2] + 160*tail[1] + 6400*tail[0]
C0 = sum(abs(v) for v in mid)
C1 = sum(n*abs(v) for n, v in enumerate(mid))
eval0, eval1 = map(F.from_float, a["binary64_horner_error_budgets"])
assert eval0 >= F(1024 * 161**2, 2**53) * (C0 + 1)
assert eval1 >= F(1024 * 161**2, 2**53) * (C1 + 1)

# A number in [lo/Q,hi/Q] is represented by two integers.
Q = 1 << 192
def enclose(v):
    num = v.numerator * Q
    return num // v.denominator, -((-num) // v.denominator)

def mul_scalar(bounds, num, den):
    lo, hi = bounds
    if num < 0:
        lo, hi = hi, lo
    return (lo*num)//den, -((-(hi*num))//den)

def interval_horner(zr, zi, den, coefficients):
    vr, vi = coefficients[-1]
    for cr, ci in reversed(coefficients[:-1]):
        rr = mul_scalar(vr, zr, den)
        ii = mul_scalar(vi, zi, den)
        ri = mul_scalar(vr, zi, den)
        ir = mul_scalar(vi, zr, den)
        vr = rr[0]-ii[1]+cr[0], rr[1]-ii[0]+cr[1]
        vi = ri[0]+ir[0]+ci[0], ri[1]+ir[1]+ci[1]
    return vr, vi

def dyadic_distance_to_interval(v, bounds):
    exact = F.from_float(v)
    return max(abs(exact-F(bounds[0], Q)), abs(exact-F(bounds[1], Q)))

icoeff = [(enclose(v), (0, 0)) for v in mid]
idcoeff = [((0, 0), enclose(n*v)) for n, v in enumerate(mid)]
fcoeff = [complex(float(v), 0) for v in mid]
fdcoeff = [complex(0, n*float(v)) for n, v in enumerate(mid)]
def float_horner(z, coefficients):
    value = coefficients[-1]
    for c in reversed(coefficients[:-1]):
        value = value*z+c
    return value

def upperfloat(v):
    value = float(v)
    return math.nextafter(value, math.inf) if F.from_float(value) < v else value

up = lambda v: math.nextafter(v, math.inf)
E0 = up(upperfloat(err0) + float(eval0))
E1 = up(upperfloat(err1) + float(eval1))
D2 = upperfloat(M2)
N = 8192
h = F(2, N)
hf = 2.0/N
quadratic = up(up(up(.5*D2)*hf)*hf)
max_value_error = F(0)
max_derivative_error = F(0)
min_exact_margin = None
min_radius_slack = None
worst = None
values = []
checks = 0
stream = hashlib.sha256()
for quadrant in range(2):
    for j in range(N):
        if j % 1024 == 0:
            assert time.time() < CLOCK["hard_end_epoch"] - 300
        den = N*N+j*j
        zr, zi = N*N-j*j, 2*j*N
        assert zr*zr+zi*zi == den*den
        z = complex(zr/den, zi/den)
        if quadrant:
            zr, zi = -zi, zr
            z *= 1j
        p = float_horner(z, fcoeff)
        dp = float_horner(z, fdcoeff)
        assert all(math.isfinite(t) for t in (p.real, p.imag, dp.real, dp.imag))
        vr, vi = interval_horner(zr, zi, den, icoeff)
        dr, di = interval_horner(zr, zi, den, idcoeff)
        ev = dyadic_distance_to_interval(p.real, vr) + dyadic_distance_to_interval(p.imag, vi)
        ed = dyadic_distance_to_interval(dp.real, dr) + dyadic_distance_to_interval(dp.imag, di)
        assert ev <= eval0 and ed <= eval1
        max_value_error = max(max_value_error, ev)
        max_derivative_error = max(max_derivative_error, ed)
        derivative = up(up(abs(dp.real)+abs(dp.imag))+E1)
        radius = up(up(2*E0+up(derivative*hf))+quadratic)
        exact_required_radius = 2*(err0+eval0)+(abs(F.from_float(dp.real))+abs(F.from_float(dp.imag))+err1+eval1)*h+M2*h*h/2
        slack = F.from_float(radius)-exact_required_radius
        assert slack >= 0
        margin = max(abs(F.from_float(p.real)), abs(F.from_float(p.imag)))-F.from_float(radius)
        assert margin > F(20146, 10000)
        if min_exact_margin is None or margin < min_exact_margin:
            min_exact_margin, worst = margin, [quadrant, j]
        min_radius_slack = slack if min_radius_slack is None else min(min_radius_slack, slack)
        values.append(p)
        stream.update((p.real.hex()+","+p.imag.hex()+"\n").encode())
        checks += 1
    print(json.dumps({"stage": "exact_endpoint_checks", "quadrant": quadrant, "count": checks}), flush=True)

# The last endpoint is included by the last upper arc; its reflected arc
# covers the first lower arc. No untested gap is inserted at -1.
p = float_horner(-1+0j, fcoeff)
vr, vi = interval_horner(-1, 0, 1, icoeff)
ev = dyadic_distance_to_interval(p.real, vr)+dyadic_distance_to_interval(p.imag, vi)
assert ev <= eval0
max_value_error = max(max_value_error, ev)
values.append(p)
stream.update((p.real.hex()+","+p.imag.hex()+"\n").encode())
full = values+[v.conjugate() for v in reversed(values[1:-1])]
assert len(full) == 32768
crossings = []
winding = 0
axis_events = 0
for n, p in enumerate(full):
    q = full[(n+1) % len(full)]
    x0, y0, x1, y1 = map(F.from_float, (p.real, p.imag, q.real, q.imag))
    if (y0 <= 0 < y1) or (y1 <= 0 < y0):
        # Independent expression: positive-ray intercept, not angle unwrap.
        intercept = (x0*y1-x1*y0)/(y1-y0)
        assert intercept != 0
        axis_events += 1
        if intercept > 0:
            step = 1 if y1 > y0 else -1
            winding += step
            crossings.append({"index": n, "increment": step, "p": [p.real, p.imag],
                              "q": [q.real, q.imag], "determinant_sign": step})
assert winding == 86 and crossings == a["polygon_crossings"]

report = {
    "started_at_utc": START,
    "completed_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "role": "R participating author of exact endpoint audit; not two-fresh terminal review",
    "input_certificate_sha256": hashlib.sha256(original.read_bytes()).hexdigest(),
    "reproduction_mathematical_fields_identical": True,
    "only_excluded_reproduction_fields": sorted(excluded),
    "all_source_intervals_parsed": 82,
    "all_polynomial_intervals_parsed": 161,
    "exact_interval_denominator": str(Q),
    "value_nodes_enclosed": len(values),
    "derivative_nodes_enclosed": checks,
    "computed_polygon_vertex_stream_upper_sha256": stream.hexdigest(),
    "maximum_value_error_L1_exact_upper": str(max_value_error),
    "maximum_value_error_L1_display": float(max_value_error),
    "maximum_derivative_error_L1_exact_upper": str(max_derivative_error),
    "maximum_derivative_error_L1_display": float(max_derivative_error),
    "strict_minimum_margin_exact": str(min_exact_margin),
    "strict_minimum_margin_display": float(min_exact_margin),
    "minimum_radius_outward_slack_exact": str(min_radius_slack),
    "worst_quadrant_and_node": worst,
    "axis_crossing_events": axis_events,
    "positive_ray_crossings": len(crossings),
    "polygon_winding": winding,
    "symbol_winding": winding-80,
    "real_index_conditional_on_operator_derivation": -2*(winding-80),
    "scalar_bound_displays": {
        "err0": float(err0), "err1": float(err1), "M2": float(M2),
        "tail_moments": [float(v) for v in tail], "C0": float(C0), "C1": float(C1),
        "eval0": float(eval0), "eval1": float(eval1)},
    "python": sys.version,
    "float_info": repr(sys.float_info),
    "hardware_rounding_used_as_proof_assumption_for_endpoint_checks": False,
    "exact_integer_interval_semantics_trusted": True,
    "terminal_U_B_N": False,
    "first_unpaid_physical_arrow": "The particular actual f belongs to Ran(A), with real smooth g at all q6 zeros; not decided."
}
(OUT / "EXACT_ENDPOINT_AUDIT_004.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
print(json.dumps({k: report[k] for k in ("value_nodes_enclosed", "derivative_nodes_enclosed",
    "maximum_value_error_L1_display", "maximum_derivative_error_L1_display",
    "strict_minimum_margin_display", "polygon_winding", "symbol_winding")}), flush=True)
