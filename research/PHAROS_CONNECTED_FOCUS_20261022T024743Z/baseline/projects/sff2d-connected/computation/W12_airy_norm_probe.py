"""Exploratory evidence, not a proof.

Question: does C(p,w)=2p^2 J''+(10w tanh(2w)-1)pJ'+12w^2 J
have a negative minimum for 0<p<sqrt(3)*a1/2, w>=0?
J(p)=(8*pi)^(-1) int_R |Ai(exp(2*pi*i/3)*(x+i*p))|^(-2) dx.
Only this finite parameter probe is run; actual sources are not computed.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import airye, ai_zeros
from scipy.integrate import quad_vec
from scipy.optimize import minimize_scalar

rot = np.exp(2j*np.pi/3)
beta = -ai_zeros(1)[0][0]*np.sqrt(3)/2

def density(x, p):
    z = x+1j*p
    arg = rot*z
    ai, aip, _, _ = airye(arg)
    exponent = (4/3)*np.real(arg**1.5)
    if exponent < -720:
        return np.zeros(3)
    h = np.exp(exponent)/abs(ai)**2
    m = rot*aip/ai
    return np.array([h, 2*m.imag*h, 4*abs(m)**2*h])/(8*np.pi)

def moments(p):
    # x=-y^2 on the negative half; finite cutoff has exp(-2*p*y).
    y_max = max(20., 36./p)
    lit, e1 = quad_vec(lambda y: 2*y*density(-y*y,p), 0, y_max,
                       epsabs=1e-9, epsrel=3e-10)
    shadow, e2 = quad_vec(lambda x: density(x,p), 0, 24,
                          points=[-ai_zeros(1)[0][0]/2],
                          epsabs=1e-9, epsrel=3e-10)
    return lit+shadow, float(e1+e2)

rows=[]
for p in [0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.9, 1.1,
          1.3, 1.5, 1.7, 1.85, 1.95, float(beta-.025)]:
    vals, err=moments(p)
    j,j1,j2=vals
    q=p*j1/j
    s=p*p*j2/j
    f=lambda w: 2*s+(10*w*np.tanh(2*w)-1)*q+12*w*w
    opt=minimize_scalar(f,bounds=(0, max(2.,-q)), method='bounded')
    candidates=[(0.,f(0.)),(float(opt.x),float(opt.fun))]
    wm,cm=min(candidates,key=lambda x:x[1])
    row={'p':p,'J':float(j),'J1':float(j1),'J2':float(j2),
         'q':float(q),'s':float(s),'min_C_over_J':cm,'w_at_min':wm,
         'scaled_J':float(4*p**3*j),'quad_error_est':err}
    rows.append(row)
    print(json.dumps(row), flush=True)

with Path(__file__).with_suffix('.json').open('w') as out:
    json.dump({'status':'uncertified exploratory quadrature','beta':float(beta),
               'rows':rows},out,indent=2)
