import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
from dyadic_interval import *
import numpy as np,time,json
from pathlib import Path
ROOT=Path(__file__).parent
def rawI(v):return {"lo":str(v.lo),"hi":str(v.hi),"denominator_power_of_two":1024}
def rawC(v):return {"real":rawI(v.re),"imag":rawI(v.im)}

def point(z):
 w=asC(complex(z));assert w.re.lo==w.re.hi and w.im.lo==w.im.hi
 return (w.re.lo,w.im.lo)

def pdot(row,vec):
 # Point dyadics times complex intervals; raw products are summed exactly before outward division.
 lr=hr=li=hi=0
 for (u,v),w in zip(row,vec):
  if u>=0:urlo=u*w.re.lo;urhi=u*w.re.hi;uilo=u*w.im.lo;uihi=u*w.im.hi
  else:urlo=u*w.re.hi;urhi=u*w.re.lo;uilo=u*w.im.hi;uihi=u*w.im.lo
  if v>=0:vrlo=v*w.re.lo;vrhi=v*w.re.hi;vilo=v*w.im.lo;vihi=v*w.im.hi
  else:vrlo=v*w.re.hi;vrhi=v*w.re.lo;vilo=v*w.im.hi;vihi=v*w.im.lo
  lr+=urlo-vihi;hr+=urhi-vilo;li+=uilo+vrlo;hi+=uihi+vrhi
 return C(I(lr//Q,-((-hr)//Q),raw=True),I(li//Q,-((-hi)//Q),raw=True))

def imatvec(A,v):return [sum((x*y for x,y in zip(row,v)),C()) for row in A]
def pmatvec(A,v):return [pdot(row,v) for row in A]
def posmatvec(E,z):return [-((-sum(a*b for a,b in zip(row,z)))//Q) for row in E]

def enclose_solution(A,f,x0,Rp,E,e,K=24):
 xc=[asC(complex(v)) for v in x0]
 residual=[x-y for x,y in zip(f,imatvec(A,xc))]
 d=[v.abs1up() for v in pmatvec(Rp,residual)]
 z=d.copy();term=d.copy()
 for step in range(1,K):
  term=posmatvec(E,term);z=[x+y for x,y in zip(z,term)]
 ee=I(e,e,raw=True);dd=I(max(d),max(d),raw=True)
 remainder=(ee**K*dd/(1-ee)).hi
 z=[v+remainder for v in z]
 return [v+C(I(-r,r,raw=True),I(-r,r,raw=True)) for v,r in zip(xc,z)],z

def make(R,N):
 T,Td,j,h,rt=translation(R,N);n=N+1;dim=2*n
 assert j[0].lo>I(Fraction(1,24)).hi and all(v.lo>0 for v in j)
 A=[[C(int(i==l)) for l in range(dim)] for i in range(dim)]
 Ad=[[C() for l in range(dim)] for i in range(dim)]
 for i in range(n):
  for l in range(n):
   A[i][l+n]=T[i][l];A[i+n][l]=T[i][l]*((-1)**(i+l))
   Ad[i][l+n]=Td[i][l];Ad[i+n][l]=Td[i][l]*((-1)**(i+l))
 v=[rt[l]*j[l]*i_pow(l) for l in range(n)];ex=expi(R)
 f=[-z for z in v]+[-ex*z for z in v]
 fd=[C() for z in v]+[C(0,-1)*ex*z for z in v]
 D=[C(0,1)/(9*j[l]*h[l]) for l in range(n)]
 return A,Ad,f,fd,D,rt

def exact_tail_sums(N,t,p):
 # Rational infinite sum of polynomial weight using finite differences of (2(N+1+j)+1)^p.
 vals=[(2*(N+1+j)+1)**p for j in range(p+1)]
 s=Fraction(0)
 for k in range(p+1):
  s+=vals[0]*t**k/(1-t)**(k+1)
  vals=[vals[j+1]-vals[j] for j in range(len(vals)-1)]
 return t**(N+1)*s

def scalar_tail_certificate(N,Rmin,M,betanorm):
 a=Fraction(3);b=Fraction(87,20);s=Rmin-a;saux=Rmin-b
 # Certify ||B||<3 by finite exact Hankel-modulus ratios plus the explicit exp bound 3^5.
 def modulus_sq(x,l):
  return sum(Fraction(factorial(2*n)*factorial(l+n),2**(2*n)*factorial(n)**2*factorial(l-n))/x**(2*n+2) for n in range(l+1))
 hs2=sum(Fraction(2*l+1)*modulus_sq(saux,l)/modulus_sq(a,l) for l in range(41))
 hs2+=3**10*(a/saux)**2*exact_tail_sums(40,(a/saux)**2,1)
 assert hs2<9 and saux<5 and s<6
 gamma=1-b*b/(2*(2*N+5));rho=a/b
 assert gamma>0 and 0<a<b<Rmin-a and saux>a
 out=I(3*rho**(N+1)/gamma)
 inp=I(3**6*a/s)*(I(exact_tail_sums(N,(a/s)**2,1))).sqrt()
 E=out+inp
 assert (I(M)*E).hi<Q
 # Plane-wave tail using |j_l(3)|<=3^l/(2l+1)!!. Ratio of squared weighted terms decreases.
 l=N+1;df=mathprod(range(1,2*l+2,2));t0=Fraction((2*l+1)*3**(2*l),df*df)
 ratio=Fraction(9,(2*l+1)*(2*l+3))
 ftail=I(2*t0/(1-ratio)).sqrt()
 db=I(M)/(1-I(M)*E)*(out*I(betanorm)+ftail)
 assert (I(betanorm)+db).hi<3*Q
 kappa2=Fraction(64) # |D_0|=1/sin(3)<8, checked by j_0(3)>1/24.
 for l in range(1,N+1):
  gam=1-Fraction(9,2*(2*l+3));kappa2+=Fraction((2*l+1)**3,9)/gam**2
 kappa=I(kappa2).sqrt()
 qlow=kappa*db
 qhigh=I(exact_tail_sums(N,rho*rho,3)).sqrt()/(3*I(gamma))*10
 err=qlow+qhigh
 print('EXACT_TAIL',{'B_HS_squared_upper_float':float(hs2),'out':str(out),'in':str(inp),'kappa':str(kappa),'beta_error':str(db),'q_low_error':str(qlow),'q_high_error':str(qhigh),'q_error':str(err)},flush=True)
 assert err.hi<I(Fraction(1,10000000)).lo # exact uniform physical |q-q_N| < 1e-7
 tailraw={"B_HS_squared":rawI(I(hs2)),"gamma":str(gamma),"out":rawI(out),"in":rawI(inp),"M_E":rawI(I(M)*E),"beta_error":rawI(db),"kappa":rawI(kappa),"q_low_error":rawI(qlow),"q_high_error":rawI(qhigh),"q_total_error":rawI(err),"asserted_q_error": "1/10000000"}
 (ROOT/"certificate_tail_exact.json").write_text(json.dumps(tailraw,indent=2))
 return Fraction(1,10000000)
def mathprod(it):
 r=1
 for x in it:r*=x
 return r

if __name__=='__main__':
 N=80;g0=Fraction('2.710564338967');m0=Fraction('.7894904058377');eps=Fraction(1,100000)
 assert eps>0 and g0-eps>0 and -1<m0-eps<m0+eps<1
 R0=6+g0;Rbox=I(R0-eps,R0+eps);mubox=I(m0-eps,m0+eps)
 t=time.time();print('START exact interval certificate N=',N,'R=',Rbox,'mu=',mubox,flush=True)
 A,Ad,f,fd,D,rt=make(Rbox,N);print('made interval matrix',time.time()-t,flush=True)
 Ac,Adc,fc,fdc,Dc,rtc=make(I(R0),N);print('made center interval matrix',time.time()-t,flush=True)
 Af=np.array([[v.midcomplex() for v in row] for row in Ac]);ff=np.array([v.midcomplex() for v in fc]);Rf=np.linalg.inv(Af)
 Rp=[[point(z) for z in row] for row in Rf];dim=len(A);cols=list(zip(*A))
 Ec=[]
 for i in range(dim):
  Ec.append([C(int(i==j))-pdot(Rp[i],cols[j]) for j in range(dim)])
  if i%32==0:print('inverse residual row',i,time.time()-t,flush=True)
 E=[[z.abs1up() for z in row] for row in Ec];e=max(sum(row) for row in E)
 ef=I(sum(v*v for row in E for v in row),sum(v*v for row in E for v in row),raw=True)/Q
 ef=ef.sqrt()
 rf=I(sum(u*u+v*v for row in Rp for u,v in row),sum(u*u+v*v for row in Rp for u,v in row),raw=True)/Q
 rf=rf.sqrt()
 print('INVERSE_CERT','E_infty=',e/Q,'E_Frob=',ef,'R_Frob=',rf,flush=True)
 assert e<Q and ef.hi<Q
 M=rf/(1-ef);print('finite inverse bound',M,flush=True)
 assert M.hi<16*Q
 x0=np.linalg.solve(Af,ff)
 beta,z=enclose_solution(A,f,x0,Rp,E,e)
 bnorm=sum((v.abs2() for v in beta),I()).sqrt();print('beta_norm',bnorm,flush=True);assert bnorm.hi<2*Q
 betac,zc=enclose_solution(Ac,fc,x0,Rp,E,e)
 Admid=np.array([[v.midcomplex() for v in row] for row in Adc]);fdmid=np.array([v.midcomplex() for v in fdc]);xp0=np.linalg.solve(Af,fdmid-Admid@x0)
 rhsprime=[x-y for x,y in zip(fd,imatvec(Ad,beta))]
 betap,zp=enclose_solution(A,rhsprime,xp0,Rp,E,e)
 P,DP=legendre(mubox,N);Pc,DPc=legendre(I(m0),N)
 qg=sum((D[l]*rt[l]*P[l]*betap[l] for l in range(N+1)),C())
 qm=sum((D[l]*rt[l]*DP[l]*beta[l] for l in range(N+1)),C())
 qc=sum((Dc[l]*rtc[l]*Pc[l]*betac[l] for l in range(N+1)),C())
 print('FINITE_Q_CENTER',qc,flush=True);print('FINITE_JACOBIAN_g',qg,'mu',qm,flush=True)
 J=np.array([[qg.re.midfloat(),qm.re.midfloat()],[qg.im.midfloat(),qm.im.midfloat()]])
 C0=np.linalg.inv(J);Ci=[[I(Fraction(float(v))) for v in row] for row in C0]
 JI=[[qg.re,qm.re],[qg.im,qm.im]]
 Bj=[[I(int(i==j))-sum((Ci[i][k]*JI[k][j] for k in range(2)),I()) for j in range(2)] for i in range(2)]
 c=max(sum(v.absup() for v in row) for row in Bj)
 print('NEWTON_DERIVATIVE_ROWS',Bj,'row_inf=',c/Q,flush=True)
 assert c<Q
 detC=Ci[0][0]*Ci[1][1]-Ci[0][1]*Ci[1][0]
 assert detC.hi<0 or detC.lo>0
 qerror=scalar_tail_certificate(N,R0-eps,16,2)
 qcvec=[qc.re,qc.im]
 mapping=[]
 for i in range(2):
  center=sum((Ci[i][k]*qcvec[k] for k in range(2)),I())
  rownorm=sum(v.absup() for v in Ci[i])
  deviation=I(center.absup(),center.absup(),raw=True)+I(eps)*I(c,c,raw=True)+I(qerror)*I(rownorm,rownorm,raw=True)
  mapping.append(deviation)
 print('BROUWER_MAPPING_DEVIATION',mapping,'radius=',float(eps),flush=True)
 assert all(v.hi<I(eps).lo for v in mapping)
 core={"N":N,"Q":str(Q),"g0":str(g0),"mu0":str(m0),"halfwidth":str(eps),"R_interval":rawI(Rbox),"mu_interval":rawI(mubox),"inverse_E_infty":rawI(I(e,e,raw=True)),"inverse_E_Frobenius":rawI(ef),"inverse_R_Frobenius":rawI(rf),"finite_inverse_bound":rawI(M),"beta_norm":rawI(bnorm),"q_center":rawC(qc),"q_R":rawC(qg),"q_mu":rawC(qm),"C0":[[rawI(v) for v in row] for row in Ci],"C0_det":rawI(detC),"newton_matrix":[[rawI(v) for v in row] for row in Bj],"newton_row_norm":rawI(I(c,c,raw=True)),"mapping_deviations":[rawI(v) for v in mapping],"passed":True}
 (ROOT/"certificate_core_exact.json").write_text(json.dumps(core,indent=2))
 print('EXACT_DYADIC_CERTIFICATE_PASS',time.time()-t,flush=True)
 print('Exists g in [',g0-eps,',',g0+eps,'] and mu in [',m0-eps,',',m0+eps,'] with physical q(g,mu)=0, conditional on the complete analytic lemmas documented in CERTIFICATE_PROOF.md.',flush=True)



