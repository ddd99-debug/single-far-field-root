"""Exploratory finite projections of the ACTUAL pure-plane trace derivative.

Not a certificate, no interval arithmetic, no claim about an exact infinite
inverse, Newton convergence, or obstacle equality. Uses installed numpy/scipy.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import spherical_jn, spherical_yn, eval_legendre
from numpy.polynomial.legendre import leggauss

P = (-15 + np.sqrt(160 * np.pi**2 - 375)) / 4
a = -np.pi + np.sqrt(np.pi**2 + P)
b = a + 2 * np.pi
rho = a / b
Q = 320
mu, weights = leggauss(Q)
weights = weights / 2
Lmax = 90
ells = np.arange(Lmax + 1)
basis = np.array([np.sqrt(2*l+1) * eval_legendre(l, mu) for l in ells]).T
ha = spherical_jn(ells,a) + 1j*spherical_yn(ells,a)
hb = spherical_jn(ells,b) + 1j*spherical_yn(ells,b)
hbp = spherical_jn(ells,b,True) + 1j*spherical_yn(ells,b,True)
p = hb/ha
plane = (1j)**ells * np.sqrt(2*ells+1)
scatter = -plane*spherical_jn(ells,a)/ha
u_coeff = plane*spherical_jn(ells,b) + scatter*hb
ga_coeff = -1j*plane/(a*a*ha)
gb_coeff = plane*spherical_jn(ells,b,True) + scatter*hbp
ga = basis @ ga_coeff
gb = basis @ gb_coeff
weighted_project = basis.T*weights
rows=[]
for N in [8,14,20,26]:
    hin = basis[:,:N+1]
    inner_product = weighted_project @ (ga[:,None]*hin)
    inner = -p[:,None]*inner_product
    outer = weighted_project @ (gb[:,None]*hin)
    C = np.concatenate([inner,outer],axis=1)
    low=C[:N+1]
    matrix=np.concatenate([low.real,low.imag],axis=0)
    target=-np.concatenate([u_coeff[:N+1].real,u_coeff[:N+1].imag])
    scales=np.linalg.norm(matrix,axis=0)
    normalized=matrix/scales
    y,residuals,rank,svals=np.linalg.lstsq(normalized,target,rcond=1e-13)
    correction=y/scales
    residual=u_coeff+C@correction
    # All numbers below are floating-point diagnostics, especially high-degree
    # quadrature leakage amplified by very large recovered coefficients.
    rows.append({
      'N':N,'reported_rank':int(rank),'matrix_dimension':2*(N+1),
      'scaled_min_singular_value':float(svals[-1]),
      'projected_residual_l2':float(np.linalg.norm(residual[:N+1])),
      'retained_high_mode_residual_l2':float(np.linalg.norm(residual[N+1:])),
      'inner_velocity_l2':float(np.linalg.norm(correction[:N+1])),
      'outer_velocity_l2':float(np.linalg.norm(correction[N+1:])),
      'inner_velocity_min_sample':float(np.min(hin@correction[:N+1])),
      'inner_velocity_max_sample':float(np.max(hin@correction[:N+1])),
    })
result={
 'status':'FLOATING_POINT_DIAGNOSTIC_NOT_A_PROOF',
 'physical_incidence':'exp(i r mu), coefficient one, k normalized to 1',
 'geometry':{'a':float(a),'b':float(b)},
 'derivative':'DR(h_a,h_b)=-P_(a,b)(g_a h_a)+g_b h_b',
 'projection':{'gauss_nodes':Q,'retained_field_degrees':Lmax,'lstsq_rcond':1e-13},
 'initial_trace_l2_retained':float(np.linalg.norm(u_coeff)),
 'initial_degree_one_abs':float(abs(u_coeff[1])),
 'exact_degree_one_formula':float(np.sqrt(3)*(b-a)/(b*b*np.sqrt(1+a*a))),
 'runs':rows,
 'limitations':['No certified infinite tail bound or interval rounding.',
  'Large velocities amplify quadrature errors; high-mode residual is not a lower-bound certificate.',
  'A Newton direction is not an admissible finite displacement.',
  'No data equality or convergence is inferred.']}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
