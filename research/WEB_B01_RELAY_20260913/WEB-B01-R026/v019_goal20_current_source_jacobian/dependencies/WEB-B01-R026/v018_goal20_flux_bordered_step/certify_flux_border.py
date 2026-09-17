#!/usr/bin/env python3
"""Full infinite frozen-sphere bordered preconditioner, NOT a current-shape Newton certificate.
Uses outward dyadic intervals and frozen input certificates; no old run/main is called.
"""
from pathlib import Path
import json,importlib.util,math,sys
from fractions import Fraction as F
BASE=Path(__file__).resolve().parent
P=BASE
from input_integrity import verify_inputs
INPUT_IDENTITY=verify_inputs(BASE)
spec=importlib.util.spec_from_file_location('ar',P/'inputs/interval_helpers_original.py');ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
I,C,S=ar.I,ar.C,ar.SCALE
Z=I(0)
def iv(d):return I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
def ub(x):return I(x).upper()
def mn(a,b):return I(min(a.lo,b.lo),min(a.hi,b.hi),raw=True)
def asum(xs):return sum((x.ab() for x in xs),Z)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),Z)
def symr(x,e):return I(x.lo-e.hi,x.hi+e.hi,raw=True)
def lower(x):return I(x.lo,raw=True)
def det(a):return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
def inv3(a):
 d=det(a);assert d.lo>0 or d.hi<0
 return [[((-1)**(i+j))*(a[[k for k in range(3) if k!=j][0]][[k for k in range(3) if k!=i][0]]*a[[k for k in range(3) if k!=j][1]][[k for k in range(3) if k!=i][1]]-a[[k for k in range(3) if k!=j][0]][[k for k in range(3) if k!=i][1]]*a[[k for k in range(3) if k!=j][1]][[k for k in range(3) if k!=i][0]])/d for j in range(3)] for i in range(3)]

