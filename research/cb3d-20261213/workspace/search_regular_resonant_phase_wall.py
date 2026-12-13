"""Search radial graphs for a strictly signed demodulated pressure, at k=1.
Numerical discovery only. Complex spherical multipoles are fitted to the
actual Dirichlet trace of exp(i*z) on a trial analytic wall.
"""
import json
import os
import sys
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "local-computational-libraries"))

import numpy as np
from numpy.polynomial.legendre import legval, legvander
from scipy.optimize import linprog
from scipy.special import spherical_jn, spherical_yn


def multipoles(orders, radii, reference):
    h0 = spherical_jn(orders, reference) + 1j * spherical_yn(orders, reference)
    r = radii[:, None]
    h = spherical_jn(orders, r) + 1j * spherical_yn(orders, r)
    hp = np.empty_like(h)
    hp[:, 0] = h[:, 0] * (1j - 1/r[:, 0])
    hp[:, 1:] = h[:, :-1] - (orders[1:] + 1) * h[:, 1:] / r
    return h / h0, hp / h0


def evaluate(params, nodes, terms=32):
    reference = params[0]
    orders = np.arange(terms)
    fit = np.cos((np.arange(2 * terms) + 0.5) * np.pi / (2 * terms))
    radii = legval(fit, params)
    h, _ = multipoles(orders, radii, reference)
    matrix = legvander(fit, terms - 1) * h
    coeff, *_ = np.linalg.lstsq(matrix, -np.exp(1j * radii * fit), rcond=1e-14)
    radii = legval(nodes, params)
    plane = np.exp(1j * radii * nodes)
    h, hp = multipoles(orders, radii, reference)
    ang = legvander(nodes, terms - 1)
    trace = plane + (ang * h) @ coeff
    deriv = 1j * nodes * plane + (ang * hp) @ coeff
    return np.imag(plane.conj() * deriv), float(np.max(np.abs(trace)))


def housing_radius(nodes):
    room = np.pi + 0.025
    ring = 2 * room / np.sqrt(3) + 0.025
    disc = room * room - ring * ring * nodes**2
    envelope = ring * np.sqrt(np.maximum(0, 1 - nodes**2)) + np.sqrt(np.maximum(0, disc))
    return np.where(disc >= 0, envelope + 0.035, 3.5)


def search(base=7., modes=9, max_iter=45):
    nodes = np.cos(np.linspace(0, np.pi, 161))
    geometry = legvander(nodes, modes - 1)
    lower = housing_radius(nodes)
    params = np.zeros(modes)
    params[0] = base
    trust = .20
    for it in range(max_iter):
        y, err = evaluate(params, nodes)
        old = max(y)
        print(it, f"max {old:.8f} dirichlet residual {err:.2e} min-room-gap {min(geometry@params-lower):.3f}", flush=True)
        if old < -.008:
            break
        step = .0002
        jac = np.column_stack([(evaluate(params + row*step, nodes)[0]-y)/step for row in np.eye(modes)])
        n = len(nodes)
        aub = np.vstack([np.column_stack([jac, -np.ones(n)]),
                         np.column_stack([-geometry, np.zeros(n)]),
                         np.column_stack([geometry, np.zeros(n)])])
        bub = np.r_[-y, geometry @ params-lower, 9.5-geometry@params]
        bounds = [(-trust/(1+.08*i), trust/(1+.08*i)) for i in range(modes)] + [(None, None)]
        lp = linprog(np.r_[np.zeros(modes), 1], A_ub=aub, b_ub=bub, bounds=bounds, method="highs")
        if not lp.success:
            break
        delta = lp.x[:-1]
        accepted = False
        for power in range(8):
            candidate = params + 2.**(-power) * delta
            ny, ne = evaluate(candidate, nodes)
            if max(ny) < old - 1e-7 and ne < .002:
                params = candidate
                trust = min(.3, trust*1.08)
                accepted = True
                break
        if not accepted:
            trust *= .5
        if trust < .0005:
            break
    test = np.cos(np.linspace(0, np.pi, 1201))
    ret = {"radial_legendre": params.tolist(), "k": 1, "fit_type": "numerical discovery"}
    for terms in (26, 34, 42, 50, 64):
        y, err = evaluate(params, test, terms)
        ret[str(terms)] = {"max":float(max(y)), "min":float(min(y)), "location_of_max":float(test[np.argmax(y)]),
                           "sup_trace_residual": err, "min_room_gap": float(np.min(legval(test,params)-housing_radius(test)))}
    return ret


if __name__ == "__main__":
    args = sys.argv[1:]
    result = search(float(args[0]) if args else 7., int(args[1]) if len(args)>1 else 9)
    print(json.dumps(result, indent=2), flush=True)
    if len(args)>2:
        path = ROOT / args[2]
        with path.open("x",encoding="utf8") as out:
            json.dump(result,out,indent=2)

