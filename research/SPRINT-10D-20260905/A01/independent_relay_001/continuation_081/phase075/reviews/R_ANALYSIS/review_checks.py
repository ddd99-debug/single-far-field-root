"""Read-only exact replay/consistency audit for the fixed A1 review packet.

Runs complete all-angle arithmetic, 12 wall cells, every new Cauchy majorant,
and independent Fraction error propagation. Does not run a full wall campaign.
"""
from pathlib import Path
from fractions import Fraction as F
import re
import json
import hashlib
import types
import sys

A1 = Path(__file__).resolve().parents[2] / "tasks" / "A1"
read_hashes = {}


def read(path):
    raw = path.read_bytes()
    read_hashes[str(path)] = hashlib.sha256(raw).hexdigest()
    return raw.decode("utf-8-sig").replace("\r\n", "\n")


source = read(A1 / "ASSEMBLED_REVIEW_PROOF.md")
pattern = r"^## (Source|Input|Reused base dependency source|Reused base dependency input|Reused historical base certificate output|Actual new output) ([^\n]+)\n\n```(?:python|json)\n(.*?)\n```"
blocks = {m.group(2).strip(): m.group(3) for m in re.finditer(pattern, source, re.M | re.S)}
fixtures = {k: json.loads(v) for k, v in blocks.items() if k.endswith(".json")}
d = fixtures["CURRENT_RESPONSE.json"]
a = json.loads(read(A1 / "CURRENT_RESPONSE.json"))
old = fixtures["UPDATED_FINITE_RESPONSE.json"]["rows"][1]
rationals = lambda v: [[F(str(x)) for x in pair] for pair in v]
checks = {
    "base_exact_match_old": all(d["base"][j]["coeffs"] == old[z]["coeffs"] for j, z in enumerate(["plus", "minus"])),
    "beta_exact_match_old": d["beta2_strings"] == old["plus_control"] + old["minus_control"],
    "beta_exact_match_actual": d["beta2_strings"] == a["beta2_strings"],
    "eta_exact_match_actual": d["eta_rational"] == a["eta_rational"],
    "base_rationals_match_actual": all(rationals(d["base"][j]["coeffs"]) == rationals(a["base"][j]["coeffs"]) for j in range(2)),
    "derivative_rationals_match_actual": all(rationals(d["selected_derivative_coeffs"][j]) == rationals(a["selected_derivative_coeffs"][j]) for j in range(2)),
    "endpoint_rationals_match_actual": all(rationals(d["rows"][-1]["shapes"][j]["coeffs"]) == rationals(a["rows"][-1]["shapes"][j]["coeffs"]) for j in range(2)),
    "endpoint_exact_beta_plus_eta": [F(x) + F(y) for x, y in zip(d["beta2_strings"], d["eta_rational"])] == [F(x) for x in d["rows"][-1]["beta_rational"]],
    "coefficient_box": all(F(-1, 5) <= F(x) + t * F(y) <= F(9, 5) for x, y in zip(d["beta2_strings"], d["eta_rational"]) for t in [0, 1]),
}
checks["code_blocks_equal_files"] = {k: v.strip() == read(A1 / k).replace("\r\n", "\n").strip() for k, v in blocks.items() if k.endswith(".py") and (A1 / k).exists()}
checks["embedded_outputs_equal_files"] = {k: v == json.loads(read(A1 / k)) for k, v in fixtures.items() if ("CERTIFICATE" in k or k == "ACTUAL_PHYSICAL_BOUNDS.json") and (A1 / k).exists()}

nm = types.ModuleType("audit_norm_support")
nm.__file__ = str(A1 / "norm_support.py")
exec(compile(blocks["norm_support.py"], "embedded_norm_support.py", "exec"), nm.__dict__)
bp, bm = [nm.trialpoly(z) for z in d["base"]]
wp, wm = [nm.trialpoly({"coeffs": z}) for z in d["selected_derivative_coeffs"]]
ep, em = [nm.trialpoly(z) for z in d["rows"][-1]["shapes"]]
b = nm.normpair(bp, bm)
w = nm.normpair(wp, wm)
linear = nm.normpair(nm.padd(bp, wp), nm.padd(bm, wm))
endpoint = nm.normpair(ep, em)
remainder = nm.normpair(nm.padd(ep, nm.pscale(nm.padd(bp, wp), -1)), nm.padd(em, nm.pscale(nm.padd(bm, wm), -1)))
norms = {"current_norm": b, "derivative_trial_norm": w, "linear_trial_norm": linear,
         "selected_half_J_slope_trial": (linear.sq() - b.sq() - w.sq()) / 2,
         "endpoint_trial_norm": endpoint, "endpoint_linear_remainder_trial_norm": remainder}
norm_matches = {k: v.record() == fixtures["CURRENT_NORM_CERTIFICATE.json"][k] for k, v in norms.items()}

