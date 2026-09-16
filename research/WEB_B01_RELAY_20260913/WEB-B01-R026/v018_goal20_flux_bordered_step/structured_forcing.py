"""Coefficient-aware uncertainty for the existing exact field, not a new PDE fit.
Separates the linear outgoing correction from quadratic root-motion errors.
"""
from fractions import Fraction as F
import importlib.util,json,math

def run(ar,P,raw,old3,cand,cst):
 I,C,S=ar.I,ar.C,ar.SCALE;Z=I(0)
 def iv(x):return I(int(x['lo_integer']),int(x['hi_integer']),raw=True)
 def ub(x):return I(x).upper()
 def cm(x):return ub(x.r.ab()+x.i.ab())
 def mn(a,b):return I(min(a.lo,b.lo),min(a.hi,b.hi),raw=True)
 a,b,q,al,be=[cst[k] for k in ['a','b','q','alpha','beta']]
 u=I(cand['unknowns'][64]);uc=I('1.545345');v=I('0.1');H=I('9.95');rho=I('1.002');d=I('.01')
 z=C(I(cand['unknowns'][65])/I('1e17'),I(cand['unknowns'][66])/I('1e17'))
 cabs=(u*u+v*v).sqrt();Lu=(1+u.ab()/v)/(-al)
 P3H=I(F(3,8))*H+I(F(5,8))*H**3
 HcH=(-al)*v+be*v*(uc-u).ab()*P3H
 Hc0=(-al)*v+be*v*(uc-u).ab()
 spec=importlib.util.spec_from_file_location('wtstruct',P/'inputs/weighted_trace_original.py');wt=importlib.util.module_from_spec(spec);spec.loader.exec_module(wt);wt.setup(ar,H)
 fp=raw['outer_trace']['candidate_residual_polynomial_imag']
 im=wt.P(list(map(int,fp['midpoint_integers'])),int(fp['global_weighted_l1_error_integer']))
 mp=im.scale(1/v);P3=wt.normalized_legendre(3).scale(H**3)
 gp=mp.scale(al*v)+(P3*mp).scale(be*v*(uc-u))
 oldp=raw['full_high_pre_correction']['whole_phase_weighted_polynomial']
 assert gp.a==list(map(int,oldp['midpoint_integers']))
 # Whole non-auxiliary first and second radial derivative bounds at b, using finite exact modes.
 MV=cand['M']+24
 pa=[ar.pol(n,a) for n in range(MV)];pb=[ar.pol(n,b) for n in range(MV)]
 jna=[];df=1
 for n in range(MV):
  if n:df*=2*n+1
  jna.append(a**n*ar.jnorm(n,a)/df)
 aa=[C(*x) for x in cand['outgoing_corrections']]
 ww=[(aa[n] if n<len(aa) else C())-z*ar.ipow(n)*(2*n+1)*jna[n] for n in range(MV)]
 # Additional real derivative bounds used only to test physical admissibility of the proposed full step.
 inner_n1=cm(z)
 for n in range(MV):
  dr=C(-1/a,1) if n==0 else (pa[n-1]/pa[n])*(a/(2*n-1))-C((n+1)/a)
  inner_n1+=cm(ww[n])*cm(dr)
 rin=a-d;rout=a+d
 y3a=((6*a*a-15).ab()+(a**3-15*a).ab())/(a**4)
 y3disk=(6*rout*rout+15+rout**3+15*rout)*ar.expi(d)/(rin**4)
 j3disk=rout**3/105*ar.expi(rout*rout/18)
 phi3disk=ub(j3disk*y3a+y3disk*jna[3].ab())
 delta=I('1e-6');rr=I(b.lo-delta.hi,b.hi+delta.hi,raw=True)
 pr=[ar.pol(n,rr) for n in range(MV)]
 nonaux0=cm(z);nonaux1=cm(z)
 for n in range(MV):
  pn=pr[n]/pa[n];power=(a/rr)**(n+1)
  dn=pn*C(-1/rr,1) if n==0 else (pr[n-1]/pa[n])*(rr/(2*n-1))-pn*((n+1)/rr)
  nonaux0+=cm(ww[n])*power*cm(pn)
  nonaux1+=cm(ww[n])*power*cm(dn)
 norms=[]
 for Hs in [I(1),H]:
  if Hs.hi==S:
   n1=cm(z);n2=cm(z)
  else:
   ep=2*ar.expi(b*(Hs+1/Hs)/2)
   n1=cm(z)*Hs*ep;n2=cm(z)*Hs**2*ep
  enh=[(pb[n]/pa[n])*q*(q*Hs)**n for n in range(MV)]
  for n in range(MV):
   der=enh[n]*C(-1/b,1) if n==0 else enh[n-1]*(a*Hs/(2*n-1))*(pa[n-1]/pa[n])-enh[n]*((n+1)/b)
   sec=der*(-2/b)+enh[n]*(n*(n+1)/b**2-1)
   n1+=cm(ww[n])*cm(der);n2+=cm(ww[n])*cm(sec)
  norms.append((ub(n1),ub(n2)))
 n10,n20=norms[0];n1H,n2H=norms[1]
 ot=raw['outer_trace'];r3=old3['outer_candidate_whole_root'];pc=old3['exact_dirichlet_correction']
 # Exact roots h0, h1 of candidate and true field, all on the same constant projection.
 hsH=iv(ot['corrected_root_shift_upper'])
 hpH=iv(ot['candidate_root_polynomial']['weighted_l1_upper'])+iv(ot['candidate_root_approximation_error'])+hsH
 hp0=I('1e-11')
 hs0=iv(old3['corrected_physical_outer']['distance_from_candidate_root_upper'])
 L0=iv(r3['root_fixed_point_lipschitz']);LH=iv(ot['candidate_root_lipschitz'])
 W0=iv(pc['outer_real_tube_field_upper']);W1=iv(pc['outer_real_tube_gradient_upper'])
 MH=iv(raw['paired_correction']['outer_weighted_field_bound']);Mfull=iv(ot['radial_cauchy_majorant'])
 Wdiff0=W1*hp0
 WdiffH=MH*(hpH/d)/(1-hpH/d)
 gammaH=(-al)+be*(u.ab()+v)*P3H
 T2=iv(old3['actual_phase_aligned_outer_root']['candidate_second_radial_derivative_bound'])
 dgamma0=n10+T2*hp0
 xx=hpH/d
 dgammaH=n1H+(2*gammaH/b+n2H)*hpH+Mfull/d*xx**2*(3-2*xx)/(1-xx)**2
 e_m0=be*(Lu*Wdiff0+L0*hs0)+dgamma0/v*hs0+Wdiff0/v
 e_mH=be*P3H*(Lu*WdiffH+LH*hsH)+dgammaH/v*hsH+WdiffH/v
 # Candidate polynomial/root uncertainty independent of the exact Dirichlet correction.
 # Old polynomials include arithmetic error; the whole radial remainder is restored explicitly.
 hr=iv(ot['root_ball_radius']);rr=hr/d
 rem=Mfull*rr**5/(1-rr)
 ecH=HcH/v*(2*rem+iv(ot['candidate_radial_derivative_norm'])*iv(ot['candidate_root_approximation_error']))+I(gp.e,raw=True)
 imp0=Z;gdrop0=Z;hip=I(1)
 for n,x in enumerate(fp['midpoint_integers']):
  imp0+=I(abs(int(x)),raw=True)*hip;hip/=H
 ec0=Hc0/v*(iv(r3['candidate_full_outer_trace_upper'])+imp0)+I(gp.e,raw=True)
 hip=I(1)
 for n,x in enumerate(gp.a):
  if n>=160:gdrop0+=I(abs(x),raw=True)*hip
  hip/=H
 gdropH=I(sum(map(abs,gp.a[160:])),raw=True)
 EH=ub(HcH*e_mH+ecH+gdropH)
 E0=ub(Hc0*e_m0+ec0+gdrop0)
 # Leading linear correction -[Hc/(alpha*v)] Im(gamma_u# W(b)) kept coefficientwise.
 Rrot=iv(raw['rotation_radius']);rs=iv(raw['small_sphere_evaluation']['observation_radius'])
 coeff=iv(raw['paired_correction']['Legendre_coefficient_prefactor'])
 rratio=rs/a;rat=rratio/Rrot;du=((be/al)*(uc-u)).ab()
 def wn(n):
  expfactor=mn(ar.expi(b),ar.expi(b*b/(n+1)))
  # q^(-n-1) times the bound for W_n(b); grouped to avoid finite precision underflow.
  return ub(mn((2*n+1)*W0*(1/q)**(n+1),coeff*(2*n+1)*expfactor*rratio*rat**n))
 ws=[wn(n) for n in range(235)]
 Qp={j:q**j for j in range(-6,14)}
 first=[]
 for l in range(231):
  first.append(ub((-al)*Qp[3]*ws[l]+be*cabs*sum((ar.M(l,r)*Qp[r-l+3]*ws[r] for r in range(max(0,l-3),l+4)),Z)))
 gw=[]
 for l in range(228):gw.append(ub(first[l]+du*sum((ar.M(l,r)*Qp[r-l]*first[r] for r in range(max(0,l-3),l+4)),Z)))
 # Full rho-norm of the structured high forcing, including all n beyond 220.
 enum=ub(ar.maximum(*(gw[n+3]*rho**n for n in range(220))))
 # For n>=220 every involved coefficient index is >=n-3. Positivity of the envelope gives the tail.
 t=rho*rat;assert t.hi<S
 nn=220
 tail=ub((1+4*du/q**3)*((-al)*q**3+4*be*cabs)*coeff*ar.expi(b*b/(nn-2))*rratio*(2*nn+19)*t**nn/rat**3)
 assert (t*(2*nn+21)/(2*nn+19)).hi<S
 ew=ub(ar.maximum(enum,tail))
 te=rho/(q*H);assert te.hi<S
 erest=ub(EH/(q*H**3)*(2/(1-te)+7))
 errnorm=ub(ew+erest)
 print('STRUCTURED_W_PHASE_NORM',ew.approx(),'ROOT_NONLINEAR_REMAINDER',(HcH*e_mH).approx(),flush=True)
 print('STRUCTURED_ERRORS_E0_EH',E0.approx(),EH.approx(),'FULL_HIGH_ERROR',errnorm.approx(),flush=True)
 return {'E0':E0,'EH':EH,'normalized_linear_W_phase_bounds':gw,'whole_high_forcing_error':errnorm,
 'step_data':{'inner_nonaux_radial_derivative':ub(inner_n1),'phi3_circle_majorant':phi3disk,'outer_nonaux_value_bound':ub(nonaux0),'outer_nonaux_derivative_bound':ub(nonaux1)},
 'raw':{'candidate_midpoints_unchanged':True,'nonaux_radial1_real':n10.dump(),'nonaux_radial1_weighted':n1H.dump(),'nonaux_radial2_weighted':n2H.dump(),'radial_derivative_delta_real':ub(dgamma0).dump(),'radial_derivative_delta_weighted':ub(dgammaH).dump(),'root_motion_nonlinear_error_real':ub(Hc0*e_m0).dump(),'root_motion_nonlinear_error_weighted':ub(HcH*e_mH).dump(),'candidate_and_truncation_error_real':ub(ec0+gdrop0).dump(),'candidate_and_truncation_error_weighted':ub(ecH+gdropH).dump(),'remainder_real':E0.dump(),'remainder_weighted':EH.dump(),'leading_outgoing_phase_high_rho_norm':ew.dump(),'all_high_remainder_rho_norm':erest.dump(),'complete_high_uncertainty_norm':errnorm.dump(),'normalized_linear_outgoing_phase_coefficient_bounds':[x.dump() for x in gw], 'formula':'g_true=Hc*mtilde-[Hc/(alpha*v)] Im_coeff(gamma_u# W(b))+Hc*e_m; mtilde=Im(Utilde at exact candidate Pu root)/v. Entire infinite layer field is bounded, not numerically integrated.'}}
