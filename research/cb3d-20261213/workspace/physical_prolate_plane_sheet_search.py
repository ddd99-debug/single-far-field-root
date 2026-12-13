"""Axisymmetric fixed unit plane on a sound-soft prolate spheroid, in units k=1."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "local-computational-libraries"))
import numpy as np
import contourpy
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.special import spherical_jn, spherical_yn
from numpy.polynomial.legendre import legvander


def modes(c, count, pad):
    # Orthonormal Legendre basis, Jacobi matrix for multiplication by eta.
    length = count + pad
    l = np.arange(length)
    off = (l + 1) / np.sqrt((2*l + 1)*(2*l + 3))
    diag = l*(l+1) + c*c*(off*off + np.r_[0., off[:-1]**2])
    off2 = c*c*off[:-2]*off[1:-1]
    pairs = []
    for parity in (0, 1):
        lam, basis = eigh_tridiagonal(diag[parity::2], off2[parity::2], lapack_driver="stev")
        for index in range(len(lam)):
            coeff = np.zeros(length)
            coeff[parity::2] = basis[:, index]
            pairs.append((lam[index], coeff))
    pairs.sort(key=lambda row: row[0])
    values = np.array([row[0] for row in pairs[:count]])
    ordinary = np.array([row[1]*np.sqrt((2*l+1)/2.) for row in pairs[:count]])
    return values, ordinary


def columns(c, a, tmin, tmax, count, pad, eta, steps, tol):
    lam, leg = modes(c, count, pad)
    degrees = np.arange(leg.shape[1])
    tstart = max(100., 2*len(degrees)+30., tmax+20.)
    weights = leg * (1j)**((degrees+1) % 4)
    weights /= leg.sum(axis=1)[:, None]
    h = spherical_jn(degrees, tstart) + 1j*spherical_yn(degrees, tstart)
    hp = spherical_jn(degrees, tstart, derivative=True) + 1j*spherical_yn(degrees, tstart, derivative=True)
    initial = np.r_[weights @ h, weights @ hp]

    def rhs(t, y):
        u, v = y[:count], y[count:]
        return np.r_[v, ((lam-t*t)*u-2*t*v)/(t*t-c*c)]

    run = solve_ivp(rhs, (tstart, a), initial, t_eval=[a], method="DOP853", rtol=tol, atol=tol*1e-3)
    if not run.success:
        raise RuntimeError(run.message)
    ha, hpa = np.split(run.y[:, -1], 2)
    south = leg @ ((-1.)**degrees)
    slope = 2*south / ((a*a-c*c)*ha)
    # Independent wall flux via Gauss quadrature of the incident plane and outgoing H'.
    nodes, quad = np.polynomial.legendre.leggauss(len(degrees)+48)
    proj = (leg @ legvander(nodes, len(degrees)-1).T) * quad
    plane = np.exp(1j*a*nodes)
    other = proj @ (1j*nodes*plane) - (proj @ plane)*hpa/ha
    flux_error = float(np.max(abs(other-slope)) / max(1., np.max(abs(slope))))
    wronskian = (a*a-c*c)*np.imag(np.conj(ha)*hpa)
    propagating = np.abs(ha) < 10/max(a, 1.)
    wronskian_error = float(np.max(abs(wronskian[propagating]-1))) if propagating.any() else None

    def wall_solution(target):
        # Integrate real normalized standing solutions; every mode vanishes at the same wall.
        grid = np.linspace(a, target, steps)
        run = solve_ivp(rhs, (a, target), np.r_[np.zeros(count), np.ones(count)], t_eval=grid,
                        method="DOP853", rtol=tol, atol=tol*1e-3)
        if not run.success:
            raise RuntimeError(run.message)
        divided = np.ones((steps, count))
        divided[1:] = run.y[:count, 1:].T/(grid[1:]-a)[:, None]
        return grid, divided * slope[None, :]

    sph = leg @ legvander(eta, len(degrees)-1).T
    output = []
    for target in (tmin, tmax):
        grid, coeff = wall_solution(target)
        field = coeff @ sph
        # This diagnostics includes absolute cancellation, not just modal tail.
        term_bound = np.abs(coeff) @ np.max(abs(sph), axis=1)
        tail_bound = np.abs(coeff[:, -6:]) @ np.max(abs(sph[-6:]), axis=1)
        scale = np.maximum(1e-30, np.max(abs(field), axis=1))
        output.append((grid, field, tail_bound/scale, term_bound/scale))
    return output, flux_error, wronskian_error


def sheet_test(grid, values, eta, phases, a, cutoff):
    # Keep a connected interval from the wall on which the spectral diagnostics pass.
    rad, wave = grid[:cutoff], values[:cutoff]
    if len(rad) < 5:
        return [], 0.
    if rad[0] > rad[-1]:
        rad, wave = rad[::-1], wave[::-1]
    hits, closest = [], 0.
    for index in range(phases):
        alpha = np.pi*index/phases
        value = np.ascontiguousarray((wave*np.exp(-1j*alpha)).real)
        value /= np.maximum(1e-40, np.max(abs(value), axis=1))[:, None]
        contours = contourpy.contour_generator(x=eta, y=rad, z=value, name="serial")
        for seg in contours.lines(0.):
            if len(seg) < 3:
                continue
            ends = seg[[0, -1]]
            if np.any(ends[:, 1] <= rad[0]+1e-9) or np.any(ends[:, 1] >= rad[-1]-1e-9):
                continue
            if abs(ends[0, 0]) < 1-1e-9 or abs(ends[1, 0]) < 1-1e-9:
                continue
            closest = max(closest, float(np.ptp(seg[:, 0])))
            if min(ends[:, 0]) < -1+1e-9 and max(ends[:, 0]) > 1-1e-9:
                cross = np.array([np.interp(s, rad, ((wave*np.exp(-1j*alpha)).imag)[:, int(np.argmin(abs(eta-e)))]) for e, s in seg])
                hits.append({"phase":float(alpha), "ends":ends.tolist(),"radial":[float(min(seg[:,1])),float(max(seg[:,1]))],
                             "other_quadrature_range": [float(min(cross)),float(max(cross))]})
    return hits, closest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", required=True, help="focal distance and semimajor axis pairs c/a, comma separated")
    ap.add_argument("--folder", required=True)
    ap.add_argument("--count",type=int,default=52)
    ap.add_argument("--angular",type=int,default=181)
    ap.add_argument("--steps",type=int,default=151)
    ap.add_argument("--phases",type=int,default=91)
    ap.add_argument("--tol",type=float,default=3e-11)
    args = ap.parse_args()
    folder = ROOT / args.folder
    folder.mkdir(exist_ok=True)
    eta = -np.cos(np.linspace(0,np.pi,args.angular))
    for pair in args.pairs.split(","):
        c, a = map(float,pair.split("/"))
        assert 0 < c < a
        low = c + (a-c)*0.085
        high = a + max(8.,0.65*a)
        start = time.monotonic()
        count = max(args.count, int(np.ceil(a))+29)
        rows, flux, wr = columns(c,a,low,high,count,24,eta,args.steps,args.tol)
        results = []
        for grid, field, tail, cancel in rows:
            bad = np.flatnonzero((tail>3e-7)|(cancel>1e7)|~np.isfinite(tail+cancel))
            cutoff = int(bad[0]) if bad.size else len(grid)
            hits, closest = sheet_test(grid, field, eta,args.phases,a,cutoff)
            results.append({"range": [float(grid[0]), float(grid[max(0,cutoff-1)])], "rows": cutoff,
                            "max_tail": float(tail[:max(1,cutoff)].max()), "max_cancellation": float(cancel[:max(1,cutoff)].max()),
                            "span":closest, "hits":hits})
        record = dict(c=c,a=a,physical_plane="exp(i z), k=1",count=count,angular=args.angular,rows=args.steps,
                      phases=args.phases,rtol=args.tol,wall_flux_error=flux,wall_wronskian_error=wr,
                      sides=results,seconds=time.monotonic()-start)
        file = folder / f"c{c:g}-a{a:g}-m{count}-p{args.phases}.json"
        file.write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
        print(pair,"flux",flux,"range/count",[(r["range"],len(r["hits"])) for r in results],flush=True)


if __name__ == "__main__":
    main()

