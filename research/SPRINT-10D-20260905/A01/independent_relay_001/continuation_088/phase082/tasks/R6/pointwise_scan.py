"""Exploratory actual-ball meridional zero scan. Not a certified existence proof.

Uses the prescribed unit plane, complete partial-wave formula truncated only for
diagnostics. The normal wall at r=a is deflated. No new illumination is used.
"""
import cmath
import importlib.util
import json
import math
from pathlib import Path

spec = importlib.util.spec_from_file_location("r6check", Path(__file__).with_name("check.py"))
base = importlib.util.module_from_spec(spec)
# Read definitions without executing the diagnostic output block in check.py.
source = Path(__file__).with_name("check.py").read_text(encoding="utf-8")
exec(source.split("result = {")[0], base.__dict__)


def build(a, cap):
    ya = base.y_spherical_all(cap, a)
    j = [base.j_spherical(l, a) for l in range(cap + 1)]
    return [-j[l] / (j[l] + 1j * ya[l]) for l in range(cap + 1)]


def field(a, r, mu, cap, scat):
    ys = base.y_spherical_all(cap + 1, r)
    js = [base.j_spherical(l, r) for l in range(cap + 2)]
    ps = base.legendre_all(cap, mu)
    # Keep the unit plane exact, with only its outgoing scattered tail truncated.
    value = cmath.exp(1j * r * mu)
    dr = 1j * mu * value
    dm = 1j * r * value
    for l in range(cap + 1):
        h = js[l] + 1j * ys[l]
        hp = l * h / r - js[l + 1] - 1j * ys[l + 1]
        pp = 0.0 if l == 0 else l * (ps[l - 1] - mu * ps[l]) / (1 - mu * mu)
        factor = (1j ** l) * (2 * l + 1) * scat[l]
        value += factor * h * ps[l]
        dr += factor * hp * ps[l]
        dm += factor * h * pp
    t = r - a
    return value / t, (dr * t - value) / (t * t), dm / t, value


def newton(a, r0, mu0, cap, scat):
    r, mu = r0, mu0
    history = []
    for iteration in range(35):
        v, vr, vm, raw = field(a, r, mu, cap, scat)
        jac = vr.real * vm.imag - vm.real * vr.imag
        history.append((r, mu, abs(v), jac))
        if abs(v) < 1e-10:
            return {"r": r, "mu": mu, "raw_residual": abs(raw),
                    "deflated_residual": abs(v), "jacobian": jac,
                    "iterations": iteration, "last_steps": history[-3:]}
        if abs(jac) < 1e-14:
            return None
        delta_r = (-v.real * vm.imag + vm.real * v.imag) / jac
        delta_m = (-vr.real * v.imag + v.real * vr.imag) / jac
        step = 1.0
        accepted = False
        for attempt in range(14):
            nr, nm = r + step * delta_r, mu + step * delta_m
            if a + 0.02 < nr < a + 12 and -0.998 < nm < 0.998:
                nv = field(a, nr, nm, cap, scat)[0]
                if abs(nv) < abs(v):
                    r, mu, accepted = nr, nm, True
                    break
            step /= 2
        if not accepted:
            return None
    return None


results = []
for a in [math.pi, 2 * math.pi, 3 * math.pi]:
    cap = 40
    scat = build(a, cap)
    roots = []
    seeds = 0
    for radial_step in range(1, 9):
        for polar_step in range(17):
            r0, mu0 = a + radial_step, -0.96 + 0.12 * polar_step
            root = newton(a, r0, mu0, cap, scat)
            seeds += 1
            if root and not any(abs(root["r"] - old["r"]) + abs(root["mu"] - old["mu"]) < 1e-5 for old in roots):
                roots.append(root)
    for root in roots:
        high = field(a, root["r"], root["mu"], 55, build(a, 55))
        root["cap55_raw_residual"] = abs(high[3])
        root["cap55_jacobian"] = high[1].real * high[2].imag - high[2].real * high[1].imag
    results.append({"a": a, "seeds": seeds, "cap": cap, "roots": roots})

out = {"evidence_grade": "EXPLORATORY_FLOATING_POINT_ONLY",
       "scope": "Actual unit-plane response of an unchanged single ball; isolated meridional zero candidates only; neither zero walls nor second physical obstacles.",
       "normalization": "k=1; arbitrary fixed k restored by radii divided by k and unchanged d via mu=omega dot d.",
       "results": results}
Path(__file__).with_name("pointwise_scan_output.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print(json.dumps(out, indent=2))
