#!/usr/bin/env python3
"""Whole-operator rank-one geometric-column replacement with verified denominator.
Finite data only approximate an adjoint; the full residual and all column errors
enter the scalar denominator and the resulting complete inverse definition.
"""
from pathlib import Path
import argparse,importlib.util,json
from fractions import Fraction as F
ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--action',type=Path,required=True);ap.add_argument('--dual',type=Path,required=True);ap.add_argument('--approx',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
D=args.input;base=D/'dependencies/WEB-B01-R026/v018_goal20_flux_bordered_step';s=importlib.util.spec_from_file_location('ar',base/'inputs/interval_helpers_original.py');ar=importlib.util.module_from_spec(s);s.loader.exec_module(ar)
I,C,S=ar.I,ar.C,ar.SCALE;iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True);ub=lambda x:I(x).upper();Z=I(0)
def mn(a,b):return I(min(a.lo,b.lo),min(a.hi,b.hi),raw=True)
def err(a,e):return I(a.lo-e.hi,a.hi+e.hi,raw=True)
co=json.loads((base/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];a,b,q,al,be,s0=[iv(co[k]) for k in ('a','b','q','alpha','beta','s0')];u=I('1.545345');v=I('.1');rho=I('1.002');H=I('9.95');sigma=I('1e17');N=220;DD=512
old4=json.loads((base/'inputs/round04_certificate_original.json').read_text());invG=iv(old4['full_high_pre_correction']['full_frozen_high_inverse_norm']);dual=json.loads(args.dual.read_text());lam=list(map(I,dual['coefficients']));assert len(lam)==N
et=[ar.pol(n,b)/ar.pol(n,a) for n in range(N+12)];et[0]=C(1);et[3]=C(et[3].r,0);qp={n:q**n for n in range(-6,14)};G=[]
for n in range(N):
 l=n+3;row={}
 for j in range(max(0,l-6),l+7):
  mm=ar.M(l,j);mmj=sum((ar.M(l,r)*qp[r-l+3]*et[r].i*ar.M(r,j) for r in range(max(0,l-3),l+4)),Z)
  val=s0*(v*mm*(al*qp[3]*et[l].r-be*qp[j-l+3]*et[j].r)+(al*qp[3]*et[l].i if l==j else Z)+u*mm*(al*qp[3]*et[l].i+be*qp[j-l+3]*et[j].i)+be*(u*u+v*v)*mmj)
  if val.ab().hi:row[j]=val
 G.append(row)
resid=[]
for j in range(N+9):resid.append((I(int(j==67))-sum((G[n].get(j,Z)*lam[n] for n in range(N)),Z)).ab()/rho**j)
dualerr=ub(invG*sum(resid,Z));print('NEW_DUAL_COMPLETE_ERROR',dualerr.approx(),flush=True)
hi=json.loads((D/'run1/jac_H/current_source_jacobian_certificate.json').read_text());re=json.loads((D/'run1/jac_real/current_source_jacobian_certificate.json').read_text());hy=json.loads((D/'run1/border/current_source_border_certificate.json').read_text());act=json.loads(args.action.read_text())['directions']['difference'];apx=json.loads(args.approx.read_text())
t=rho/(q*H);hp=[I(1)];tp=[I(1)]
for n in range(DD+1):hp.append(hp[-1]/H);tp.append(tp[-1]*t)
arr={};eH={};e0={};yy={};names=['Re_z','Im_z','u']
for name in names:
 a0=hi['current_full_source_columns'][name];b0=re['current_full_source_columns'][name];ma=list(map(int,a0['midpoint_integers']));mb=list(map(int,b0['midpoint_integers']));L=max(len(ma),len(mb));ma+=[0]*(L-len(ma));mb+=[0]*(L-len(mb))
 eH[name]=I(int(a0['global_weighted_l1_error_integer'])+sum(map(abs,ma[DD:])),raw=True);ee=I(int(b0['global_weighted_l1_error_integer']),raw=True)
 for n in range(L):ee+=(I(ma[n],raw=True)*hp[n]-I(mb[n],raw=True)).ab()
 e0[name]=ub(ee);arr[name]=ma[:DD];yy[name]=[Z]*(DD-3)
rows=[[F(1)],[F(0),F(1)]]
for m in range(DD):
 if m>=2:
  cur=[F(0)]*(m+1)
  for n,x in enumerate(rows[-1]):
   cur[n+1]+=2*x*F(n+1,2*n+1)
   if n:cur[n-1]+=2*x*F(n,2*n+1)
  for n,x in enumerate(rows[-2]):cur[n]-=x
  rows.append(cur)
 for name in names:
  gm=I(arr[name][m] if m<len(arr[name]) else 0,raw=True)
  if gm.lo==gm.hi==0:continue
  for l in range(3,m+1):
   if rows[m][l]:yy[name][l-3]+=gm*I(rows[m][l])*tp[l-3]*hp[m-l]/(q*H**3)
 if m%128==0:print('CURRENT_SOURCE_DUAL_CONVERSION',m,flush=True)
Cnorm=(2/(1-t)+7)/(q*H**3)
def evaldual(weighted,er0,erH,whole):
 val=sum((lam[n]*weighted[n]/rho**n for n in range(N)),Z);ee=dualerr*whole
 for n in range(N):
  l=n+3;ce=(2*l+1)*mn(er0*(1/q)**(l-2),erH/(q*H**3)*(1/(q*H))**n);ee+=lam[n].ab()*ce
 return err(val,ub(ee))
moms=[]
for name in names:
 whole=ub(ar.maximum(*[x.ab() for x in yy[name]])+Cnorm*eH[name]);moms.append(evaldual(yy[name],e0[name],eH[name],whole))
we=[iv(x) for x in act['complete_normalized_weighted_high_midpoint_polynomial']];me=evaldual(we,iv(act['real_error_about_analytic_polynomial']),iv(act['analytic_error']),iv(act['whole_normalized_high_norm']))
lameta=[iv(x) for x in act['hybrid_inverse_source_output_scaled_z_and_u']];eta67=-me+moms[0]*lameta[0]/sigma+moms[1]*lameta[1]/sigma+moms[2]*lameta[2]
xi67=I(apx['direction_legendre_coefficients'][67]);den=1+eta67/xi67;assert den.lo>0 or den.hi<0
# Exact old hybrid increment = finite Y + the verified entire X_rho error.
erk=iv(hy['complete_hybrid_inner_increment']['error_from_original_finite_Y_approximant']);Yoriginal=json.loads((base/'data/border_approximants.json').read_text())['solutions'][67][3]
ellold=err(I(Yoriginal)/xi67,ub(erk/(rho**67*xi67.ab())))
lamold=[iv(x) for x in hy['hybrid_complete_step_source_scaled_and_u']];lamnew=[lamold[j]-lameta[j]*ellold/den for j in range(3)]
print('CURRENT_GEOMETRY_RANK_ONE_DENOMINATOR',den.approx(),flush=True)
print('RANK_ONE_CORRECTED_SOURCE_STEP',[x.approx() for x in lamnew],flush=True)
res={'arithmetic':'512-bit outward dyadic','scope':'rank-one replacement by the current exact geometry column in xi; other geometry columns remain frozen','full_adjoint67_residual_weighted_l1':[x.dump() for x in resid],'full_adjoint67_error':dualerr.dump(),'current_source_columns_dual67_values':[x.dump() for x in moms],'geometry_error_dual67_value':me.dump(),'hybrid_inverse_geometry_error_component67':eta67.dump(),'direction_component67':xi67.dump(),'rank_one_denominator':den.dump(),'old_step_ell_interval':ellold.dump(),'rank_one_corrected_source_step_scaled_z_and_u':[x.dump() for x in lamnew],'complete_inverse_formula':'J1^{-1} y = Jhyb^{-1} y - eta*(ell Jhyb^{-1} y)/(1+ell eta), eta=Jhyb^{-1}(D_R T[xi]-Jgeom[xi])','all_geometry_columns_current':False,'new_F_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
args.out.mkdir(parents=True,exist_ok=False);(args.out/'rank_one_geometry_certificate.json').write_text(json.dumps(res,indent=2))
