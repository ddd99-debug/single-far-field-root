"""Screen strictly separated analytic radial walls for an actual unit plane.

The residual is a quadrature diagnostic on outgoing trial fields. The script
does not infer equality of far fields from finite traces or angular precision.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "local-computational-libraries"))
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from numpy.polynomial.legendre import leggauss, legvander
from scipy.optimize import least_squares
from scipy.special import spherical_jn, spherical_yn


class Trial:
    def __init__(self, num_modes, num_angles, shape_degree):
        self.num_modes = num_modes
        self.shape_degree = shape_degree
        self.mu, weights = leggauss(num_angles)
        self.sqrt_weights = np.sqrt(weights / 2)
        self.angles = legvander(self.mu, num_modes - 1)
        self.shape = legvander(self.mu, shape_degree)
        self.orders = np.arange(num_modes)[None, :]
        self.inner_orders = [0, *range(2, shape_degree + 1)]

    def walls(self, x):
        inner_shape = self.shape[:, self.inner_orders] @ x[:self.shape_degree]
        gap_shape = self.shape @ x[self.shape_degree:]
        inner = 4.0 + 2.0 * np.tanh(inner_shape)
        gap = 3.2 + 1.7 * np.tanh(gap_shape)
        return inner, inner + gap

    def system(self, x):
        matrices = []
        incidences = []
        for r in self.walls(x):
            radial = spherical_jn(self.orders, r[:, None]) + 1j * spherical_yn(
                self.orders, r[:, None]
            )
            matrices.append(radial * self.angles)
            incidences.append(np.exp(1j * r * self.mu))
        return np.vstack(matrices), np.concatenate(incidences)

    def coefficients(self, x):
        matrix, incident = self.system(x)
        weights = np.tile(self.sqrt_weights, 2)
        weighted = matrix * weights[:, None]
        scales = np.linalg.norm(weighted, axis=0)
        coefficients, _, rank, singular = np.linalg.lstsq(
            weighted / scales, -incident * weights, rcond=1e-13
        )
        return coefficients / scales, int(rank), float(singular[0] / singular[-1])

    def residual(self, x):
        matrix, incident = self.system(x)
        weights = np.tile(self.sqrt_weights, 2)
        weighted = matrix * weights[:, None]
        scales = np.linalg.norm(weighted, axis=0)
        normalized = weighted / scales
        columns = np.linalg.lstsq(normalized, -incident * weights, rcond=1e-13)[0]
        error = normalized @ columns + incident * weights
        return np.concatenate((error.real, error.imag))


def report(trial, x, seed):
    coef, rank, cond = trial.coefficients(x)
    check = Trial(trial.num_modes, 239, trial.shape_degree)
    matrix, incident = check.system(x)
    errors = np.abs(matrix @ coef + incident).reshape(2, -1)
    inner, outer = check.walls(x)
    return {
        "starting_profile": seed,
        "trial_modes": trial.num_modes,
        "shape_degree": trial.shape_degree,
        "training_polar_nodes": len(trial.mu),
        "validation_polar_nodes": len(check.mu),
        "least_squares_rank": rank,
        "normalized_condition_number": cond,
        "validation_wall_rms": np.sqrt((errors**2) @ (check.sqrt_weights**2)).tolist(),
        "validation_wall_maximum": np.max(errors, axis=1).tolist(),
        "inner_radius_minmax": [float(inner.min()), float(inner.max())],
        "radial_gap_minmax": [float((outer-inner).min()), float((outer-inner).max())],
        "shape_parameters": x.tolist(),
        "outgoing_coefficients_real": coef.real.tolist(),
        "outgoing_coefficients_imaginary": coef.imag.tolist(),
    }


def main():
    seed, modes, degree, evaluations = map(int, sys.argv[1:5])
    data_dir = ROOT / "pure-plane-axisymmetric-screen-20261202"
    data_dir.mkdir(exist_ok=True)
    trial = Trial(modes, max(32, 2*modes+5), degree)
    x = np.zeros(2*degree + 1)
    rng = np.random.default_rng(seed)
    if seed:
        x = rng.uniform(-0.48, 0.48, len(x))
        x[1] += (0.7 if seed % 2 else -0.7)
        x[degree+2] += (-0.6 if seed % 2 else 0.6)
    if len(sys.argv) > 5:
        coarse = json.loads(Path(sys.argv[5]).read_text(encoding="utf-8"))
        prior = coarse["after"]["shape_parameters"]
        old_degree = coarse["after"]["shape_degree"]
        x[:] = 0
        x[:old_degree] = prior[:old_degree]
        x[degree:degree+old_degree+1] = prior[old_degree:]
    before = report(trial, x, seed)
    result = least_squares(trial.residual, x, bounds=(-1.7,1.7),
                           max_nfev=evaluations, ftol=2e-9, xtol=1e-9, gtol=1e-9)
    after = report(trial, result.x, seed)
    name = data_dir / f"seed-{seed}-modes-{modes}-degree-{degree}-calls-{evaluations}.json"
    name.write_text(json.dumps({
        "status": "NUMERICAL_SCREEN_ONLY",
        "wave_number": 1,
        "incident": "exp(i z)",
        "model": "finite outgoing spherical multipoles supported at the origin",
        "before": before,
        "after": after,
        "nfev": result.nfev,
        "termination": result.message,
    }, indent=2)+"\n", encoding="utf-8")
    print(name.name, result.nfev, before["validation_wall_rms"], after["validation_wall_rms"],
          after["validation_wall_maximum"], flush=True)


if __name__ == "__main__":
    main()

