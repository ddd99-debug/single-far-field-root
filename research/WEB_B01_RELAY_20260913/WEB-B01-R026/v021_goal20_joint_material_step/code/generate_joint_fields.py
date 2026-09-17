#!/usr/bin/env python3
"""Untrusted outgoing first/second predictors for the reconstructed joint step.
No geometry root or source root is solved; only current Dirichlet collocation.
Acceptance requires separate whole-boundary and full-tail enclosures.
"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import argparse,json,importlib.util,hashlib,time,pickle
from fractions import Fraction
import mpmath as mp
ap=argparse.ArgumentParser();ap.add_argument('--r6',type=Path,required=True);ap.add_argument('--step',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--M',type=int,default=512);ap.add_argument('--dps',type=int,default=110);ap.add_argument('--stage',choices=['prepare','first','second'],required=True);ap.add_argument('--start',type=int,default=0);ap.add_argument('--end',type=int,default=512);args=ap.parse_args()
D=args.r6;R=D/'dependencies/WEB-B01-R026';base=R/'v018_goal20_flux_bordered_step';spec=importlib.util.spec_from_file_location('helpers',R/'v015_goal20_nonlinear_defect_checkpoint/code/continue_two_walls.py');h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
mp.mp.dps=args.dps;M=args.M;args.out.mkdir(parents=True,exist_ok=True)
step=json.loads(args.step.read_text());candidate=json.loads((base/'inputs/candidate_M256_original.json').read_text());co=json.loads((base/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];bs=json.loads((D/'data/current_sources.json').read_text());aa=json.loads((D/'data/current_a_source.json').read_text())
def mid(x):return mp.mpf(int(x['lo_integer'])+int(x['hi_integer']))*mp.power(2,-513)
def ratmid(x):return str(Fraction(int(x['lo_integer'])+int(x['hi_integer']),2**513))
def rat(x):a=Fraction(x);return mp.mpf(a.numerator)/a.denominator
kstrings=[ratmid(x) for x in step['geometry_coefficient_intervals']];khat=list(map(rat,kstrings));khat[36]=mp.mpf(0);kstrings[36]='0'
a,b=[mid(co[x]) for x in ['a','b']];kap=list(map(mp.mpf,candidate['unknowns'][:64]));u=mp.mpf(candidate['unknowns'][64]);z=mp.mpc(*map(mp.mpf,candidate['unknowns'][65:67]))/mp.mpf('1e17');c=mp.mpc(u,.1)
c=mp.mpc(u,mp.mpf('.1'));du,dx,dy=[mid(x) for x in step['source_step_du_dx_dy']];dz=mp.mpc(dx,dy)
ac=[mp.mpc(*map(mp.mpf,x)) for x in aa['source_a_corrections']];bc=[mp.mpc(*map(mp.mpf,x)) for x in bs['source_b_corrections']];pc=[mp.mpc(*map(mp.mpf,x)) for x in bs['source_p_corrections']];wc=[x+c*y+z*w for x,y,w in zip(ac,bc,pc)];ec=[du*y+dz*w for y,w in zip(bc,pc)]
Ha=h.Model.hankel(a,M)[0];j3a=mp.sqrt(mp.pi/(2*a))*mp.besselj(mp.mpf('3.5'),a);cache=args.out/'local_matrix_cache.pkl';start=time.monotonic()
identity={'r6':hashlib.sha256((D/'data/current_sources.json').read_bytes()).hexdigest(),'step':hashlib.sha256(args.step.read_bytes()).hexdigest(),'M':M,'dps':args.dps}
if cache.exists():
 with cache.open('rb') as f:state=pickle.load(f)
 assert state['identity']==identity
 xs=state['nodes'];mat=mp.matrix(state['matrix']);rhs=mp.matrix(state['rhs']);extra=state['extra']
else:
 assert args.stage=='prepare' and args.start==0
 xs,_=h.gauss(M);mat=mp.matrix(M,M);rhs=mp.matrix(M,1);extra=[None]*M
if args.stage=='prepare':
 for i in range(args.start,min(args.end,M)):
  mu=xs[i];ps=h.leg(mu,max(M,len(khat)));r=a+mp.fsum(kap[n]*ps[n] for n in range(64));kv=mp.fsum(khat[n]*ps[n] for n in range(len(khat)));Hs,Hr=h.Model.hankel(r,M)
  ph0=-mp.sin(r-a)/(a*r);ph0r=-mp.cos(r-a)/(a*r)+mp.sin(r-a)/(a*r*r);ph0rr=-2*ph0r/r-ph0
  ph3=mp.re(Hs[3])*mp.im(Ha[3])-mp.im(Hs[3])*j3a;ph3r=mp.re(Hr[3])*mp.im(Ha[3])-mp.im(Hr[3])*j3a;ph3rr=-2*ph3r/r+(12/(r*r)-1)*ph3
  exp=mp.exp(mp.j*r*mu)
  ur=ph0r+c*ph3r*ps[3]+z*mp.j*mu*exp+mp.fsum(wc[n]*Hr[n]/Ha[n]*ps[n] for n in range(len(wc)))
  urr=ph0rr+c*ph3rr*ps[3]-z*mu*mu*exp+mp.fsum(wc[n]*(-2*Hr[n]/r+(n*(n+1)/(r*r)-1)*Hs[n])/Ha[n]*ps[n] for n in range(len(wc)))
  er=du*ph3r*ps[3]+dz*mp.j*mu*exp+mp.fsum(ec[n]*Hr[n]/Ha[n]*ps[n] for n in range(len(ec)))
  rhs[i]=-ur*kv
  for n in range(M):mat[i,n]=Hs[n]/Ha[n]*ps[n]
  extra[i]=(r,mu,kv,urr,er)
  if i%32==0:print('PREPARE',i,'seconds',round(time.monotonic()-start,2),flush=True)
 with cache.open('wb') as f:pickle.dump({'identity':identity,'nodes':xs,'matrix':mat.tolist(),'rhs':rhs.tolist(),'extra':extra},f,protocol=5)
 print('PREPARED',args.start,args.end,flush=True)
elif args.stage=='first':
 assert all(x is not None for x in extra)
 sol,hist=h.solve(mat,rhs,mp.mpf('1e-90'))
 data={'status':'UNTRUSTED_RATIONAL_APPROXIMATION','M':M,'dps':args.dps,'input_sha256':identity,'geometry_center_rational':kstrings,'source_center_du_dx_dy':[ratmid(x) for x in step['source_step_du_dx_dy']],'outgoing_first_geometry':[[mp.nstr(mp.re(sol[n]),args.dps),mp.nstr(mp.im(sol[n]),args.dps)] for n in range(M)],'point_refinement_history':hist}
 (args.out/'first.json').write_text(json.dumps(data,indent=2));print('FIRST_DONE',hist,flush=True)
else:
 data=json.loads((args.out/'first.json').read_text());vv=[mp.mpc(*map(mp.mpf,x)) for x in data['outgoing_first_geometry']]
 for i,(r,mu,kv,urr,er) in enumerate(extra):
  ps=h.leg(mu,M);_,Hr=h.Model.hankel(r,M);vr=mp.fsum(vv[n]*Hr[n]/Ha[n]*ps[n] for n in range(M));rhs[i]=-urr*kv*kv/2-(vr+er)*kv
 sol,hist=h.solve(mat,rhs,mp.mpf('1e-90'));data['outgoing_second_joint']=[[mp.nstr(mp.re(sol[n]),args.dps),mp.nstr(mp.im(sol[n]),args.dps)] for n in range(M)];data['point_second_refinement_history']=hist;(args.out/'joint_fields.json').write_text(json.dumps(data,indent=2));print('SECOND_DONE',hist,flush=True)
