"""Optimize the actual single-plane columns of positive-gap analytic axial solids.

At k=1 every trial has two distinct star-shaped solids with connected smooth
walls and own exteriors. Outgoing partial waves enforce radiation exactly.
All optimization residuals are screened on fresh angular grids and new modal
orders. These numerical checks do not certify an exact far-field identity.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "local-computational-libraries"))

import numpy as np
from scipy.linalg import lu_factor, lu_solve
from scipy.optimize import brentq, least_squares
from scipy.special import comb, roots_legendre, spherical_jn, spherical_yn


def hankel(orders, radii, derivative=False):
    return spherical_jn(orders, radii, derivative=derivative) + 1j * spherical_yn(
        orders, radii, derivative=derivative
    )


def coefficients_to_radius(nodes, count):
    t = (1 + nodes[:, None]) / 2
    degrees = np.arange(count)
    return comb(count - 1, degrees) * t**degrees * (1 - t)**(count - 1 - degrees)


def doublet_radii():
    length = 2 * np.pi

    def determinant(a):
        b = a + length
        return spherical_jn(7, a) * spherical_yn(7, b) - spherical_yn(7, a) * spherical_jn(7, b)

    a = brentq(determinant, 0.6, 35)
    return a, a + length


class Forward:
    def __init__(self, count, shape_count, reference_radius):
        self.nodes, _ = roots_legendre(count)
        self.orders = np.arange(count)
        self.legendre = np.polynomial.legendre.legvander(self.nodes, count - 1)
        self.shape = coefficients_to_radius(self.nodes, shape_count)
        self.h0 = hankel(self.orders, reference_radius)
        self.far_scale = (4 * np.pi * (-1j) ** (self.orders + 1) /
                          (self.h0 * np.sqrt(2 * self.orders + 1)))
        self.shape_count = shape_count

    def solve(self, coefficients, jacobian=False):
        radii = self.shape @ coefficients
        basis = self.legendre * hankel(self.orders, radii[:, None]) / self.h0
        plane = np.exp(1j * self.nodes * radii)
        scales = np.linalg.norm(basis, axis=0)
        factor = lu_factor(basis / scales)
        outgoing = lu_solve(factor, -plane) / scales
        far = self.far_scale * outgoing
        if not jacobian:
            return far, outgoing
        derivative_basis = self.legendre * hankel(self.orders, radii[:, None], True) / self.h0
        radial = 1j * self.nodes * plane + derivative_basis @ outgoing
        dc = lu_solve(factor, -radial[:, None] * self.shape) / scales[:, None]
        return far, self.far_scale[:, None] * dc

    def validate(self, coefficients, outgoing, test_count):
        x = np.cos(np.pi * (np.arange(test_count) + 0.371) / test_count)
        v = np.polynomial.legendre.legvander(x, len(self.orders) - 1)
        r = coefficients_to_radius(x, self.shape_count) @ coefficients
        residual = np.exp(1j * r * x) + (v * hankel(self.orders, r[:, None]) / self.h0) @ outgoing
        return dict(heldout_max=float(np.max(abs(residual))),
                    heldout_rms=float(np.linalg.norm(residual) / np.sqrt(test_count)))


class Joint:
    def __init__(self, n, dim, seed_radius, anchor, clearance):
        self.inner = Forward(n, dim, seed_radius)
        self.outer = Forward(n, dim, seed_radius + np.pi)
        self.anchor = anchor
        self.clearance = clearance
        self.dim = dim
        self.key = None

    def walls(self, x):
        a = x[:self.dim]
        gap = np.r_[x[self.dim:], self.anchor]
        return a, a + gap

    def evaluate(self, x):
        if self.key is not None and np.array_equal(x, self.key):
            return self.value, self.jac
        a, b = self.walls(x)
        fa, dfa = self.inner.solve(a, True)
        fb, dfb = self.outer.solve(b, True)
        diff = fb - fa
        derivative = np.column_stack((dfb - dfa, dfb[:, :-1]))
        self.key = x.copy()
        self.value = np.r_[diff.real, diff.imag]
        self.jac = np.vstack((derivative.real, derivative.imag))
        return self.value, self.jac


def diagnostics(a, b, reference_radius, orders):
    records = []
    last = None
    for n in orders:
        sol_a = Forward(n, len(a), reference_radius)
        sol_b = Forward(n, len(a), reference_radius + np.pi)
        fa, ca = sol_a.solve(a)
        fb, cb = sol_b.solve(b)
        diff = fb - fa
        row = dict(order=n - 1, inner=sol_a.validate(a, ca, 5 * n + 7),
                   outer=sol_b.validate(b, cb, 5 * n + 7),
                   inner_far_norm=float(np.linalg.norm(fa)),
                   outer_far_norm=float(np.linalg.norm(fb)),
                   mismatch=float(np.linalg.norm(diff)),
                   relative=float(np.linalg.norm(diff) / np.linalg.norm(fb)))
        if last is not None:
            row["far_difference_change"] = float(np.linalg.norm(diff - np.pad(last, (0, n - len(last)))))
        last = diff
        records.append(row)
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--count", type=int, default=39)
    parser.add_argument("--shape-count", type=int, default=6)
    parser.add_argument("--evaluations", type=int, default=100)
    parser.add_argument("--clearance", type=float, default=0.4)
    parser.add_argument("--anchor", type=float, default=5)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    a0, b0 = doublet_radii()
    rng = np.random.default_rng(args.seed)
    operator = Joint(args.count, args.shape_count, a0, args.anchor, args.clearance)
    c = args.shape_count
    lo = np.r_[np.full(c, 0.68 * a0), np.full(c - 1, args.clearance)]
    hi = np.r_[np.full(c, 1.45 * a0), np.full(c - 1, 7.5)]
    if args.seed == 0:
        start = np.r_[np.full(c, a0), np.full(c - 1, b0 - a0)]
    else:
        start = rng.uniform(lo + 0.15 * (hi - lo), hi - 0.15 * (hi - lo))
    result = least_squares(lambda x: operator.evaluate(x)[0], start,
                           jac=lambda x: operator.evaluate(x)[1], bounds=(lo, hi),
                           max_nfev=args.evaluations, ftol=2e-9, xtol=2e-9, gtol=1e-8)
    a, b = operator.walls(result.x)
    pre_a, pre_b = operator.walls(start)
    initial = diagnostics(pre_a, pre_b, a0, [args.count])
    validation = diagnostics(a, b, a0, sorted(set([args.count, 55, 69, 85])))
    document = dict(model="Full coefficient-one axial plane; positive radial Bernstein walls; k=1",
                    seed=args.seed, doublet_radii=[a0, b0], fixed_downstream_gap=args.anchor,
                    minimum_radial_gap_bound=args.clearance, shapes=[a.tolist(), b.tolist()],
                    initial_shapes=[pre_a.tolist(), pre_b.tolist()], training_order=args.count - 1,
                    evaluations=result.nfev, solver_stop=str(result.message),
                    initial=initial, validation=validation,
                    qualification="Exploratory numerical fit; radial gap is not Euclidean clearance.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(dict(seed=args.seed, initial=initial[-1]["relative"],
                          final=validation[-1]["relative"], max_heldout=max(
                              validation[-1][p]["heldout_max"] for p in ["inner", "outer"]),
                          order_change=validation[-1]["far_difference_change"])), flush=True)


if __name__ == "__main__":
    main()
