"""Bounded diagnostic, not a sign proof.

Question: does the complete model integral lose its sign where the local
deformation tensor is indefinite at the permitted delta/epsilon endpoint?
Use fixed Gauss quadrature only as evidence to guide an analytic argument.
"""
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import differential_evolution

z, wt = leggauss(384)
theta = z*np.pi/2
wt = wt*np.pi/2
c, y = np.cos(theta), np.sin(theta)
u = c*c
eps = .001
delta = eps*3/32
h = 1+89/24*u*u-81/40*u**3
hp = -y*(89/6*c**3-243/20*c**5)
p = 32/15*y*c**3*(27*u-20)
pp = 32/15*u*(162*u*u-215*u+60)
fh = 1+89/2*u-931/8*u*u+567/8*u**3
fp = -32*y*c*(8-56*u+63*u*u)
Hplus, Hminus = 1+eps*h, 1+delta*p
Xplus = np.array([-Hplus*c+eps*hp*y, Hplus*y+eps*hp*c])
Xminus = np.array([-Hminus*c+delta*pp*y, Hminus*y+delta*pp*c])
rhoplus, rhominus = 1+eps*fh, 1+delta*fp

def relative_gap(params):
    sig, ang = np.exp(params[0]), params[1]
    a = np.array([np.cos(ang),np.sin(ang)])
    an = -a[0]*c+a[1]*y
    xp, xm = a@Xplus, a@Xminus
    shift = 2*sig*max(xp.max(),xm.max())
    # Stable exact difference, retaining the full signed source factors.
    em = np.exp(2*sig*xm-shift)
    diff = em*(np.expm1(2*sig*(xp-xm))*rhoplus+rhoplus-rhominus)
    return float(wt@(an*c*c*diff)/(eps*sig))

def perturbation_ratio(params):
    sig, ang = np.exp(params[0]), params[1]
    a = np.array([np.cos(ang),np.sin(ang)])
    an = -a[0]*c+a[1]*y
    xp, xm = a@Xplus, a@Xminus
    shift = 2*sig*max(xp.max(),xm.max(),an.max())
    ec = np.exp(2*sig*an-shift)
    plus = ec*(np.expm1(2*sig*(xp-an))*rhoplus+eps*fh)
    minus = ec*(np.expm1(2*sig*(xm-an))*rhominus+delta*fp)
    den = wt@(an*c*c*plus)
    num = wt@(an*c*c*minus)
    return float(-num/den)

# Only forward directions whose illumination endpoints compete with the
# observed indefinite tensor sector; no all-angle sign certification.
sol = differential_evolution(relative_gap,
    bounds=[(np.log(.02),np.log(30)),(.1,np.pi/2)],
    seed=1729, popsize=12,maxiter=100,tol=1e-9,polish=True,workers=1)
out = {"scope":"exploratory only", "delta_over_epsilon":3/32,
       "minimum_scaled_gap_found":float(sol.fun),
       "sigma":float(np.exp(sol.x[0])),"angle":float(sol.x[1]),
       "success":bool(sol.success)}
print(json.dumps(out,indent=2))
sol2 = differential_evolution(perturbation_ratio,
    bounds=[(np.log(.001),np.log(100)),(-np.pi,np.pi)],
    seed=1730,popsize=18,maxiter=160,tol=1e-9,polish=True,workers=1)
print(json.dumps({"scope":"exploratory ratio only",
    "max_inner_change_over_outer_change":float(-sol2.fun),
    "sigma":float(np.exp(sol2.x[0])),"angle":float(sol2.x[1])},indent=2))
