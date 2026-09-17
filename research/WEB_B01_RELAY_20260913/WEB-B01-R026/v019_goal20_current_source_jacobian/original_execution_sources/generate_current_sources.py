#!/usr/bin/env python3
"""New point-arithmetic source response approximation on the pinned non-sphere.
Not a certificate. Does not refit geometry, choose roots, or call an old main.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import importlib.util,sys,json,hashlib,time,argparse
import mpmath as mp
ROOT=Path('/mnt/data/round06_work/WEB_B01_RELAY_20260913/WEB-B01-R026')
s=importlib.util.spec_from_file_location('predictor_helpers',ROOT/'v015_goal20_nonlinear_defect_checkpoint/code/continue_two_walls.py')
h=importlib.util.module_from_spec(s);s.loader.exec_module(h)
p=argparse.ArgumentParser();p.add_argument('--M',type=int,default=384);p.add_argument('--dps',type=int,default=150);p.add_argument('--out',type=Path,required=True);a0=p.parse_args()
mp.mp.dps=a0.dps; M=a0.M
cand_path=ROOT/'v018_goal20_flux_bordered_step/inputs/candidate_M256_original.json'
js=json.loads(cand_path.read_text()); kap=list(map(mp.mpf,js['unknowns'][:64]))
cs=json.loads((ROOT/'v018_goal20_flux_bordered_step/inputs/auxiliary_constants_certificate_original.json').read_text())['constants']
def mid(q):return mp.mpf(int(q['lo_integer'])+int(q['hi_integer']))*mp.power(2,-q['binary_scale']-1)
a=mid(cs['a']);b=mid(cs['b']);Ha=h.Model.hankel(a,M)[0]
j3a=mp.sqrt(mp.pi/(2*a))*mp.besselj(mp.mpf('3.5'),a)
print('START source columns',M,a0.dps,flush=True);start=time.time()
xs,ws=h.gauss(M);A=mp.matrix(M,M);f=mp.matrix(M,2)
for j,mu in enumerate(xs):
 ps=h.leg(mu,M);r=a+mp.fsum(kap[n]*ps[n] for n in range(64));Hs=h.Model.hankel(r,M)[0]
 phi3=mp.re(Hs[3])*mp.im(Ha[3])-mp.im(Hs[3])*j3a
 f[j,0]=-phi3*ps[3];f[j,1]=-mp.exp(mp.j*r*mu)
 for n in range(M):A[j,n]=Hs[n]/Ha[n]*ps[n]
 if j%64==0:print('MATRIX_ROW',j,flush=True)
print('SOLVE',flush=True);sol,hist=h.solve(A,f,mp.mpf('1e-120'))
a0.out.mkdir(parents=True,exist_ok=False)
obj={'scope':'POINT_APPROXIMATION_ONLY','candidate_sha256':hashlib.sha256(cand_path.read_bytes()).hexdigest(),'M':M,'dps':a0.dps,'source_b':'phi3(r)P3(mu)+sum b_n H_n(r)/H_n(a)P_n(mu); same incident b_inc','source_p':'exp(ir mu)+sum p_n H_n(r)/H_n(a)P_n(mu); exact incident plane','source_b_corrections':[[mp.nstr(mp.re(sol[n,0]),a0.dps),mp.nstr(mp.im(sol[n,0]),a0.dps)] for n in range(M)],'source_p_corrections':[[mp.nstr(mp.re(sol[n,1]),a0.dps),mp.nstr(mp.im(sol[n,1]),a0.dps)] for n in range(M)],'linear_refinement_history':hist,'full_inner_trace_certified':False,'seconds_diagnostic':time.time()-start}
(a0.out/'current_sources.json').write_text(json.dumps(obj,indent=2));print('DONE',time.time()-start,hist,flush=True)
