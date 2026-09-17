#!/usr/bin/env python3
"""Point approximation to the CURRENT geometry derivative in one pinned direction.
No new root, shape fit, or certification. The field corrections are outgoing.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import argparse,importlib.util,json,time,hashlib,pickle,sys
import mpmath as mp
p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--M',type=int,default=512);p.add_argument('--dps',type=int,default=130);p.add_argument('--out',type=Path,required=True);p.add_argument('--phase',choices=['prepare','solve','all'],default='all');p.add_argument('--row-start',type=int,default=0);p.add_argument('--row-end',type=int,default=512);a0=p.parse_args()
D=a0.input; R=D/'dependencies/WEB-B01-R026'
spec=importlib.util.spec_from_file_location('helpers',R/'v015_goal20_nonlinear_defect_checkpoint/code/continue_two_walls.py');h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
mp.mp.dps=a0.dps;M=a0.M;start=time.monotonic()
paths={'candidate':R/'v018_goal20_flux_bordered_step/inputs/candidate_M256_original.json','constants':R/'v018_goal20_flux_bordered_step/inputs/auxiliary_constants_certificate_original.json','columns':R/'v018_goal20_flux_bordered_step/data/border_approximants.json','sources':D/'data/current_sources.json','source_a':D/'data/current_a_source.json'}
data={k:json.loads(v.read_text()) for k,v in paths.items()}
kap=list(map(mp.mpf,data['candidate']['unknowns'][:64]));ys=[row[3] for row in data['columns']['solutions']];ys[36]='0';xi=list(map(mp.mpf,ys));const=data['constants']['constants']
def mid(x):return mp.mpf(int(x['lo_integer'])+int(x['hi_integer']))*mp.power(2,-x['binary_scale']-1)
a=mid(const['a']);b=mid(const['b']);u=mp.mpf(data['candidate']['unknowns'][64]);z=mp.mpc(*map(mp.mpf,data['candidate']['unknowns'][65:67]))/mp.mpf('1e17');c=mp.mpc(u,mp.mpf('.1'))
coef=lambda name,key:[mp.mpc(*map(mp.mpf,x)) for x in data[name][key]]
acs=coef('source_a','source_a_corrections');bcs=coef('sources','source_b_corrections');pcs=coef('sources','source_p_corrections');ww=[aa+c*bb+z*pp for aa,bb,pp in zip(acs,bcs,pcs)]
Ha=h.Model.hankel(a,M)[0];j3a=mp.sqrt(mp.pi/(2*a))*mp.besselj(mp.mpf('3.5'),a)
cache=a0.out.with_suffix('.matrix.pkl')
if a0.phase=='solve' or a0.row_start>0:
 with cache.open('rb') as f: xs,mat_data,rhs_data=pickle.load(f)
 mat=mp.matrix(mat_data);rhs=mp.matrix(rhs_data)
 if a0.phase=='solve':xs=[]
else:
 xs,_=h.gauss(M);mat=mp.matrix(M,M);rhs=mp.matrix(M,1)
print('START CURRENT_GEOMETRY_DIRECTION',M,a0.dps,flush=True)
for j in range(a0.row_start,min(a0.row_end,len(xs))):
 mu=xs[j]
 ps=h.leg(mu,M);r=a+mp.fsum(kap[n]*ps[n] for n in range(64));xv=mp.fsum(xi[n]*ps[n] for n in range(len(xi)))
 H,Hr=h.Model.hankel(r,M)
 phi0r=-mp.cos(r-a)/(a*r)+mp.sin(r-a)/(a*r*r)
 phi3r=mp.re(Hr[3])*mp.im(Ha[3])-mp.im(Hr[3])*j3a
 ur=phi0r+c*phi3r*ps[3]+z*mp.j*mu*mp.exp(mp.j*r*mu)+mp.fsum(ww[n]*Hr[n]/Ha[n]*ps[n] for n in range(len(ww)))
 rhs[j,0]=-ur*xv
 for n in range(M):mat[j,n]=H[n]/Ha[n]*ps[n]
 if j%64==0:print('MATRIX_ROW',j,'SECONDS',round(time.monotonic()-start,3),flush=True)
if a0.phase=='prepare':
 with cache.open('wb') as f: pickle.dump((xs,mat.tolist(),rhs.tolist()),f,protocol=5)
 print('PREPARED',cache.name,'SECONDS',time.monotonic()-start,flush=True)
 sys.exit(0)
print('SOLVE',flush=True);sol,hist=h.solve(mat,rhs,mp.mpf('1e-105'))
a0.out.parent.mkdir(parents=True,exist_ok=True)
obj={'status':'UNTRUSTED_POINT_APPROXIMATION','M':M,'dps':a0.dps,'direction_description':'v018 finite Y column with coefficient 36 set exactly to zero; not the full v019 hybrid increment','direction_legendre_coefficients':ys,'outgoing_geometry_coefficients':[[mp.nstr(mp.re(sol[n,0]),a0.dps),mp.nstr(mp.im(sol[n,0]),a0.dps)] for n in range(M)],'input_sha256':{k:hashlib.sha256(v.read_bytes()).hexdigest() for k,v in paths.items()},'point_linear_refinement_history':hist,'certified':False}
a0.out.write_text(json.dumps(obj,indent=2));print('DONE',round(time.monotonic()-start,3),hist,flush=True)
