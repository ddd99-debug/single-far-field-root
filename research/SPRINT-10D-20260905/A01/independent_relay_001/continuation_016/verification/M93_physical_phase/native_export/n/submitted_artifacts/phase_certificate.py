from derivative_budget import *

def second_legendre(mu,N):
 p,dp=legendre(mu,N);dd=[I(0)]
 if N:dd.append(I(0))
 for l in range(1,N):
  z=((2*l+1)*(2*dp[l]+mu*dd[l])-l*dd[l-1])/(l+1)
  bd=I(w2(l+1))
  dd.append(I(max(z.lo,-bd.hi),min(z.hi,bd.hi),raw=True))
 return p,dp,dd

if __name__=='__main__':
 N=80;g0=Fraction('2.710564338967');m0=Fraction('.7894904058377');eps=Fraction(1,100000)
 assert eps>0 and g0-eps>0 and -1<m0-eps<m0+eps<1
 R0=6+g0;Rbox=I(R0-eps,R0+eps);mubox=I(m0-eps,m0+eps)
 tstart=time.time();print('START PHYSICAL PHASE CERTIFICATE',N,Rbox,mubox,flush=True)
 A,Ad,f,fd,D,rt=make(Rbox,N);print('made interval matrix',time.time()-tstart,flush=True)
 Ac,Adc,fc,fdc,Dc,rtc=make(I(R0),N);print('made center interval matrix',time.time()-tstart,flush=True)
 Af=np.array([[v.midcomplex() for v in row] for row in Ac]);ff=np.array([v.midcomplex() for v in fc]);Rf=np.linalg.inv(Af)
 Rp=[[point(z) for z in row] for row in Rf];dim=len(A);cols=list(zip(*A));Ec=[]
 for i in range(dim):
  Ec.append([C(int(i==j))-pdot(Rp[i],cols[j]) for j in range(dim)])
  if i%32==0:print('inverse residual row',i,time.time()-tstart,flush=True)
 E=[[z.abs1up() for z in row] for row in Ec];e=max(sum(row) for row in E)
 esum=sum(v*v for row in E for v in row);ef=(I(esum,esum,raw=True)/Q).sqrt()
 rsum=sum(u*u+v*v for row in Rp for u,v in row);rf=(I(rsum,rsum,raw=True)/Q).sqrt()
 assert e<Q and ef.hi<Q
 M=rf/(1-ef);assert M.hi<16*Q
 x0=np.linalg.solve(Af,ff);beta,z=enclose_solution(A,f,x0,Rp,E,e)
 bnorm=sum((v.abs2() for v in beta),I()).sqrt();assert bnorm.hi<2*Q
 print('INVERSE_AND_BETA',M,bnorm,flush=True)
 # Recheck the analytic B_HS<3, positive denominators, and whole-system scalar bridge.
 scalar_tail_certificate(N,R0-eps,16,2)
 budgets=derivative_budgets(N)
 def fromraw(v):return I(int(v['lo']),int(v['hi']),raw=True)
 e1=Fraction(1,10000);e2=Fraction(1,10)
 assert fromraw(budgets['mu']['total']).hi<I(e1).lo
 assert fromraw(budgets['mumu']['total']).hi<I(e2).lo
 p,dp,ddp=second_legendre(mubox,N)
 q1N=sum((D[l]*rt[l]*dp[l]*beta[l] for l in range(N+1)),C())
 q2N=sum((D[l]*rt[l]*ddp[l]*beta[l] for l in range(N+1)),C())
 q1=q1N+C(I(-e1,e1),I(-e1,e1))
 q2=q2N+C(I(-e2,e2),I(-e2,e2))
 phase=q2.im*q1.re-q2.re*q1.im
 norm2=q1.abs2();assert norm2.lo>0
 ratio=phase/norm2
 print('FINITE_Q_MU',q1N,flush=True);print('FINITE_Q_MUMU',q2N,flush=True)
 print('PHYSICAL_Q_MU',q1,flush=True);print('PHYSICAL_Q_MUMU',q2,flush=True)
 print('PHYSICAL_Q_MU_NORM_SQUARED',norm2,flush=True)
 print('PHYSICAL_IM_Q2_CONJ_Q1',phase,flush=True)
 print('PHYSICAL_IM_Q2_OVER_Q1',ratio,flush=True)
 assert q1.im.hi<-2*Q
 assert phase.lo>0 and ratio.lo>0
 data={'N':N,'Q':str(Q),'g0':str(g0),'mu0':str(m0),'halfwidth':str(eps),'R_box':rawI(Rbox),'mu_box':rawI(mubox),'inverse_bound':rawI(M),'inverse_residual_infty':rawI(I(e,e,raw=True)),'inverse_residual_Frobenius':rawI(ef),'beta_norm':rawI(bnorm),'derivative_budgets':budgets,'inflation_mu':str(e1),'inflation_mumu':str(e2),'q_mu_finite':rawC(q1N),'q_mumu_finite':rawC(q2N),'q_mu_physical':rawC(q1),'q_mumu_physical':rawC(q2),'q_mu_norm_squared':rawI(norm2),'phase':rawI(phase),'imag_ratio':rawI(ratio),'passed':True}
 (ROOT/'phase_certificate_exact.json').write_text(json.dumps(data,indent=2))
 print('EXACT_DYADIC_PHASE_CERTIFICATE_PASS',time.time()-tstart,flush=True)
 print('Uniform over the full real parameter box: q_mu != 0 and Im(q_mumu/q_mu)>0. Applying the separately proved smooth spherical second-wall theorem at any true q=0 in this box excludes all nearby exterior zeros except the original wall. No global uniqueness assertion.',flush=True)