def main():
 raw=json.loads((P/'inputs/round04_certificate_original.json').read_text())
 old=json.loads((P/'inputs/auxiliary_constants_certificate_original.json').read_text())
 cst={k:iv(v) for k,v in old['constants'].items()}
 a,b,q,al,be,s0=[cst[k] for k in ['a','b','q','alpha','beta','s0']]
 uc=I('1.545345');v=I('0.1');rho=I('1.002');H=I('9.95');scale=I('1e17')
 approx=json.loads((BASE/'data/border_approximants.json').read_text());N=approx['N'];assert N==220
 cols=[[I(z) for z in row] for row in approx['solutions']]
 adj=[[I(z) for z in row] for row in approx['adjoints']]
 cand=json.loads((P/'inputs/candidate_M256_original.json').read_text())
 kap=[I(z) for z in cand['unknowns'][:64]];ucur=I(cand['unknowns'][64]);zc=[I(z)/scale for z in cand['unknowns'][65:67]]
 et=[ar.pol(n,b)/ar.pol(n,a) for n in range(N+12)];et[0]=C(1);et[3]=C(et[3].r,0)
 qp={n:q**n for n in range(-6,14)}
 # All known finite rows exactly, not a finite inverse assumed to represent a full one.
 rows=[];der=[]
 for l in range(N+6):
  row={};drow={}
  for j in range(max(0,l-6),l+7):
   m=ar.M(l,j)
   mjm=sum((ar.M(l,r)*qp[r-l+3]*et[r].i*ar.M(r,j) for r in range(max(0,l-3),l+4)),Z)
   rr=v*m*(al*qp[3]*et[l].r-be*qp[j-l+3]*et[j].r) if m.hi else Z
   dd=m*(al*qp[3]*et[l].i+be*qp[j-l+3]*et[j].i) if m.hi else Z
   val=s0*(rr+(al*qp[3]*et[l].i if l==j else Z)+uc*dd+be*(uc*uc+v*v)*mjm)
   dv=s0*(dd+2*uc*be*mjm)
   if val.ab().hi:row[j]=val
   if dv.ab().hi:drow[j]=dv
  rows.append(row);der.append(drow)
 # Exact full-source spherical coefficients with controlled entire radial remainders.
 wa=[I(1)];wS=[I(1)];Sstar=b/q
 for n in range(1,N+12):wa.append(wa[-1]*a/(2*n-1));wS.append(wS[-1]*Sstar/(2*n-1))
 V=[ar.ipow(n)*(C(q*q*wS[n]*ar.jnorm(n,b))-et[n]*(q**3*wa[n]*ar.jnorm(n,a))) for n in range(N+12)]
 V[0]=V[3]=C()
 R=[];Rp=[]
 for l in range(N+6):
  mv=sum((V[r]*(ar.M(l,r)*qp[r-l]) for r in range(max(0,l-3),l+4)),C())
  cc=V[l]*al+mv*C(be*uc,-v*be);dc=mv*be
  R.append([cc.i,cc.r]);Rp.append([dc.i,dc.r])
 D=[sum((val*kap[j] for j,val in der[l].items() if j<64),Z)-dot(Rp[l],zc) for l in range(N+6)]
 pref=raw['full_high_pre_correction']['normalized_high_forcing_weighted_prefix']
 yhat=[iv(t)/rho**n for n,t in enumerate(pref)]+[Z]*(N+3-len(pref))
 # Residual-based enclosure of four complete solution columns.
 errs=[Z]*4
 for n,row in enumerate(rows[3:N+6]):
  rhs=R[n+3]+[D[n+3],yhat[n]]
  for k in range(4):
   e=sum((val*cols[j][k] for j,val in row.items() if j<N),Z)-rhs[k]
   errs[k]=ar.maximum(errs[k],ub(e.ab()*rho**n))
 tailstart=N+3
 eps=ar.expi(b*b/(2*(2*tailstart+3)))-1+ar.expi(a*a/6+b)*q**(2*tailstart+1)
 wt=I(1)
 for n in range(1,tailstart+1):wt=wt*(rho*Sstar)/(2*n-1)
 assert ((rho*Sstar)/(2*tailstart+1)).hi<S
 c0=(-al+4*be*(uc.ab()+v))*(1+eps)/q*wt
 c1=4*be*(1+eps)/q*wt*asum(zc)
 errs[0]=ar.maximum(errs[0],c0);errs[1]=ar.maximum(errs[1],c0);errs[2]=ar.maximum(errs[2],c1)
 invG=iv(raw['full_high_pre_correction']['full_frozen_high_inverse_norm'])
 errs=[ub(e*invG) for e in errs]
 print('FOUR_COLUMN_COMPLETE_ERRORS',[e.approx() for e in errs],flush=True)
 def xv(n,k):return symr(cols[n][k],ub(errs[k]/rho**n))
 A=[[Z]*3 for _ in range(3)]
 for i,l in enumerate([1,2]):
  for k in range(2):A[i][k]=R[l][k]-sum((val*xv(j,k) for j,val in rows[l].items()),Z)
  A[i][2]=scale*(sum((val*xv(j,2) for j,val in rows[l].items()),Z)-D[l])
 for k in range(2):A[2][k]=xv(36,k)/scale
 A[2][2]=-xv(36,2)
 determinant=det(A);invA=inv3(A)
 imax=ub(ar.maximum(*(asum(row) for row in invA)))
 print('BORDER_DETERMINANT',determinant.approx(),'INVERSE_BOUND',imax.approx(),flush=True)
 assert determinant.lo>I('797815447').hi and determinant.hi<I('797815450').lo
 assert imax.hi<I('3.548562').lo
 # Adjoint residuals, including every nonzero column beyond the finite adjoint head.
 adjerrors=[]
 for k,l in enumerate([1,2,0]):
  rr=[]
  for j in range(N+9):
   ell=rows[l].get(j,Z) if k<2 else I(int(j==36))
   val=ell-sum((rows[n+3].get(j,Z)*adj[n][k] for n in range(N)),Z)
   rr.append(val.ab()/rho**j)
  adjerrors.append(ub(sum(rr,Z)*invG))
 print('ADJOINT_FUNCTIONAL_ERRORS',[e.approx() for e in adjerrors],flush=True)
 # Independent real and analytic controls of THE SAME true forcing.
 old3=json.loads((P/'inputs/round03_certificate_original.json').read_text())
 F0=iv(old3['corrected_physical_outer']['entire_true_outer_trace_upper_at_actual_scalar_root'])
 gamma0=(-al)+be*(uc*uc+v*v).sqrt()
 pol=raw['full_high_pre_correction']['whole_phase_weighted_polynomial']
 Hinv=[I(1)]
 for n in range(len(pol['midpoint_integers'])):Hinv.append(Hinv[-1]/H)
 gm=[I(int(x),raw=True)*Hinv[n] for n,x in enumerate(pol['midpoint_integers'][:160])]
 E0=ub(gamma0*F0+asum(gm))
 EH=I(sum(abs(int(x)) for x in pol['midpoint_integers'][160:])+int(pol['global_weighted_l1_error_integer']),raw=True)
 def intT(n):return F(0) if n%2 else F(2,1-n*n)
 coeff0=sum((x*intT(m) for m,x in enumerate(gm)),Z)/2
 coeff1=sum((x*(intT(m+1)+intT(abs(m-1)))/2 for m,x in enumerate(gm)),Z)*F(3,2)
 coeff2=sum((x*(F(3,8)*(intT(m+2)+intT(abs(m-2)))+F(1,4)*intT(m)) for m,x in enumerate(gm)),Z)*F(5,2)
 gl=[q*q*coeff0,q*coeff1,coeff2]
 import structured_forcing
 sharp=structured_forcing.run(ar,P,raw,old3,cand,cst)
 E0,EH=sharp['E0'],sharp['EH']
 oldY=iv(raw['full_high_pre_correction']['whole_high_forcing_norm_upper'])
 knownY=ar.maximum(*(yhat[n].ab()*rho**n for n in range(N)))
 Ynorm=ub(knownY+sharp['whole_high_forcing_error'])
 eb=[];bc=[]
 for k,l in enumerate([1,2,0]):
  mid=sum((adj[n][k]*yhat[n] for n in range(N)),Z)
  er=Z
  for n in range(N):
   erryn=sharp['normalized_linear_W_phase_bounds'][n+3]+(2*n+7)*mn(E0*(1/q)**(n+1), EH/(q*H**3)*(1/(q*H))**n)
   er+=adj[n][k].ab()*erryn
  er+=adjerrors[k]*Ynorm
  if k<2:
   mid=(mid-gl[l])*scale
   er=(er+sharp['normalized_linear_W_phase_bounds'][l]+(2*l+1)*q**(2-l)*mn(E0,EH*Hinv[l]))*scale
  else:mid=-mid
  er=ub(er);bc.append(mid);eb.append(er)
 rhs=[symr(c,e) for c,e in zip(bc,eb)]
 sol=[sum((invA[i][k]*rhs[k] for k in range(3)),Z) for i in range(3)]
 print('HYBRID_ERROR_E0_EH',E0.approx(),EH.approx(),flush=True)
 print('COMPLETE_ACTUAL_RHS_INTERVALS',[v.approx() for v in rhs],flush=True)
 print('COMPLETE_FROZEN_MODEL_CORRECTION_INTERVALS',[v.approx() for v in sol],flush=True)
 # Range certificate for the exact full correction, independent of diagnostic truncation.
 Xnorm=[ub(ar.maximum(*(cols[n][k].ab()*rho**n for n in range(N)))+errs[k]) for k in range(3)]
 kbound=ub(invG*Ynorm+(Xnorm[0]*sol[0].ab()+Xnorm[1]*sol[1].ab())/scale+Xnorm[2]*sol[2].ab())
 print('FULL_FROZEN_CORRECTION_BOUND',kbound.approx(),flush=True)
 import step_admissibility
 step=step_admissibility.run(ar,cst,cand,cols,errs,sol,sharp,invG,raw,old3)
 # Current nonlinear flux reduction, verified from the already constructed TRUE outer root.
 Hc_lo=al*v-(be*v*(uc-ucur)).ab();Hc_hi=al*v+(be*v*(uc-ucur)).ab()
 assert Hc_hi.hi<0
 rootLip=iv(raw['outer_trace']['corrected_root_lipschitz'])
 dp_lower=1-rootLip
 assert dp_lower.lo>I('0.99995').hi
 Ffrompositive=ub(2*(ucur*ucur+v*v).sqrt()/(-Hc_hi))
 report={'campaign_round':5,'status':'AUTHOR_CHECKED_PARTIAL_RESULT','matrix_is_current_geometry_DF':False,'operator_scope':'Complete frozen-sphere phase-jet preconditioner with source and fixed amplitude, all high rows, positive low rows 1,2; nonlinear row0 is handled separately by the proven positive-flux identity.',
 'input_identity':INPUT_IDENTITY,'frozen_u':uc.dump(),'actual_source_u':ucur.dump(),'inner_weight':rho.dump(),'source_increment_scaled_by':'1e17','amplitude_index':36,'finite_head_for_approximants_only':N,'complete_four_column_error_bounds':[x.dump() for x in errs],
 'border_matrix':[[x.dump() for x in row] for row in A],'border_determinant':determinant.dump(),'border_inverse_enclosure':[[x.dump() for x in row] for row in invA],'border_inverse_sup_norm':imax.dump(),
 'adjoint_functional_error_bounds':[x.dump() for x in adjerrors],'real_forcing_error':E0.dump(),'analytic_forcing_error':EH.dump(),'full_actual_border_rhs_center':[x.dump() for x in bc],'full_actual_border_rhs_error':[x.dump() for x in eb],'full_actual_border_rhs':[x.dump() for x in rhs],'full_model_delta_source_scaled_and_u':[x.dump() for x in sol],'full_model_inner_increment_norm_upper':kbound.dump(),
 'actual_flux_reduction':{'phase_multiplier_real_lower':Hc_lo.dump(),'phase_multiplier_real_upper':Hc_hi.dump(),'actual_radial_projection_derivative_lower':dp_lower.dump(),'full_F_C0_from_nonconstant_phase_C0_factor':Ffrompositive.dump(),'identity':'integral_(S2) (R_plus^2+|grad_S R_plus|^2) * P_u(U_r) * m dOmega=0; F=(u+i v)m.','all_positive_phase_coefficients_zero_iff_full_F_zero':True,'identity_requires_actual_inner_trace_zero':True},
 'proposed_update_admissibility':step,'structured_forcing_bound':sharp['raw'],'whole_high_forcing_norm':Ynorm.dump(),'current_DF_minus_preconditioner_certified':False,'nonlinear_post_step_F_zero':False,'geometry_step_applied':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 # Every decimal bound displayed in RESULT is checked by exact interval comparisons.
 assert sol[0].ab().hi<I('3.230317e-12').lo
 assert sol[1].ab().hi<I('2.096236e-13').lo
 assert sol[2].ab().hi<I('1.138828e-9').lo
 assert kbound.hi<I('2.738129e-10').lo
 assert sharp['whole_high_forcing_error'].hi<I('3.050241e-15').lo
 assert step['new_phase_root_in_original_real_tube_certified']
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=False);(out/'flux_border_certificate.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':
 if len(sys.argv)!=2: raise SystemExit('Usage: python certify_flux_border.py NEW_OUTPUT_DIRECTORY')
 main()
