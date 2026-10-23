"""Refine the R54 floating-point phase diagnostic; still NOT certified."""
import json
from pathlib import Path
import numpy as np
from scipy.signal import resample
from scipy.optimize import minimize_scalar

BASE=Path(__file__).resolve().parent/"stage11r2b_r54_torus_probe"
rows=[]
for n in (96,144,192):
    data=np.load(BASE/f"probe_{n}.npz")
    theta=data["theta"]; q=data["q"]; coef=data["coef"]; st=data["stheta"]
    sr=6.5 if n==192 else 6.0
    rs=32+sr*np.cos(st); zs=sr*np.sin(st)
    cp=np.cos(2*np.pi*np.arange(1536)/1536)
    def actual_approx(t):
        rho=32+8*np.cos(t); z=8*np.sin(t)
        dd=np.sqrt(rho*rho+rs[:,None]**2-2*rho*rs[:,None]*cp+(z-zs[:,None])**2)
        dr=((rho-rs[:,None]*cp)*np.cos(t)+(z-zs[:,None])*np.sin(t))/dd
        norm=np.mean(np.exp(1j*dd)/(4*np.pi*dd)*(1j-1/dd)*dr,axis=1)
        return 1j*np.sin(t)*np.exp(8j*np.sin(t))+norm@coef
    qq=resample(q,65536)
    tq=theta[0]+2*np.pi*np.arange(len(qq))/len(qq)
    qp=np.fft.ifft(1j*np.fft.fftfreq(len(qq),1/len(qq))*np.fft.fft(qq))
    steps=np.angle(np.roll(qq,-1)/qq)
    raw=np.imag(np.conj(qq)*qp)
    phase=np.unwrap(np.angle(qq))
    inds=np.where((np.abs(q)<np.abs(np.roll(q,1)))&(np.abs(q)<np.abs(np.roll(q,-1))))[0]
    mins=[]
    for j in inds:
        dt=2*np.pi/len(q)
        sol=minimize_scalar(lambda t:abs(actual_approx(t))**2,
                            bounds=(theta[j]-dt,theta[j]+dt),method="bounded",
                            options={"xatol":1e-14})
        z=actual_approx(sol.x)
        mins.append({"theta":float(sol.x),"abs_q":float(abs(z)),
                     "q_real":float(z.real),"q_imag":float(z.imag)})
    # A fixed forward-theta phase rise is a barrier for the observed negative degree.
    t1=3.5; t2=3.7
    j1=int(np.round((t1-theta[0])*len(qq)/(2*np.pi)))
    j2=int(np.round((t2-theta[0])*len(qq)/(2*np.pi)))
    row={"source_count":n,"dense_points":len(qq),
         "dense_sample_winding":float(np.sum(steps)/(2*np.pi)),
         "dense_max_phase_step":float(np.max(np.abs(steps))),
         "dense_min_abs_q":float(np.min(np.abs(qq))),
         "dense_min_phase_derivative":float(np.min(np.imag(qp/qq))),
         "dense_max_phase_derivative":float(np.max(np.imag(qp/qq))),
         "dense_min_current":float(np.min(raw)),"dense_max_current":float(np.max(raw)),
         "phase_difference_3p5_to_3p7":float(phase[j2]-phase[j1]),
         "local_minima":mins,
         "status":"FLOATING_POINT_UNCERTIFIED_NO_ACTUAL_ZERO_OR_DEGREE_PROOF"}
    rows.append(row)
    print(json.dumps(row),flush=True)
(BASE/"refined.json").write_text(json.dumps(rows,indent=2)+"\n")
