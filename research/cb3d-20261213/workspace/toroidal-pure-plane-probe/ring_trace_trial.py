"""Reproducible floating-point search for a connected double wall at unit plane e^(iz)."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np


def fourier(theta, degree):
    cols = [np.ones_like(theta)]
    for j in range(1, degree + 1):
        cols.extend([np.cos(j * theta), np.sin(j * theta)])
    return np.column_stack(cols)


def radials(parameters, design, limits):
    mid = (limits[1] + limits[0]) / 2.0
    span = (limits[1] - limits[0]) / 2.0
    v = np.tanh(design @ parameters)
    return mid + span * v, (span * (1.0 - v * v))[:, None] * design


class RingTrial:
    def __init__(self, setup, points, quadrature, validation=False):
        self.setup = setup
        self.theta = 2 * np.pi * (np.arange(points) + (0.371 if validation else 0.0)) / points
        self.design = fourier(self.theta, setup.degree)
        self.cos = np.cos(self.theta)
        self.sin = np.sin(self.theta)
        angle = 2 * np.pi * (np.arange(setup.sources) + 0.191) / setup.sources
        self.source_rho = setup.major + setup.source_radius * np.cos(angle)
        self.source_z = setup.source_radius * np.sin(angle)
        half = np.pi * (np.arange(quadrature) + 0.5) / quadrature
        self.sine_square = np.sin(half / 2.0) ** 2
        self.delta_cos = 2.0 * self.sine_square

    def section(self, profile, limits, derivatives):
        r, ds = radials(profile, self.design, limits)
        rho = self.setup.major + r * self.cos
        z = r * self.sin
        horizontal = rho[:, None] - self.source_rho
        vertical = z[:, None] - self.source_z
        # Rings are integrated with normalized uniform angular measure, the
        # normalization 1/(4 pi) is absorbed into the complex source strengths.
        distance = np.sqrt(
            (horizontal**2 + vertical**2)[:, :, None]
            + 4.0 * rho[:, None, None] * self.source_rho[None, :, None] * self.sine_square
        )
        density = np.exp(1j * distance) / distance
        kernel = np.mean(density, axis=2)
        plane = np.exp(1j * z)
        if not derivatives:
            return kernel, plane, None, ds
        scalar = ((horizontal[:, :, None] + self.source_rho[None, :, None] * self.delta_cos)
                  * self.cos[:, None, None] + vertical[:, :, None] * self.sin[:, None, None])
        derivative = np.mean(density * (1j - 1.0 / distance) * scalar / distance, axis=2)
        return kernel, plane, derivative, ds

    def evaluate(self, params, derivatives=False):
        m = self.design.shape[1]
        a = self.section(params[:m], self.setup.inner, derivatives)
        b = self.section(params[m:], self.setup.outer, derivatives)
        mat = np.vstack([a[0], b[0]])
        plane = np.concatenate([a[1], b[1]])
        left, values, vh = np.linalg.svd(mat, full_matrices=False)
        used = values > self.setup.svd * values[0]
        coef = vh[used].conj().T @ ((left[:, used].conj().T @ (-plane)) / values[used])
        residual = mat @ coef + plane
        if not derivatives:
            return residual, coef, values, (a, b)
        # The real shape increments and complex source increments are solved
        # jointly by eliminating the latter in a Gauss--Newton step.
        derivative = np.zeros((len(plane), 2 * m), dtype=complex)
        count = len(self.theta)
        for j, item in enumerate((a, b)):
            radial_derivative = 1j * self.sin * item[1] + item[2] @ coef
            derivative[count*j:count*(j+1), m*j:m*(j+1)] = radial_derivative[:, None] * item[3]
        q = left[:, used]
        derivative -= q @ (q.conj().T @ derivative)
        return residual, derivative, coef, values


def paired(x):
    return np.column_stack([x.real, x.imag]).tolist()


def rms(x):
    return float(np.sqrt(np.mean(np.abs(x) ** 2)))


def solve(args):
    rng = np.random.default_rng(args.seed)
    m = 2 * args.degree + 1
    initial = rng.normal(size=(2, m)) * args.variation
    for j in range(1, args.degree + 1):
        initial[:, 2*j-1:2*j+1] /= 0.5 + j
    initial[0, 0] += args.start_inner
    initial[1, 0] += args.start_outer
    params = initial.ravel()
    if args.resume:
        saved = json.loads(Path(args.resume).read_text(encoding="utf8"))
        old = np.array(saved["parameters"]).reshape(2, -1)
        common = min(m, old.shape[1])
        params = np.zeros((2, m))
        params[:, :common] = old[:, :common]
        params = params.ravel()
    model = RingTrial(args, args.points, args.quadrature)
    damping = args.damping
    normalizer = np.sqrt(2 * args.points)
    weights = np.tile([1.0] + [1.0 + (j/2.0)**2 for j in range(1, args.degree + 1) for _ in range(2)], 2)
    trajectory = []
    target = Path(args.out)
    for step in range(args.steps):
        residual, derivative, coef, values = model.evaluate(params, True)
        loss = rms(residual)
        jmat = np.vstack([derivative.real, derivative.imag]) / normalizer
        residual_channels = np.concatenate([residual.real, residual.imag]) / normalizer
        jac = jmat.T @ jmat
        gradient = jmat.T @ residual_channels
        accepted = False
        for _ in range(7):
            delta = np.linalg.solve(jac + damping**2 * np.diag(weights**2), -gradient)
            magnitude = float(np.max(np.abs(delta)))
            if magnitude > args.max_step:
                delta *= args.max_step / magnitude
            trial = params + delta
            newloss = rms(model.evaluate(trial)[0])
            if newloss < loss - 1e-13:
                params = trial
                damping = max(damping * 0.72, 1e-5)
                accepted = True
                break
            damping *= 2.7
        trajectory.append([step, loss, float(np.linalg.norm(coef)), int(np.sum(values > values[0] * args.svd)), damping, accepted])
        if step % 8 == 0 or not accepted:
            print(args.seed, step, "train rms", round(loss, 8), "source norm", round(np.linalg.norm(coef), 3), flush=True)
        if not accepted:
            break
    train, coef, svals, _ = model.evaluate(params)
    check = RingTrial(args, 2*args.points+7, 2*args.quadrature+1, True)
    _, _, _, (a,b) = check.evaluate(params)
    residuals = [x[0] @ coef + x[1] for x in (a,b)]
    # Independently fit the inner and outer traces to report both outgoing
    # cross-wall residuals; do not refit the common coefficients for validation.
    inner_c = np.linalg.lstsq(a[0], -a[1], rcond=args.svd)[0]
    outer_c = np.linalg.lstsq(b[0], -b[1], rcond=args.svd)[0]
    def shell(r, c):
        return {"rms":rms(r), "max":float(np.max(abs(r))), "source_l2":float(np.linalg.norm(c))}
    result = {
        "status":"floating-point exploratory trial, no exact zero or CB verdict",
        "arguments":vars(args), "parameters":params.tolist(),
        "common_ring_strengths_real_imag":paired(coef), "singular_values":svals.tolist(),
        "training":shell(train,coef), "inner_validation":shell(residuals[0],coef),
        "outer_validation":shell(residuals[1],coef),
        "inner_only_fit":shell(a[0] @ inner_c+a[1],inner_c),
        "inner_only_on_outer":shell(b[0] @ inner_c+b[1],inner_c),
        "outer_only_fit":shell(b[0] @ outer_c+b[1],outer_c),
        "outer_only_on_inner":shell(a[0] @ outer_c+a[1],outer_c),
        "trajectory":trajectory
    }
    target.write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    print(target.name,"inner/outer maxima",[round(float(np.max(abs(x))),5) for x in residuals],
          "inner-only on outer",round(result["inner_only_on_outer"]["rms"],5),flush=True)


if __name__ == "__main__":
    par = argparse.ArgumentParser()
    for name, default in dict(degree=4, sources=28, points=45, quadrature=100, steps=48, seed=3).items():
        par.add_argument("--"+name,type=int,default=default)
    for name, default in dict(major=8.5,source_radius=1.35,variation=0.52,svd=5e-12,damping=0.035,
                             max_step=0.5,start_inner=0.0,start_outer=0.0).items():
        par.add_argument("--"+name.replace("_","-"),type=float,default=default)
    par.add_argument("--inner",type=float,nargs=2,default=[1.75,3.55])
    par.add_argument("--outer",type=float,nargs=2,default=[4.35,7.1])
    par.add_argument("--out",required=True)
    par.add_argument("--resume")
    args=par.parse_args()
    if not (0<args.source_radius<args.inner[0]<args.inner[1]<args.outer[0]<args.outer[1]<args.major):
        par.error("require nested radial bounds outside the source ring and clear of the axis")
    solve(args)
