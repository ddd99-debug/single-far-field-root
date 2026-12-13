"""Outgoing ring-source forward solves and shape derivatives for nested axial walls."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from axial_true_plane_nested_shape_search import (
    ROOT, coefficients_to_radius, doublet_radii, np, roots_legendre, least_squares)
from scipy.special import j0


class Rings:
    def __init__(self, rings, azimuth, shape_count):
        self.rings, self.azimuth, self.shape_count = rings, azimuth, shape_count
        self.source_theta = np.pi * (np.arange(rings) + 0.5) / rings
        self.target_theta = np.pi * (np.arange(2 * rings + 1) + 0.5) / (2 * rings + 1)
        self.far_mu, weights = roots_legendre(74)
        self.far_weights = np.sqrt(weights / 2)
        self.far_perp = np.sqrt(1 - self.far_mu**2)
        self.cosphi = np.cos((np.arange(azimuth) + 0.5) * (2 * np.pi / azimuth))
        self.fractions = 0.76 + 0.024 * np.cos(3 * self.source_theta + 0.13)
        self.cutoff = 1e-10

    def geometry(self, coefficients, theta):
        mu = np.cos(theta)
        shape = coefficients_to_radius(mu, self.shape_count)
        return shape @ coefficients, mu, np.sin(theta), shape

    def columns(self, coefficients, theta, derivative, count=None):
        radii, mu, perp, shape = self.geometry(coefficients, theta)
        rs, mus, perps, _ = self.geometry(coefficients, self.source_theta)
        rs *= self.fractions
        cosphi = self.cosphi if count is None else np.cos((np.arange(count) + 0.5) * (2*np.pi/count))
        matrix = np.empty((len(mu), self.rings), complex)
        radial = np.empty_like(matrix) if derivative else None
        for start in range(0, len(mu), 20):
            sl = slice(start, start + 20)
            cosg = (mu[sl, None] * mus)[..., None] + (perp[sl, None] * perps)[..., None] * cosphi
            rx = radii[sl, None, None]
            ry = rs[None, :, None]
            dist = np.sqrt(rx**2 + ry**2 - 2 * rx * ry * cosg)
            kernel = np.exp(1j * dist) / dist
            matrix[sl] = kernel.mean(axis=2)
            if derivative:
                radial[sl] = (kernel * (1j - 1/dist) * (rx-ry*cosg) / dist).mean(axis=2)
        far_matrix = 4*np.pi * np.exp(-1j * self.far_mu[:, None] * (rs*mus))
        far_matrix *= j0(self.far_perp[:, None] * (rs*perps))
        return matrix, radial, np.exp(1j * radii * mu), far_matrix, shape

    def solve(self, coefficients, derivative=True):
        m, dr, p, f, shape = self.columns(coefficients, self.target_theta, derivative)
        left, singular, right = np.linalg.svd(m, full_matrices=False)
        active = singular > self.cutoff * singular[0]
        inverse = (right[active].conj().T / singular[active]) @ left[:, active].conj().T
        density = inverse @ (-p)
        far = self.far_weights * (f @ density)
        if not derivative:
            return far, density
        radial_total = 1j * np.cos(self.target_theta) * p + dr @ density
        # The Eulerian solution has trace -v_r times the radial graph variation.
        derivative_far = (self.far_weights[:, None] * f) @ inverse @ (-radial_total[:, None] * shape)
        return far, derivative_far

    def check(self, coefficients):
        far, density = self.solve(coefficients, False)
        theta = np.pi * (np.arange(3*self.rings+9) + 0.173) / (3*self.rings+9)
        theta = np.r_[0., theta, np.pi]
        m, _, p, _, _ = self.columns(coefficients, theta, False, 2*self.azimuth)
        err = p + m @ density
        return far, dict(wall_max=float(np.max(abs(err))),
                         wall_rms=float(np.linalg.norm(err) / np.sqrt(len(err))),
                         source_l1=float(np.sum(abs(density))))


class Objective:
    def __init__(self, solver, dim, anchor):
        self.solver, self.dim, self.anchor = solver, dim, anchor
        self.previous = None

    def walls(self, x):
        return x[:self.dim], x[:self.dim] + np.r_[x[self.dim:], self.anchor]

    def compute(self, x):
        if self.previous is not None and np.array_equal(x, self.previous):
            return self.value, self.jacobian
        a, b = self.walls(x)
        fa, da = self.solver.solve(a)
        fb, db = self.solver.solve(b)
        df = np.column_stack((db-da, db[:, :-1]))
        diff = fb-fa
        self.value = np.r_[diff.real, diff.imag]
        self.jacobian = np.vstack((df.real, df.imag))
        self.previous = x.copy()
        return self.value, self.jacobian


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--evaluations", type=int, default=75)
    parser.add_argument("--rings", type=int, default=36)
    parser.add_argument("--anchor", type=float, default=5.)
    parser.add_argument("--shape-count", type=int, default=6)
    parser.add_argument("--clearance", type=float, default=0.4)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    c = args.shape_count
    a0, b0 = doublet_radii()
    lo = np.r_[np.full(c, .68*a0), np.full(c-1, args.clearance)]
    hi = np.r_[np.full(c, 1.45*a0), np.full(c-1, 7.5)]
    rng = np.random.default_rng(args.seed)
    start = (np.r_[np.full(c, a0), np.full(c-1, b0-a0)] if args.seed == 0
             else rng.uniform(lo+.15*(hi-lo), hi-.15*(hi-lo)))
    solver = Rings(args.rings, 80, c)
    obj = Objective(solver, c, args.anchor)
    first, jac = obj.compute(start)
    direction = rng.normal(size=len(start))
    direction /= np.linalg.norm(direction)
    delta = 1e-5
    numerical = (obj.compute(start+delta*direction)[0]-obj.compute(start-delta*direction)[0])/(2*delta)
    derivative_error = np.linalg.norm(numerical-jac@direction)/np.linalg.norm(numerical)
    opt = least_squares(lambda x: obj.compute(x)[0], start, jac=lambda x: obj.compute(x)[1],
                        bounds=(lo, hi), max_nfev=args.evaluations, ftol=2e-8, xtol=2e-8, gtol=1e-7)
    a, b = obj.walls(opt.x)
    rows, last, best = [], None, None
    for rings, nphi in [(args.rings, 80), (58, 150), (84, 210), (112, 260)]:
        validation = Rings(rings, nphi, c)
        fa, inn = validation.check(a)
        fb, out = validation.check(b)
        difference = fb-fa
        row = dict(rings=rings, azimuth=nphi, inner=inn, outer=out,
                   difference=float(np.linalg.norm(difference)),
                   relative=float(np.linalg.norm(difference)/np.linalg.norm(fb)))
        if last is not None:
            row["column_change"] = float(np.linalg.norm(difference-last))
        rows.append(row)
        best = row
        last = difference
    pre_a, pre_b = obj.walls(start)
    rec = dict(seed=args.seed, k=1, incident="exp(i z)", doublet_seed_radii=[a0,b0],
               radial_gap_bound=args.clearance, fixed_downstream_gap=args.anchor,
               inner_coefficients=a.tolist(), outer_coefficients=b.tolist(),
               initial_coefficients=[pre_a.tolist(),pre_b.tolist()],
               initial_difference=float(np.linalg.norm(first)),
               initial_directional_relative_derivative_error=float(derivative_error),
               evaluations=opt.nfev, stop=str(opt.message), validation=rows,
               qualification="Numerical physical candidates; no proof of nonexistence or existence.")
    args.output.parent.mkdir(exist_ok=True, parents=True)
    args.output.write_text(json.dumps(rec, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(dict(seed=args.seed, relative=best["relative"], error=best["column_change"],
                          heldout=max(best[x]["wall_max"] for x in ["inner","outer"]),
                          jac_error=derivative_error)), flush=True)


if __name__ == "__main__":
    main()
