"""Test the proposed scattered-field modulus bound on genuine plane-wave balls.

Floating-point exploration, not a rigorous enclosure. No boundary fit or source surrogate.
The imported formula is the exact physical partial-wave series, evaluated at finite cutoff.
"""
import cmath
import importlib.util
import json
from pathlib import Path

base = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('sphere_formula', base/'physical_vortex_probe'/'probe.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
records = []
for a in (1.0, 2.0, 3.0, 5.0, 8.0):
    co = mod.coefficients(a, 64)
    best = (-1.0, None, None)
    for i in range(1, 61):
        r = a+0.05*i
        for j in range(121):
            mu = -1+j/60
            scat = mod.field(r, mu, co)[0]-cmath.exp(1j*r*mu)
            if abs(scat)>best[0]:
                best = (abs(scat), r, mu)
    amplitude, r, mu = best
    c96 = mod.coefficients(a, 96)
    scat64 = mod.field(r, mu, co)[0]-cmath.exp(1j*r*mu)
    scat96 = mod.field(r, mu, c96)[0]-cmath.exp(1j*r*mu)
    row = dict(a=a, r=r, mu=mu, modulus64=abs(scat64), modulus96=abs(scat96),
               cutoff_difference=abs(scat64-scat96),
               boundary_residual=abs(mod.field(a,mu,co)[0]))
    records.append(row)
    print(json.dumps(row), flush=True)
result = dict(status='HEURISTIC_ONLY_NOT_CERTIFIED', k=1, incidence='exp(i z), coefficient one',
              tested_hypothesis='|scattered field| <= 1 everywhere outside a sound-soft obstacle',
              method='Exact ball partial-wave formula, finite cutoffs 64 and 96, double arithmetic',
              records=records)
Path(__file__).with_name('OUTPUT.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
