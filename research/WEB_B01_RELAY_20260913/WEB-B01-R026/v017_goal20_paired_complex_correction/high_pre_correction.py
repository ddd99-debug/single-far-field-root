"""Enclose the entire high-phase forcing and certify the frozen high inverse in a paired weight.
The output is a norm certificate for a convergently defined full correction, not a nonlinear zero.
"""
from fractions import Fraction as F

def run(ar,wt,outer,const,oldcertificate,H,ucurrent):
 I,S=ar.I,ar.SCALE
 def iv(d):return I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
 def ub(x):return I(x).upper()
 a,b,alpha,beta,q=[iv(const[k]) for k in ['a','b','alpha','beta','q']]
 rho=I('1.002');uc=I('1.545345');v=I('0.1')
 pp=outer['candidate_residual_polynomial_imag']
 remainder=iv(outer['true_residual_error_from_saved_polynomial'])
 mpoly=wt.P([int(x) for x in pp['midpoint_integers']],int(pp['global_weighted_l1_error_integer'])).scale(1/v).add_error(remainder/v)
 P3=wt.normalized_legendre(3).scale(H**3)
 gpoly=mpoly.scale(alpha*v)+(P3*mpoly).scale(beta*v*(uc-ucurrent))
 # Every true original-source outer root has F=(u+i/10)m, m real. No gamma multiplier overestimate.
 D=160
 dropped=ub(I(sum(map(abs,gpoly.a[D:]))+gpoly.e,raw=True))
 t=rho/(q*H);assert t.hi<S
 transfer=ub((2/(1-t)+7)/(q*H**3))
 err=ub(transfer*dropped)
 tp=[I(1)];hp=[I(1)]
 for i in range(D+1):tp.append(tp[-1]*t);hp.append(hp[-1]/H)
 ys=[I(0) for _ in range(D-3)]
 coeffs=[[F(1)],[F(0),F(1)]]
 for m in range(D):
  if m>=2:
   prev=coeffs[-1];pprev=coeffs[-2];cur=[F(0)]*(m+1)
   for j,c in enumerate(prev):
    cur[j+1]+=2*c*F(j+1,2*j+1)
    if j:cur[j-1]+=2*c*F(j,2*j+1)
   for j,c in enumerate(pprev):cur[j]-=c
   coeffs.append(cur)
  row=coeffs[m];gm=I(gpoly.a[m] if m<len(gpoly.a) else 0,raw=True)
  if gm.lo==gm.hi==0:continue
  for l in range(3,len(row)):
   if row[l]:ys[l-3]+=gm*I(row[l])*tp[l-3]*hp[m-l]/(q*H**3)
 known=ub(ar.maximum(*[y.ab() for y in ys]));norm=ub(known+err)
 eh=iv(oldcertificate['head_preconditioned_error']);et=iv(oldcertificate['infinite_tail_preconditioned_error']);rn=iv(oldcertificate['preconditioner_norm'])
 contraction=ub(ar.maximum(eh*rho**127,et*rho**3));assert contraction.hi<S
 rnorm=ub(rn*rho**127);inverse=ub(rnorm/(1-contraction))
 kbound=ub(inverse*norm)
 # A strict coefficient witness for the CURRENT true root, not merely the candidate field.
 n=67
 re=outer['candidate_residual_polynomial_real'];mid=int(re['midpoint_integers'][n]);pe=I(int(re['global_weighted_l1_error_integer']),raw=True)
 er=ub(pe+remainder);wit=I(mid-er.hi,mid+er.hi,raw=True)
 assert wit.hi<0
 print('TRUE_COEFFICIENT_WITNESS',wit.approx(),flush=True)
 print('HIGH_WEIGHT_INVERSE',inverse.approx(),'FORCING_KNOWN',known.approx(),'FORCING_ERROR',err.approx(),'FULL_KAPPA_CORRECTION_BOUND',kbound.approx(),flush=True)
 return {'frozen_linearization_u':uc.dump(),'inner_Legendre_weight':rho.dump(),'source_phase_identity':'Im(gamma_uc# F_true)=[alpha*v+beta*v*(uc-u_current)*P3]m_true; F_true=(u_current+i*v)m_true','whole_phase_weighted_polynomial':gpoly.dump(),'finite_Chebyshev_conversion_prefix':D,'normalized_high_forcing_weighted_prefix':[y.dump() for y in ys],'infinite_forcing_error_upper':err.dump(),'whole_high_forcing_norm_upper':norm.dump(),'weighted_preconditioned_error':contraction.dump(),'weighted_preconditioner_norm':rnorm.dump(),'full_frozen_high_inverse_norm':inverse.dump(),'full_inner_precorrection_norm_upper':kbound.dump(),'full_correction_definition':'kappa=sum_{j>=0}(I-R*G(uc))^j R*y_true, in the rho-weighted coefficient space; all low rows retained as three controls','matrix_series_terms_numerically_evaluated':False,'current_true_outer_coefficient_witness':{'basis':'Chebyshev_T','index':n,'quantity':'H^67 times real Chebyshev coefficient of the true corrected field on its exact constant-projection root','interval':wit.dump(),'strictly_nonzero':True},'all_low_controls_zero_certified':False,'current_geometry_DF_inverse_certified':False,'nonlinear_corrected_geometry_claimed':False}
