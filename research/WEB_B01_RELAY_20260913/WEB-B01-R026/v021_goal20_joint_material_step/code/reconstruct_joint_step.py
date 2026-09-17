#!/usr/bin/env python3
"""Complete reconstruction of the previous rank-one step, not a new geometry fit.
All accepted enclosures use inherited 512-bit outward dyadic arithmetic.
Banded point solves supply untrusted rational approximants; full residuals certify them.
"""
from pathlib import Path
from fractions import Fraction as F
import json,importlib.util,argparse,os
os.environ['OPENBLAS_NUM_THREADS']='1'
ap=argparse.ArgumentParser();ap.add_argument('--r6',type=Path,required=True);ap.add_argument('--r7',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--approximants',type=Path);ap.add_argument('--refine-scalar-rows',action='store_true');ap.add_argument('--stage',choices=['convert','solve','all'],default='all');args=ap.parse_args()
D,V=args.r6,args.r7;old=D/'dependencies/WEB-B01-R026/v018_goal20_flux_bordered_step'
sp=importlib.util.spec_from_file_location('ar',old/'inputs/interval_helpers_original.py');ar=importlib.util.module_from_spec(sp);sp.loader.exec_module(ar)
I,C,S=ar.I,ar.C,ar.SCALE;iv=lambda d:I(int(d['lo_integer']),int(d['hi_integer']),raw=True);ub=lambda x:I(x).upper();Z=I(0)
N=512;DD=512;H=I('9.95');rho0=I('1.002');rho=I('1.0033')
co=json.loads((old/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];a,b,q,al,be,s0=[iv(co[k]) for k in ['a','b','q','alpha','beta','s0']];u=I('1.545345');v=I('.1')
high=json.loads((D/'run1/jac_H/current_source_jacobian_certificate.json').read_text());act=json.loads((V/'run1/action_final/geometry_border_action_certificate.json').read_text())['directions']['difference'];rk=json.loads((V/'run1/rank_one_final/rank_one_geometry_certificate.json').read_text())
# Old actual whole certificate: Ehead<.006163, Etail<.508516, ||G^-1||unweighted<3.7800.
# R=(I-(I-RG))G^-1 => ||R|| <=(1+.508516)*3.7800, no guessed preconditioner norm.
Rnorm=I('1.508516')*I('3.7800');defect=ar.maximum(rho**127*I('.006163'),rho**3*I('.508516'))
invG=ub(rho**127*Rnorm/(1-defect));assert defect.hi<I(1).lo
names=['forcing','Re_z','Im_z','u'];yn={name:[Z for _ in range(N+3)] for name in names};err={};polys={};tr=rho/(q*H);normfactor=(2/(1-tr)+7)/(q*H**3)
args.out.mkdir(parents=True,exist_ok=True);cache=args.out/'exact_rhs.json'
if args.stage!='solve':
 for name in names:
  z=high['current_true_phase'] if name=='forcing' else high['current_full_source_columns'][name]
  pp=list(map(int,z['midpoint_integers']));polys[name]=pp[:DD];err[name]=I(int(z['global_weighted_l1_error_integer'])+sum(map(abs,pp[DD:])),raw=True)
 rows=[[F(1)],[F(0),F(1)]];hp=[I(1)];rp=[I(1)]
 for n in range(DD+10):hp.append(hp[-1]/H);rp.append(rp[-1]*tr)
 for m in range(DD):
  if m>=2:
   cur=[F(0)]*(m+1)
   for n,x in enumerate(rows[-1]):
    cur[n+1]+=2*x*F(n+1,2*n+1)
    if n:cur[n-1]+=2*x*F(n,2*n+1)
   for n,x in enumerate(rows[-2]):cur[n]-=x
   rows.append(cur)
  for name in names:
   gm=I(polys[name][m] if m<len(polys[name]) else 0,raw=True)
   if gm.lo==gm.hi==0:continue
   for l in range(3,m+1):
    if rows[m][l]:yn[name][l-3]+=gm*I(rows[m][l])*rp[l-3]*hp[m-l]/(q*H**3)
  if m%128==0:print('EXACT_CONVERSION',m,flush=True)
 names.append('geometry_difference');yn['geometry_difference']=[Z for _ in range(N+3)]
 for n,z in enumerate(act['complete_normalized_weighted_high_midpoint_polynomial']):
  if n<N+3:yn['geometry_difference'][n]=iv(z)*(rho/rho0)**n
 err['geometry_difference']=iv(act['analytic_error'])
 cache.write_text(json.dumps({'weight':'1.0033','names':names,'rhs':{k:[x.dump() for x in y] for k,y in yn.items()},'analytic_errors':{k:x.dump() for k,x in err.items()}},indent=2))
 if args.stage=='convert':raise SystemExit(0)
else:
 d=json.loads(cache.read_text());assert d['weight']=='1.0033';names=d['names'];yn={k:[iv(x) for x in y] for k,y in d['rhs'].items()};err={k:iv(x) for k,x in d['analytic_errors'].items()}
et=[ar.pol(n,b)/ar.pol(n,a) for n in range(N+13)];et[0]=C(1);et[3]=C(et[3].r,0);qp={n:q**n for n in range(-6,16)};G=[]
for n in range(N+3):
 l=n+3;row={}
 for j in range(max(0,l-6),l+7):
  mm=ar.M(l,j);jj=sum((ar.M(l,r)*qp[r-l+3]*et[r].i*ar.M(r,j) for r in range(max(0,l-3),l+4)),Z)
  val=s0*(v*mm*(al*qp[3]*et[l].r-be*qp[j-l+3]*et[j].r)+(al*qp[3]*et[l].i if l==j else Z)+u*mm*(al*qp[3]*et[l].i+be*qp[j-l+3]*et[j].i)+be*(u*u+v*v)*jj)
  if val.ab().hi:row[j]=val*(rho**(n-j) if n>=j else (1/rho)**(j-n))
 G.append(row)
print('COMPLETE_BAND_BUILT',flush=True)
if args.approximants:
 ad=json.loads(args.approximants.read_text());assert ad['N']==N and ad['weight']=='1.0033';cols={name:list(map(I,ad['weighted_solutions'][name])) for name in names}
else:
 import numpy as np
 from scipy.linalg import solve_banded
 bits=400
 def fi(i):return (i.lo+i.hi)/2/S
 band=np.zeros((13,N));rm=[]
 for n in range(N):
  rr={}
  for j,x in G[n].items():
   if j<N:band[9+n-j,j]=fi(x);rr[j]=(x.lo+x.hi)//2
  rm.append(rr)
 rhs=np.array([[fi(yn[name][n]) for name in names] for n in range(N)]);xx=solve_banded((3,9),band,rhs);scale=1<<bits
 approx=[[int(F(str(xx[n,k]))*scale) for k in range(len(names))] for n in range(N)];rhsint=[[(yn[name][n].lo+yn[name][n].hi)//2 for name in names] for n in range(N)];hist=[]
 for it in range(12):
  res=[[rhsint[n][k]-(sum(x*approx[j][k] for j,x in rm[n].items())>>bits) for k in range(len(names))] for n in range(N)]
  norms=[max(abs(res[n][k])/S for n in range(N)) for k in range(len(names))];hist.append(norms);print('POINT_REFINEMENT',it,norms,flush=True)
  if all(norms[k]<max(1.,max(abs(rhs[n,k]) for n in range(N)))*1e-95 for k in range(len(names))):break
  corr=solve_banded((3,9),band,np.array([[r/S for r in row] for row in res]))
  for n in range(N):
   for k in range(len(names)):approx[n][k]+=int(F(str(corr[n,k]))*scale)
 cols={name:[I(F(approx[n][k],scale)) for n in range(N)] for k,name in enumerate(names)}
 ad={'status':'UNTRUSTED_RATIONAL_APPROXIMANTS','N':N,'weight':'1.0033','weighted_solutions':{name:[str(F(approx[n][k],scale)) for n in range(N)] for k,name in enumerate(names)},'point_residual_history':hist}
(args.out/'approximants.json').write_text(json.dumps(ad,indent=2))
errs={};resids={}
for name in names:
 rr=[(sum((g*cols[name][j] for j,g in G[n].items() if j<N),Z)-yn[name][n]).ab() for n in range(N+3)]
 eres=ub(ar.maximum(*rr));errs[name]=ub(invG*(eres+normfactor*err[name]));resids[name]=[x.dump() for x in rr];print('WHOLE_COLUMN',name,'RESIDUAL',eres.approx(),'ERROR',errs[name].approx(),flush=True)
if args.refine_scalar_rows:
 # Recover the SAME exact rank-one step with its exact low-coordinate correlation.
 # Re-evaluate ell(Delta0) from the newly certified complete columns, instead of
 # using the older coarse norm-only bound. No old compatibility root is recomputed.
 hy=json.loads((D/'run1/border/current_source_border_certificate.json').read_text())
 eta_lam=[iv(z) for z in act['hybrid_inverse_source_output_scaled_z_and_u']]
 lam0=[iv(z) for z in hy['hybrid_complete_step_source_scaled_and_u']]
 lam0phys=[lam0[0]/I('1e17'),lam0[1]/I('1e17'),lam0[2]]
 v67=cols['forcing'][67]/rho**67
 err67=errs['forcing']/rho**67
 for j,name in enumerate(['Re_z','Im_z','u']):
  v67+=cols[name][67]*lam0phys[j]/rho**67;err67+=errs[name]*lam0phys[j].ab()/rho**67
 v67=I(v67.lo-err67.hi,v67.hi+err67.hi,raw=True)
 apx=json.loads((V/'data/geometry_direction_M512.json').read_text());xi67=I(apx['direction_legendre_coefficients'][67])
 ellnew=v67/xi67;oldell=iv(rk['old_step_ell_interval']);ellnew=I(max(ellnew.lo,oldell.lo),min(ellnew.hi,oldell.hi),raw=True);assert ellnew.lo<=ellnew.hi
 t=ellnew/iv(rk['rank_one_denominator']);ls=[lam0[j]-eta_lam[j]*t for j in range(3)]
 for j in range(3):
  oldv=iv(rk['rank_one_corrected_source_step_scaled_z_and_u'][j]);ls[j]=I(max(ls[j].lo,oldv.lo),min(ls[j].hi,oldv.hi),raw=True);assert ls[j].lo<=ls[j].hi
 lam=[ls[0]/I('1e17'),ls[1]/I('1e17'),ls[2]];coeff=[I(1),*lam,t]
 print('REFINED_ELL_AND_SOURCE',ellnew.approx(),[x.approx() for x in lam],flush=True)
else:
 lam=[iv(z) for z in rk['rank_one_corrected_source_step_scaled_z_and_u']];lam[0]/=I('1e17');lam[1]/=I('1e17');t=iv(rk['old_step_ell_interval'])/iv(rk['rank_one_denominator']);coeff=[I(1),*lam,t]
comb=[sum((cols[name][n]*coeff[k] for k,name in enumerate(names)),Z)/(rho**n) for n in range(N)];comb[36]=Z
etail=ub(sum((errs[name]*coeff[k].ab() for k,name in enumerate(names)),Z))
report={'scope':'Complete geometry component of the prior rank-one step; no new root or physical zero','arithmetic':'512-bit outward dyadic','rho':rho.dump(),'H':H.dump(),'whole_G_inverse_upper':invG.dump(),'complete_preconditioner_defect':defect.dump(),'columns':names,'column_residuals':resids,'column_entire_error_Xrho':{k:v.dump() for k,v in errs.items()},'source_step_du_dx_dy':[lam[2].dump(),lam[0].dump(),lam[1].dump()],'ell_new_step':t.dump(),'geometry_coefficient_intervals':[x.dump() for x in comb],'geometry_entire_error_Xrho':etail.dump(),'amplitude_increment':'EXACT_ZERO_AT_INDEX_36','all_current_DF_certified':False,'new_F_zero':False,'rotation_bounds':{}}
if args.refine_scalar_rows:report.update({'refined_ell_old_step':ellnew.dump(),'whole_old_step_component67':v67.dump()})
for ss in ['1','1.001','1.002','1.0025','1.003']:
 s=I(ss);t0=s/rho;su=[1/(1-t0),t0/(1-t0)**2,t0*(1+t0)/(1-t0)**3];dd=[ub(sum((x.ab()*s**n*(n**j if j else 1) for n,x in enumerate(comb)),Z)+etail*su[j]) for j in range(3)];report['rotation_bounds'][ss]=[x.dump() for x in dd];print('STEP_FULL_D0_D1_D2',ss,[x.approx() for x in dd],flush=True)
(args.out/'joint_step_reconstruction.json').write_text(json.dumps(report,indent=2))
