"""Axial pressure signs on actual spheroidal Dirichlet walls. Numerical screening only."""
import os
import sys
from pathlib import Path

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parent / "local-computational-libraries"))

import numpy as np
from numpy.polynomial.legendre import leggauss, legvander
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.special import spherical_jn, spherical_yn


def scan(a, b, extra=0):
    c2 = a*a-b*b
    count = max(34, int(2*max(a,b)+10)) + extra
    n = count + 22
    ell = np.arange(n)
    off = (ell+1)/np.sqrt((2*ell+1)*(2*ell+3))
    diagonal = ell*(ell+1) + c2*(off*off+np.r_[0.,off[:-1]**2])
    crossing = c2*off[:-2]*off[1:-1]
    modes = []
    for parity in (0,1):
        eig, v=eigh_tridiagonal(diagonal[parity::2],crossing[parity::2],lapack_driver="stev")
        for j in range(len(eig)):
            row=np.zeros(n)
            row[parity::2]=v[:,j]
            modes.append((eig[j],row))
    modes.sort(key=lambda z:z[0])
    lam=np.array([z[0] for z in modes[:count]])
    leg=np.array([z[1] for z in modes[:count]])*np.sqrt((2*ell+1)/2)
    # An outgoing radial function at a remote t is proportional to the
    # sum of spherical Hankel functions with these angular coefficients.
    weight = leg * (1j)**((ell+1)%4)
    t0=max(180.,2*n+40.)
    h0=spherical_jn(ell,t0)+1j*spherical_yn(ell,t0)
    hp0=spherical_jn(ell,t0,True)+1j*spherical_yn(ell,t0,True)
    log0=(weight@hp0)/(weight@h0)
    def rhs(t,L):
        return (lam-t*t-2*t*L)/(t*t-c2)-L*L
    sol=solve_ivp(rhs,(t0,a),log0,method="DOP853",rtol=2e-10,atol=5e-13,t_eval=[a])
    if not sol.success:
        raise ArithmeticError(sol.message)
    mu,wt=leggauss(n+40)
    h_inc=(leg@legvander(mu,n-1).T)@(wt*np.exp(1j*a*mu))
    nodes=np.cos(np.linspace(0,np.pi,1201))
    Y=leg@legvander(nodes,n-1).T
    slope=1j*nodes*np.exp(1j*a*nodes)-(h_inc*sol.y[:,-1])@Y
    v=np.imag(np.exp(-1j*a*nodes)*slope)
    gap=np.min(np.sqrt(b*b+(a*a-b*b)*nodes**2)-(2*np.pi+.02)*abs(nodes)-(np.pi+.01))
    return {"axial":a,"equatorial":b,"max":float(max(v)),"where":float(nodes[np.argmax(v)]),
            "min":float(min(v)),"axial_room_gap":float(gap),"edge_mode":float(np.max(abs(h_inc[-4:])))}


if __name__=="__main__":
    import json
    out=[scan(*map(float,line.split(","))) for line in sys.argv[1:]]
    print(json.dumps(out,indent=2))

