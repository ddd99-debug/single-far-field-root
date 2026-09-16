#!/usr/bin/env python3
"""Untrusted approximation of e_67 G^{-1}; original root and PDE not rerun."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import argparse,json,importlib.util
import mpmath as mp
import numpy as np
from scipy.linalg import lu_factor,lu_solve
ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
base=args.input/'dependencies/WEB-B01-R026/v018_goal20_flux_bordered_step';s=importlib.util.spec_from_file_location('ar',base/'inputs/interval_helpers_original.py');ar=importlib.util.module_from_spec(s);s.loader.exec_module(ar)
mp.mp.dps=110;N=220;conv=lambda x:mp.mpf(x.lo+x.hi)/(2*ar.SCALE)
raw=json.loads((base/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];ci={k:ar.I(int(v['lo_integer']),int(v['hi_integer']),raw=True) for k,v in raw.items()};cs={k:conv(v) for k,v in ci.items()};a,b,q,al,be,s0=[cs[k] for k in ('a','b','q','alpha','beta','s0')];u=mp.mpf('1.545345');v=mp.mpf('.1')
esI=[ar.pol(n,ci['b'])/ar.pol(n,ci['a']) for n in range(N+12)];es=[mp.mpc(conv(x.r),conv(x.i)) for x in esI];es[0]=mp.mpc(1);es[3]=mp.mpc(es[3].real)
M=lambda l,j:conv(ar.M(l,j));qp={n:q**n for n in range(-6,14)};G=[]
for n in range(N):
 l=n+3;row={}
 for j in range(max(0,l-6),l+7):
  mm=M(l,j);mjm=sum(M(l,r)*qp[r-l+3]*es[r].imag*M(r,j) for r in range(max(0,l-3),l+4))
  val=s0*(v*mm*(al*qp[3]*es[l].real-be*qp[j-l+3]*es[j].real)+(al*qp[3]*es[l].imag if l==j else 0)+u*mm*(al*qp[3]*es[l].imag+be*qp[j-l+3]*es[j].imag)+be*(u*u+v*v)*mjm)
  if val and j<N:row[j]=val
 G.append(row)
A=np.zeros((N,N));cols=[{} for _ in range(N)]
for n,row in enumerate(G):
 for j,x in row.items():A[n,j]=float(x);cols[j][n]=x
fac=lu_factor(A);x=[mp.mpf(0)]*N;hist=[]
for it in range(9):
 r=[mp.mpf(int(j==67))-sum(a*x[n] for n,a in cols[j].items()) for j in range(N)];scale=max(map(abs,r));hist.append(mp.nstr(scale,30));dx=lu_solve(fac,np.array([float(v/scale) for v in r]),trans=1)
 for n in range(N):x[n]+=mp.mpf(float(dx[n]))*scale
 print('NEW_DUAL_REFINE',it,hist[-1],flush=True)
args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps({'status':'UNTRUSTED_POINT_APPROXIMATION','target':'e_67 G^{-1}','N':N,'coefficients':[mp.nstr(v,105) for v in x],'refinement_residuals':hist},indent=2))
