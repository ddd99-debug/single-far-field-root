"""Outgoing circular-layer screen for two nested smooth tori at k=1.

Each field carries the prescribed incident exp(i z). All auxiliary ring
sources are strictly inside the inner material. The diagnostics are boundary
residuals on independent angular grids. They do not certify a zero wall.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "local-computational-libraries"))
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np
from scipy.optimize import least_squares


def trig_basis(theta, degree):
    columns = [np.ones_like(theta)]
    for j in range(1, degree + 1):
        columns.extend((np.cos(j * theta), np.sin(j * theta)))
    return np.column_stack(columns)


class Pair:
    def __init__(self, major, degree, count, rings, azimuth, offset=0.0):
        self.major = major
        self.theta = 2*np.pi*(np.arange(count) + offset)/count
        self.basis = trig_basis(self.theta, degree)
        self.width = self.basis.shape[1]
        positions = (np.arange(rings) + 0.27)*(2*np.pi/rings)
        self.ring_rho = major + 1.17*np.cos(positions)
        self.ring_z = 1.17*np.sin(positions)
        self.cos_phi = np.cos(2*np.pi*np.arange(azimuth)/azimuth)
        self.last = None

    def radial(self, coeff):
        # All real Fourier shapes obey strictly positive global clearance.
        inner_arg = self.basis @ coeff[:self.width]
        gap_arg = self.basis @ coeff[self.width:]
        inner_tanh, gap_tanh = np.tanh(inner_arg), np.tanh(gap_arg)
        inner, gap = 2.45 + .85*inner_tanh, 2.95 + 1.55*gap_tanh
        di = .85*(1-inner_tanh**2)[:, None]*self.basis
        dg = 1.55*(1-gap_tanh**2)[:, None]*self.basis
        jac = np.block([[di, np.zeros_like(di)], [di, dg]])
        return np.r_[inner, inner+gap], jac

    def system(self, coeff):
        radial, shape_jac = self.radial(coeff)
        ct = np.tile(np.cos(self.theta), 2)
        st = np.tile(np.sin(self.theta), 2)
        rho = self.major + radial*ct
        z = radial*st
        rr = self.ring_rho[None,:,None]
        dz = z[:,None,None] - self.ring_z[None,:,None]
        dr = rho[:,None,None] - rr
        dist = np.sqrt(dr**2 + dz**2 + 2*rho[:,None,None]*rr*(1-self.cos_phi))
        green = np.exp(1j*dist)/dist
        radial_dot = (rho[:,None,None]-rr*self.cos_phi)*ct[:,None,None] + dz*st[:,None,None]
        radial_green = green*(1j*dist-1)/dist**2*radial_dot
        return green.mean(axis=2), radial_green.mean(axis=2), np.exp(1j*z), st, shape_jac

    def evaluate(self, coeff):
        if self.last is not None and np.array_equal(self.last[0], coeff):
            return self.last[1:]
        mat, deriv, inc, st, sj = self.system(coeff)
        u,s,vh = np.linalg.svd(mat, full_matrices=False)
        keep = s > s[0]*1e-12
        u = u[:,keep]
        inv = (vh[keep,:].conj().T / s[keep]) @ u.conj().T
        strength = -inv @ inc
        residual = mat @ strength + inc
        local = ((deriv @ strength) + 1j*st*inc)[:,None] * sj
        jac = local - u @ (u.conj().T @ local)
        jac -= inv.conj().T @ (deriv.conj().T @ (residual[:,None]*sj))
        self.last = (coeff.copy(), residual, jac, strength, float(s[0]/s[-1]))
        return self.last[1:]

    def fun(self, coeff):
        r = self.evaluate(coeff)[0]
        return np.r_[r.real, r.imag]

    def jac(self, coeff):
        j = self.evaluate(coeff)[1]
        return np.vstack((j.real,j.imag))


def errors(model, coeff, strength):
    mat, _, inc, _, _ = model.system(coeff)
    val = np.abs(mat@strength+inc).reshape(2,-1)
    return {"rms":np.sqrt(np.mean(val**2,axis=1)).tolist(),
            "max":val.max(axis=1).tolist()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--major", type=float, required=True)
    ap.add_argument("--degree", type=int, default=3)
    ap.add_argument("--rings", type=int, default=18)
    ap.add_argument("--steps", type=int, default=32)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    if args.major <= 7.9:
        raise ValueError("the outer meridian must stay clear of the axis")
    model = Pair(args.major,args.degree, max(40,2*args.rings+2),args.rings,128)
    x = np.zeros(2*model.width)
    if args.seed:
        x += np.random.default_rng(args.seed).normal(0, .22, x.size)
    first = model.evaluate(x)
    h = 2e-6
    v = np.random.default_rng(192).normal(size=x.size)
    fd = (model.fun(x+h*v)-model.fun(x-h*v))/(2*h)
    check = float(np.linalg.norm(fd-model.jac(x)@v)/max(1,np.linalg.norm(fd)))
    res = least_squares(model.fun,x,jac=model.jac,max_nfev=args.steps,bounds=(-2.5,2.5),
                        ftol=5e-8,gtol=1e-7,xtol=1e-7)
    r,j,a,cond=model.evaluate(res.x)
    valid = Pair(args.major,args.degree,127,args.rings,384,.347)
    # A separate one-wall fit to the same final shape checks the source basis.
    A,_,p,_,_=model.system(res.x)
    n=len(model.theta)
    ai=np.linalg.lstsq(A[:n],-p[:n],rcond=1e-12)[0]
    rad,_=valid.radial(res.x);ri,ro=np.split(rad,2)
    result = dict(major=args.major,seed=args.seed,degree=args.degree,rings=args.rings,
                  calls=res.nfev,solver_status=int(res.status),fd_relative_error=check,
                  initial_rms=float(np.mean(np.abs(first[0])**2)**.5),
                  coefficients=res.x.tolist(),ring_strength_real=a.real.tolist(),
                  ring_strength_imag=a.imag.tolist(),condition=cond,
                  validated=errors(valid,res.x,a),fit_inner_only=errors(valid,res.x,ai),
                  radial_inner_range=[float(ri.min()),float(ri.max())],
                  radial_gap_range=[float((ro-ri).min()),float((ro-ri).max())],
                  ring_strength_l2=float(np.linalg.norm(a)))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(args.output.name,result["validated"],"single",result["fit_inner_only"]["rms"][0])
if __name__ == "__main__":
    main()
