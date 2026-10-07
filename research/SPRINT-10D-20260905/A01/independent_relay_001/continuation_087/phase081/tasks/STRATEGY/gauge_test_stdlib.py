"""Exact Laurent/trigonometric algebra using only Python's standard library.

This checks the explicitly derived auxiliary radial mode, not physical matching.
Coefficients are integers. Keys are (power of k, power of r, sin-or-cos).
"""
import json

def add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, 0) + value
    return {key: value for key, value in out.items() if value}

def shift(poly, dk=0, dr=0, c=1):
    return {(a+dk, b+dr, trig): c*v for (a,b,trig),v in poly.items()}

def derivative(poly):
    terms = []
    for (a,b,trig),v in poly.items():
        terms.append({(a,b-1,trig): b*v})
        terms.append({(a+1,b,'cos' if trig=='sin' else 'sin'): v if trig=='sin' else -v})
    return add(*terms)

f = {(0,-3,'sin'):1, (1,-2,'cos'):-1}
fp = derivative(f)
fpp = derivative(fp)
radial_residual = add(fpp, shift(fp, dr=-1,c=4), shift(f,dk=2))
# (D-ik)^2+2ik(D-ik)-(D^2+k^2): compare exact coefficients.
gauge_residual = {'D2':1-1, 'ikD':-2+2, 'k2':-1+2-1}
assert radial_residual == {}
assert all(v == 0 for v in gauge_residual.values())
print(json.dumps({
    'arithmetic':'integer Laurent-polynomial algebra, no external packages',
    'radial_l1_helmholtz_residual':radial_residual,
    'gauge_conjugacy_coefficient_residual':gauge_residual,
    'root_brackets_analytic':['(pi, 3pi/2): signs +pi, -1','(2pi, 5pi/2): signs -2pi, +1'],
    'classification':'exact auxiliary algebra only; no physical same-data claim',
}, indent=2))
