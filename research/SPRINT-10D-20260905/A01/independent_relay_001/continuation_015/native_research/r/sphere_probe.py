"""Exploratory floating-point probe only; no interval certificate or proof.
Run with the already installed, user-authorized interpreter. No third-party modules.
Dimensionless a=kR, r=k|x|, mu=x.d/|x|; physical incidence has coefficient one.
"""
import cmath
import json
import math
from pathlib import Path


def spherical_j(z, nmax):
    top = nmax + 70
    seq = [0.0] * (top + 2)
    seq[top] = 1.0
    for n in range(top, 0, -1):
        seq[n - 1] = (2 * n + 1) * seq[n] / z - seq[n + 1]
        if abs(seq[n - 1]) > 1e180:
            for m in range(n - 1, top + 2):
                seq[m] *= 1e-180
    j0 = math.sin(z) / z
    j1 = math.sin(z) / z**2 - math.cos(z) / z
    scale = j0 / seq[0] if abs(j0) > abs(j1) else j1 / seq[1]
    return [v * scale for v in seq[:nmax + 1]]


def spherical_h(z, nmax):
    ans = [-1j * cmath.exp(1j * z) / z,
           -cmath.exp(1j * z) * (1 + 1j / z) / z]
    for n in range(1, nmax):
        ans.append((2*n + 1) * ans[-1] / z - ans[-2])
    return ans[:nmax + 1]


def legendre(mu, nmax):
    ans = [1.0, mu]
    for n in range(1, nmax):
        ans.append(((2*n+1)*mu*ans[-1] - n*ans[-2])/(n+1))
    return ans[:nmax + 1]


def coefficients(a, nmax):
    return [-(2*n+1) * (1j)**n * j/h for n, (j,h) in
            enumerate(zip(spherical_j(a,nmax), spherical_h(a,nmax)))]


def field(a, r, mu, nmax=None):
    nmax = nmax or int(a + 45)
    return cmath.exp(1j*r*mu) + sum(c*h*p for c,h,p in
            zip(coefficients(a,nmax), spherical_h(r,nmax),legendre(mu,nmax)))


def scan(a):
    nmax = int(a + 45)
    nr, nm = 110, 180
    rs = [a + 0.015 + (25.0 + a/2)*j/nr for j in range(nr+1)]
    mus = [-1 + 2*j/nm for j in range(nm+1)]
    ps = [legendre(mu,nmax) for mu in mus]
    cs = coefficients(a,nmax)
    grid = []
    for r in rs:
        hs = [c*h for c,h in zip(cs,spherical_h(r,nmax))]
        grid.append([cmath.exp(1j*r*mu) + sum(h*p for h,p in zip(hs,pp))
                     for mu,pp in zip(mus,ps)])
    candidates = []
    for i in range(nr):
        for j in range(nm):
            values = [grid[i][j],grid[i+1][j],grid[i+1][j+1],grid[i][j+1]]
            winding = sum(cmath.phase(values[(q+1)%4]/values[q]) for q in range(4))/(2*math.pi)
            if abs(winding) > 0.8:
                candidates.append({'r_box':[rs[i],rs[i+1]],'mu_box':[mus[j],mus[j+1]],'sample_winding':round(winding)})
    return {'a':a,'nmax':nmax,'r_range':[rs[0],rs[-1]],'grid':[nr,nm],
            'candidates':candidates,'boundary_error_probe':max(abs(field(a,a,mu,nmax)) for mu in mus[::9])}


if __name__ == '__main__':
    results=[]
    for a in [0.5,1,2,4,8,12,20,30]:
        result=scan(a)
        results.append(result)
        print(json.dumps(result),flush=True)
    Path('logs/relay001/continuation_015/sphere_probe.json').write_text(json.dumps({'status':'EXPLORATORY_FLOAT_ONLY','results':results},indent=2),encoding='utf-8')
