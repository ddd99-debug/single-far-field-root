"""Exploratory floating-point test, never an exact certificate.

Dimensionless variables a=k*obstacle_radius, r=k*|x|, mu=d.dot(x)/|x|.
Incident coefficient is exactly one in the defining infinite series.
Finite expansions below are diagnostics only.
"""
import json
from pathlib import Path
import numpy as np
import scipy
from scipy.special import spherical_jn, spherical_yn, eval_legendre
from scipy.optimize import root

OUT = Path('logs/relay001/continuation_009/sphere_vortex_probe.json')

def field(a, r, mu, N):
    l = np.arange(N + 1)
    ha = spherical_jn(l, a) + 1j*spherical_yn(l, a)
    hr = spherical_jn(l, r) + 1j*spherical_yn(l, r)
    return np.exp(1j*r*mu) - np.sum((2*l+1)*1j**l*spherical_jn(l,a)/ha*hr*eval_legendre(l,mu))

def probe(a):
    N = int(np.ceil(a + 4*a**(1/3) + 25))
    rs = np.linspace(a+0.005, a+22, 260)
    ms = np.linspace(-0.999, 0.999, 360)
    l = np.arange(N+1)
    ha = spherical_jn(l,a) + 1j*spherical_yn(l,a)
    hr = spherical_jn(l[None,:],rs[:,None]) + 1j*spherical_yn(l[None,:],rs[:,None])
    coeff = (2*l+1)*1j**l*spherical_jn(l,a)/ha
    P = eval_legendre(l[:,None],ms[None,:])
    U = np.exp(1j*rs[:,None]*ms[None,:]) - (hr*coeff[None,:]) @ P
    phase = np.angle(U)
    wrap = lambda t: np.angle(np.exp(1j*t))
    circulation = (wrap(phase[1:,:-1]-phase[:-1,:-1])
                   +wrap(phase[1:,1:]-phase[1:,:-1])
                   +wrap(phase[:-1,1:]-phase[1:,1:])
                   +wrap(phase[:-1,:-1]-phase[:-1,1:]))
    inds = np.argwhere(np.abs(circulation)>np.pi)
    zeros = []
    for i,j in inds:
        def fun(q):
            if q[0] <= a or abs(q[1]) >= 1:
                return [100+abs(q[0]),100+abs(q[1])]
            val=field(a,q[0],q[1],N)
            return [float(val.real),float(val.imag)]
        sol=root(fun,[(rs[i]+rs[i+1])/2,(ms[j]+ms[j+1])/2],tol=1e-11)
        r,mu=map(float,sol.x)
        if not sol.success or r<=a+1e-4 or abs(mu)>=1:
            continue
        if any(np.linalg.norm(np.array([r,mu])-np.array(z['r_mu']))<1e-5 for z in zeros):
            continue
        vals = [field(a,r,mu,N+extra) for extra in (0,15,30)]
        delta=min(0.001,(r-a)/10,(1-abs(mu))/10)
        t=np.linspace(0,2*np.pi,513)
        circle=np.array([field(a,r+delta*np.cos(tt),mu+delta*np.sin(tt),N+30) for tt in t])
        wind=np.sum(np.angle(circle[1:]/circle[:-1]))/(2*np.pi)
        zeros.append({'r_mu':[r,mu], 'x_rho_z':[r*np.sqrt(1-mu*mu),r*mu],
                      'residuals_N_N15_N30':[abs(complex(v)) for v in vals],
                      'loop_delta':delta,'sampled_winding':float(wind),
                      'sampled_loop_min_modulus':float(np.min(abs(circle)))})
    return {'ka':a,'N':N,'grid_shape':[len(rs),len(ms)],'charged_grid_cells':len(inds),'zeros':zeros}

report={'status':'exploratory_float_not_certified','numpy':np.__version__,'scipy':scipy.__version__,
        'limitations':['No rigorous series-tail bounds.','No interval root certificate.','Finite grid cannot establish absence of zeros.'],
        'results':[]}
for a in (0.5,1.,2.,5.,10.,20.):
    result=probe(a)
    report['results'].append(result)
    print(json.dumps(result),flush=True)
    OUT.write_text(json.dumps(report,indent=2),encoding='utf-8')
