"""R54 exploratory original-plane torus probe. NOT a proof/certificate.

All source rings lie strictly inside the physical torus. Their exact ring
potentials are outgoing Helmholtz solutions on its complete exterior.
Periodic quadrature is only a numerical approximation of those potentials.
Coefficients solve the original Dirichlet trace -exp(i z), not free data.
No coefficient vector is treated as an exact physical source.
"""
import json
import time
from pathlib import Path
import numpy as np
from scipy.special import j0
from numpy.polynomial.legendre import leggauss

OUT = Path(__file__).resolve().parent / "stage11r2b_r54_torus_probe"
OUT.mkdir(exist_ok=True)

def kernel(theta, stheta, sr, nphi):
    rho = 32.0 + 8.0*np.cos(theta)
    z = 8.0*np.sin(theta)
    rhos = 32.0 + sr*np.cos(stheta)
    zs = sr*np.sin(stheta)
    cp = np.cos(2*np.pi*np.arange(nphi)/nphi)
    vals, ders = [], []
    for lo in range(0, len(theta), 12):
        sl = slice(lo, lo+12)
        rr = rho[sl, None, None]
        zz = z[sl, None, None]-zs[None, :, None]
        dd = np.sqrt(rr**2+rhos[None,:,None]**2
                     -2*rr*rhos[None,:,None]*cp[None,None,:]+zz**2)
        g = np.exp(1j*dd)/(4*np.pi*dd)
        dr = ((rr-rhos[None,:,None]*cp[None,None,:])
              *np.cos(theta[sl,None,None])
              +zz*np.sin(theta[sl,None,None]))/dd
        vals.append(np.mean(g, axis=2))
        ders.append(np.mean(g*(1j-1/dd)*dr, axis=2))
    return np.concatenate(vals), np.concatenate(ders)

results=[]
for n, sr, nphi in [(96,6.0,512),(144,6.0,768),(192,6.5,768)]:
    start=time.time()
    stheta=2*np.pi*np.arange(n)/n
    theta=2*np.pi*(np.arange(2*n)+0.25)/(2*n)
    mat,_=kernel(theta,stheta,sr,nphi)
    rhs=-np.exp(8j*np.sin(theta))
    coef,_,rank,sv=np.linalg.lstsq(mat,rhs,rcond=1e-13)
    te=2*np.pi*(np.arange(1024)+0.131)/1024
    me,md=kernel(te,stheta,sr,nphi)
    trace=np.exp(8j*np.sin(te))+me@coef
    q=1j*np.sin(te)*np.exp(8j*np.sin(te))+md@coef
    freq=np.fft.fftfreq(len(te),1/len(te))
    qp=np.fft.ifft(1j*freq*np.fft.fft(q))
    phase_step=np.angle(np.roll(q,-1)/q)
    winding=float(np.sum(phase_step)/(2*np.pi))
    alpha=np.imag(qp/q)
    mu,weights=leggauss(256)
    rhos=32.0+sr*np.cos(stheta)
    zs=sr*np.sin(stheta)
    far=(j0(np.sqrt(1-mu[:,None]**2)*rhos[None,:])
         *np.exp(-1j*mu[:,None]*zs[None,:]))@coef
    forward=np.exp(-1j*zs)@coef
    far_l2=float(2*np.pi*np.sum(weights*np.abs(far)**2))
    optical=float(forward.imag-far_l2/(16*np.pi**2))
    result={"source_count":n,"source_minor_radius":sr,
       "azimuth_quadrature":nphi,"collocation_count":2*n,
       "rank":int(rank),"singular_max":float(sv[0]),
       "singular_min":float(sv[-1]),"coefficient_l2":float(np.linalg.norm(coef)),
       "off_grid_trace_max":float(np.max(np.abs(trace))),
       "sample_min_abs_q":float(np.min(np.abs(q))),
       "sample_max_abs_q":float(np.max(np.abs(q))),
       "sample_argmin_theta":float(te[np.argmin(np.abs(q))]),
       "sample_winding":winding,"max_neighbor_phase_step":float(np.max(np.abs(phase_step))),
       "sample_min_phase_derivative":float(np.min(alpha)),
       "sample_max_phase_derivative":float(np.max(alpha)),
       "optical_defect":optical,"far_l2_squared":far_l2,
       "forward_real":float(forward.real),"forward_imag":float(forward.imag),
       "elapsed_seconds":time.time()-start,
       "status":"EXPLORATORY_FLOATING_POINT_NOT_CERTIFIED"}
    np.savez(OUT/f"probe_{n}.npz",theta=te,q=q,qp=qp,trace=trace,
             coef=coef,stheta=stheta,mu=mu,far=far)
    results.append(result)
    (OUT/"results.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(result),flush=True)
