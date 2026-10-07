"""Exploratory floating point test, not a certificate or counterpair."""
import json
import numpy as np
from scipy.special import spherical_jn, spherical_yn, eval_legendre
from scipy.optimize import root

def make_field(a, L=90):
    ls = np.arange(L + 1)
    ja = spherical_jn(ls, a)
    ha = ja + 1j*spherical_yn(ls, a)
    coeff = -(2*ls+1) * (1j**ls) * ja / ha
    def field(r, mu):
        hs = spherical_jn(ls,r)+1j*spherical_yn(ls,r)
        ps = eval_legendre(ls,mu)
        return np.exp(1j*r*mu)+np.sum(coeff*hs*ps)
    return field

results=[]
for a in [1., 3., 5., 10., 20.]:
    f=make_field(a,120 if a>10 else 90)
    found=[]
    def residual(x):
        r,mu=x
        if r <= 0 or abs(mu)>1.3: return [1e3,1e3]
        v=f(r,mu)
        return [v.real,v.imag]
    for r in np.linspace(a+.2,a+10,16):
        for mu in np.linspace(-.95,.95,20):
            sol=root(residual,[r,mu],tol=1e-10)
            rr,mm=sol.x
            if sol.success and rr>a+1e-4 and rr<a+40 and abs(mm)<.9999 and np.linalg.norm(sol.fun)<1e-8:
                if all(np.linalg.norm(sol.x-np.array(z[:2]))>1e-4 for z in found):
                    h=1e-5
                    dr=(f(rr+h,mm)-f(rr-h,mm))/(2*h)
                    dm=(f(rr,mm+h)-f(rr,mm-h))/(2*h)
                    det=dr.real*dm.imag-dr.imag*dm.real
                    found.append([float(rr),float(mm),float(abs(f(rr,mm))),float(det)])
    results.append({'a':a,'zeros_r_mu_residual_jacobian':found})
print(json.dumps({'status':'EXPLORATORY_FLOAT_ONLY','incident':'exp(i z), coefficient one','results':results},indent=2))