z = types.ModuleType("interval_support")
z.__file__ = str(A1 / "interval_support.py")
exec(compile(blocks["interval_support.py"], "embedded_interval_support.py", "exec"), z.__dict__)
sys.modules["interval_support"] = z
wall = types.ModuleType("wall_check")
wall.__file__ = str(A1 / "current_wall_certificate.py")
# Load definitions but deliberately exclude the author's full wall loop and writes.
definitions = blocks["current_wall_certificate.py"].split("records=[];start=time.time()")[0]
exec(compile(definitions, "embedded_wall_definitions.py", "exec"), wall.__dict__)
records = fixtures["CURRENT_WALL_CERTIFICATE.json"]["records"]
wall_checks = []
for j in range(4):
    side = j % 2
    if j < 2:
        beta = [z.dec(v) for v in d["beta2_strings"][9*side:9*(side+1)]]
        co = wall.decode(d["base"][side]["coeffs"])
        wco = wall.decode(d["selected_derivative_coeffs"][side])
        eta = [z.dec(v) for v in d["eta_rational"][9*side:9*(side+1)]]
        H = max(abs(F(v)) for v in d["eta_rational"][9*side:9*(side+1)])
        K = z.cauchy_bound(wco, z.hconstants(72)) - 2 + z.dec(str(H))*z.I.rat(65**8, 64**8)*wall.radial_derivative_majorant(co)
    else:
        row = d["rows"][-1]
        beta = [z.dec(v) for v in row["beta_rational"][9*side:9*(side+1)]]
        co = wall.decode(row["shapes"][side]["coeffs"])
        wco = eta = None
        K = z.cauchy_bound(co, z.hconstants(72))
    ratio = z.I.rat(1, 8)
    rem = K*z.power(ratio, 21)/(1-ratio)
    drem = K*64*z.power(ratio, 20)*(21-20*ratio)/(1-ratio).sq()
    cells = []
    for cell in [0, 255, 511]:
        jet = wall.jets(beta, z.I.rat(2*cell+1-512, 512), co, wco, eta)
        delta = z.I.rat(1, 512)
        vb = sum((z.crabs(v)*z.power(delta, q) for q, v in enumerate(jet)), z.I()) + rem
        db = sum((z.crabs(jet[q])*q*z.power(delta, q-1) for q in range(1, 21)), z.I()) + drem
        cells.append({"cell": cell, "value_below_record": vb.h <= int(records[j]["sup_value"]["hi_num"]),
                      "dmu_below_record": db.h <= int(records[j]["sup_dmu"]["hi_num"])})
    wall_checks.append({"mode": records[j]["mode"], "side": records[j]["side"],
                        "K_exact_match": K.record() == records[j]["K"],
                        "tail_value_exact_match": rem.record() == records[j]["tail_value"],
                        "tail_dmu_exact_match": drem.record() == records[j]["tail_dmu"], "cells": cells})

# Independent propagation: exact Fraction operations, no author interval class.
S = 2**256
nr = fixtures["CURRENT_NORM_CERTIFICATE.json"]
ar = fixtures["ACTUAL_PHYSICAL_BOUNDS.json"]
interval = lambda r: (F(int(r["lo_num"]), S), F(int(r["hi_num"]), S))
upper = lambda r: F(int(r["hi_num"]), S)
bs = [F(13, 10**13), F(75, 10**12)]
bs1 = [F(18, 10**10), F(119, 10**9)]
Eb = 512*sum(F(40, 29)*x + 8*y for x, y in zip(bs1, bs))
Ed = 8192*sum(upper(records[j]["sup_value"]) + max(abs(F(v)) for v in d["eta_rational"][9*j:9*(j+1)])*(F(45, 29)*bs1[j] + 7*bs[j]) for j in range(2))
Ee = 512*sum(F(40, 29)*upper(row["sup_dmu"]) + 8*upper(row["sup_value"]) for row in records[2:])
Es = Eb*upper(nr["derivative_trial_norm"]) + (upper(nr["current_norm"]) + Eb)*Ed
propagation = {"base_record_upper_valid": Eb <= upper(ar["errors"]["base"]),
               "derivative_record_upper_valid": Ed <= upper(ar["errors"]["derivative"]),
               "endpoint_record_upper_valid": Ee <= upper(ar["errors"]["endpoint"])}
pairs = {"current_norm": ("current_norm", Eb), "derivative_norm": ("derivative_trial_norm", Ed),
         "linear_norm": ("linear_trial_norm", Eb+Ed), "endpoint_norm": ("endpoint_trial_norm", Ee),
         "nonlinear_remainder_norm": ("endpoint_linear_remainder_trial_norm", Eb+Ed+Ee)}
for key, (nk, error) in pairs.items():
    lo, hi = interval(nr[nk]); alo, ahi = interval(ar["actual"][key])
    propagation[key] = alo <= lo-error and ahi >= hi+error
lo, hi = interval(nr["selected_half_J_slope_trial"])
alo, ahi = interval(ar["actual"]["J_prime"])
propagation["J_prime"] = alo <= 2*(lo-Es) and ahi >= 2*(hi+Es)
propagation["strict_contraction_ratio"] = upper(ar["actual"]["endpoint_norm"]) < F(989, 1000)*interval(ar["actual"]["current_norm"])[0]
propagation["endpoint_below_linear"] = upper(ar["actual"]["endpoint_norm"]) < interval(ar["actual"]["linear_norm"])[0]

print(json.dumps({"scope": __doc__, "fixture_checks": checks, "all_angle_exact_matches": norm_matches,
                  "all_angle_results": {k: v.record() for k, v in norms.items()},
                  "wall_majorants_and_twelve_cells": wall_checks, "independent_propagation": propagation,
                  "read_sha256": read_hashes}, indent=2))
assert all(norm_matches.values()) and all(propagation.values())
