"""New full-angle high-frequency search. All outputs are float diagnostics."""
from pathlib import Path
import math
import json
import time
import numpy as np

OUT = Path(__file__).resolve().parent


def coefficients(a):
    nmax = math.ceil(a + 12*a**(1/3) + 70)
    s0, s1 = 1+0j, 1/a-1j
    c = [1+0j, 3j/s1]
    for n in range(1, nmax):
        s0, s1 = s1, (2*n+1)*s1/a-s0
        c.append((2*n+3)*(1j**(n+1))/s1)
    return np.asarray(c, dtype=np.complex128)


def main():
    started=time.time()
    angles=np.linspace(0,math.pi,1601)
    mus=np.cos(angles)
    radii=100.125+0.5*np.arange(1001)
    previous=None
    minima=[]
    candidates=[]
    noise_cells=0
    smallest_real=math.inf
    for ia,a in enumerate(radii):
        c=coefficients(float(a))
        g=np.polynomial.legendre.legval(mus,c)
        # This phase change is nonzero and removes the elementary incident phase.
        h=g*np.exp(-1j*a*(1+mus))/a
        j=int(np.argmin(np.abs(g)))
        minima.append({"a":float(a),"theta":float(angles[j]),"mu":float(mus[j]),
                       "G_abs":float(abs(g[j])),"G_re":float(g[j].real),"G_im":float(g[j].imag)})
        smallest_real=min(smallest_real,float(np.min(h.real)))
        if previous is not None:
            oldg,oldh=previous
            # Corner winding is only a candidate detector, with no boundary enclosure.
            v=[oldh[:-1],h[:-1],h[1:],oldh[1:]]
            winding=sum(np.angle(v[(k+1)%4]/v[k]) for k in range(4))/(2*math.pi)
            minimum=np.minimum.reduce([np.abs(oldg[:-1]),np.abs(g[:-1]),np.abs(g[1:]),np.abs(oldg[1:])])
            for j in np.nonzero(np.abs(winding)>.5)[0]:
                item={"a_interval":[float(a-.5),float(a)],
                      "theta_interval":[float(angles[j]),float(angles[j+1])],
                      "mu_interval":[float(mus[j+1]),float(mus[j])],
                      "sampled_winding":float(winding[j]),"minimum_corner_G_abs":float(minimum[j]),
                      "near_float_noise":bool(minimum[j]<1e-7)}
                candidates.append(item)
                if item["near_float_noise"]:noise_cells+=1
        previous=(g,h)
        if ia%100==0:
            print(json.dumps({"progress_a":float(a),"seconds":time.time()-started,
                              "candidate_cells":len(candidates),"current_minimum":minima[-1]}),flush=True)
    ans={"status":"FLOAT_DIAGNOSTIC_ONLY; no root or zero-exclusion certificate",
         "input":"coefficient-one exp(i k x dot d), dimensionless a=kR",
         "series":"G=a exp(i a) (g_R/k)=sum (2l+1)i^l P_l(mu)/(h_l(a)/h_0(a))",
         "parameters":{"a_first":100.125,"a_last":600.125,"a_step":.5,
                       "theta_first":0,"theta_last":math.pi,"theta_subdivisions":1600},
         "new_coverage":"Full angles in the high-frequency band; old high-frequency scan only theta<=30/a.",
         "evaluations":len(radii)*len(angles),"candidate_cells":candidates,"near_noise_candidate_cells":noise_cells,
         "minima":minima,"smallest_phase_rotated_real_part":smallest_real,"seconds":time.time()-started}
    (OUT/"new_region_scan.json").write_text(json.dumps(ans,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"done":True,"evaluations":ans["evaluations"],"candidate_cells":len(candidates),
                      "near_noise_candidate_cells":noise_cells,"minimum":min(minima,key=lambda x:x["G_abs"]),
                      "seconds":ans["seconds"]}),flush=True)


if __name__=="__main__":
    main()
