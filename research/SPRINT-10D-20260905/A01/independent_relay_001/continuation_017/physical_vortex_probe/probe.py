"""Exploratory floating-point sphere probe; not an existence certificate.

Exact mathematical field: coefficient-one exp(i r mu) scattered by radius a
sound-soft ball, k=1. The series is truncated and double arithmetic is used.
No finite-source surrogate, no boundary fit, no claim of an extra zero wall.
"""
import cmath
import json
import math
from pathlib import Path


def spherical_j(ell, x):
    first = 1.0
    for q in range(ell):
        first *= x / (2*q + 3)
    acc = term = first
    for n in range(250):
        term *= -x*x / (2*(n+1)*(2*ell+2*n+3))
        acc += term
        if abs(term) < 1e-17 * max(abs(acc), 1e-300):
            break
    return acc


def hankel(x, order):
    ee = cmath.exp(1j*x)
    h = [-1j*ee/x, -ee*(1+1j/x)/x]
    for ell in range(1, order):
        h.append((2*ell+1)*h[-1]/x-h[-2])
    return h


def coefficients(a, order):
    h = hankel(a, order)
    return [(2*l+1)*(1j**l)*spherical_j(l, a)/h[l]
            for l in range(order+1)]


def field(r, mu, co):
    order = len(co)-1
    h = hankel(r, order)
    p, pp = [1.0, mu], [0.0, 1.0]
    for ell in range(1, order):
        p.append(((2*ell+1)*mu*p[-1]-ell*p[-2])/(ell+1))
        pp.append(((2*ell+1)*(p[-2]+mu*pp[-1])-ell*pp[-2])/(ell+1))
    wave = cmath.exp(1j*r*mu)
    u, ur, um = wave, 1j*mu*wave, 1j*r*wave
    for ell, c in enumerate(co):
        hp = (1j-1/r)*h[0] if ell == 0 else h[ell-1]-(ell+1)*h[ell]/r
        u -= c*h[ell]*p[ell]
        ur -= c*hp*p[ell]
        um -= c*h[ell]*pp[ell]
    return u, ur, um


def root(a, r, mu, co):
    for _ in range(45):
        u, ur, um = field(r, mu, co)
        det = ur.real*um.imag-um.real*ur.imag
        if abs(det) < 1e-11:
            return None
        dr = (-u.real*um.imag+um.real*u.imag)/det
        dm = (-ur.real*u.imag+u.real*ur.imag)/det
        scale = max(1.0, abs(dr)/1.0, abs(dm)/0.12)
        r += dr/scale
        mu += dm/scale
        if r <= a+0.02 or r > 60 or abs(mu) >= 0.99999:
            return None
        if abs(u) < 2e-11 and max(abs(dr), abs(dm)) < 1e-9:
            return r, mu, det
    return None


def main():
    records = []
    for a in [1.0, 2.0, 3.0, 5.0, 8.0]:
        co = coefficients(a, 64)
        seen = []
        for ir in range(1, 18):
            for im in range(1, 20):
                sol = root(a, a+0.4*ir, -1+0.1*im, co)
                if sol is None or any(abs(sol[0]-s[0])+abs(sol[1]-s[1]) < 1e-5 for s in seen):
                    continue
                seen.append(sol)
        tests = []
        for r, mu, det in seen:
            u64 = field(r, mu, co)[0]
            u96 = field(r, mu, coefficients(a, 96))[0]
            tests.append(dict(r=r, mu=mu, cylindrical_radius=r*math.sqrt(1-mu*mu),
                              z=r*mu, jacobian_det=det, residual64=abs(u64),
                              residual96=abs(u96), cutoff_difference=abs(u96-u64)))
        row = dict(a=a, roots=tests, grid_initializations=17*19)
        records.append(row)
        print(json.dumps(row), flush=True)
    result = dict(status="HEURISTIC_ONLY_NOT_CERTIFIED", incidence="exp(i z), coefficient one",
                  obstacle="ball of radius a, k=1", source="exact partial-wave series truncated in floating point",
                  conclusion="candidate vortex rings only; no additional boundary or counterpair", records=records)
    Path(__file__).with_name('OUTPUT.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
