"""UNVALIDATED hostile derivative test at the SAME nonspherical endpoint.
Real radial controls T_n(mu), complete-field trial solves with explicit wall defects.
Finite multipole matrices are diagnostics, not a proof of infinite-frequency growth.
"""
from pathlib import Path
import math,cmath,json,time
OUT=Path(__file__).resolve().parent;A2=OUT.parent/'A2'
ns={'__file__':str(A2/'solver_core.py')};exec(compile((A2/'solver_core.py').read_text(),str(A2/'solver_core.py'),'exec'),ns)
leg,gauss,jn,hankels,factor,rhs_solve=[ns[x] for x in ['leg','gauss','jn','hankels','factor','rhs_solve']]
beta=json.loads((A2/'CURRENT_00.json').read_text())['plus']['control']
def bern(mu,j):return math.comb(8,j)*((1+mu)/2)**j*((1-mu)/2)**(8-j)
def radius(mu):return 6+sum(b*bern(mu,j) for j,b in enumerate(beta))
L=112;Q=360
x,w=gauss(Q);pp=[leg(t,L) for t in x];rr=[radius(t) for t in x];ha=hankels(6,L);hr=[hankels(r,L) for r in rr]
mat=[[math.sqrt(wi)*p[n]*h[n]/ha[n] for n in range(L+1)] for wi,p,h in zip(w,pp,hr)]
print('factor',flush=True);qr=factor(mat)
co=rhs_solve(qr,[-math.sqrt(wi)*cmath.exp(1j*r*t) for wi,r,t in zip(w,rr,x)])
dr=[];drr=[];ur=[];urr=[]
for r,t,p,h in zip(rr,x,pp,hr):
 dh=[(1j-1/r)*h[0]]+[h[n-1]-(n+1)/r*h[n] for n in range(1,L+1)]
 ddh=[(n*(n+1)/r**2-1)*h[n]-2/r*dh[n] for n in range(L+1)]
 dr.append(dh);drr.append(ddh)
 ur.append(1j*t*cmath.exp(1j*r*t)+sum(c*dh[n]/ha[n]*p[n] for n,c in enumerate(co)))
 urr.append(-t*t*cmath.exp(1j*r*t)+sum(c*ddh[n]/ha[n]*p[n] for n,c in enumerate(co)))
def norm(v):return math.sqrt(2*math.pi*sum(wi*abs(vi)**2 for wi,vi in zip(w,v)))
def far(c):return [4*math.pi*sum(cn*p[n]*(-1j)**(n+1)/ha[n] for n,cn in enumerate(c)) for p in pp]
records=[]
for degree in [0,2,4,8,16,24,32,48]:
 eta=[math.cos(degree*math.acos(t)) for t in x]
 wc=rhs_solve(qr,[-math.sqrt(wi)*e*u for wi,e,u in zip(w,eta,ur)])
 wr=[sum(c*dh[n]/ha[n]*p[n] for n,c in enumerate(wc)) for dh,p in zip(dr,pp)]
 zc=rhs_solve(qr,[-math.sqrt(wi)*(2*e*v+e*e*u2) for wi,e,v,u2 in zip(w,eta,wr,urr)])
 # Source residuals on an independent dense meridian, including both poles.
 ew=ez=0.
 for i in range(769):
  t=-1+2*i/768;r=radius(t);p=leg(t,L);hh=hankels(r,L);e=math.cos(degree*math.acos(t))
  dh=[(1j-1/r)*hh[0]]+[hh[n-1]-(n+1)/r*hh[n] for n in range(1,L+1)]
  ddh=[(n*(n+1)/r**2-1)*hh[n]-2/r*dh[n] for n in range(L+1)]
  u=1j*t*cmath.exp(1j*r*t)+sum(c*dh[n]/ha[n]*p[n] for n,c in enumerate(co))
  u2=-t*t*cmath.exp(1j*r*t)+sum(c*ddh[n]/ha[n]*p[n] for n,c in enumerate(co))
  vv=sum(c*hh[n]/ha[n]*p[n] for n,c in enumerate(wc));vv1=sum(c*dh[n]/ha[n]*p[n] for n,c in enumerate(wc))
  zz=sum(c*hh[n]/ha[n]*p[n] for n,c in enumerate(zc))
  ew=max(ew,abs(vv+e*u));ez=max(ez,abs(zz+2*e*vv1+e*e*u2))
 row={'degree':degree,'radial_sup':1,'first_far_norm':norm(far(wc)),'second_far_norm':norm(far(zc)),'sampled_first_source_defect':ew,'sampled_second_source_defect':ez}
 records.append(row);print(json.dumps(row),flush=True)
result={'scope':'UNVALIDATED actual-PDE-trial Hessian high-frequency test; no infinite-frequency theorem and no admissible finite amplitude endpoint asserted','geometry':'same frozen plus Bernstein endpoint, minus velocity zero','L':L,'Q':Q,'records':records}
(OUT/'HIGH_FREQUENCY_TEST.json').write_text(json.dumps(result,indent=2))
