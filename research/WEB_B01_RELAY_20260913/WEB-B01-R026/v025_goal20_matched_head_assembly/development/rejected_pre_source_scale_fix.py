#!/usr/bin/env python3
"""Exploratory finite sections only. No interval/Fredholm acceptance claim."""
from pathlib import Path
import json, math, time, argparse
from fractions import Fraction
import numpy as np
import scipy.linalg as la
from numpy.polynomial.legendre import legval,legder

BASE=Path('/mnt/data/goal20_round12_work/r11/WEB_B01_RELAY_20260913/WEB-B01-R026/v024_goal20_same_phase_fredholm/inputs')
def load(n):return json.loads((BASE/n).read_text())
def num(x):
 if isinstance(x,dict):return float(Fraction(int(x['lo_integer'])+int(x['hi_integer']),2**(int(x.get('binary_scale',512))+1)))
 return float(Fraction(str(x)))
co=load('constants_original.json')['constants'];a,b,alpha,beta=[num(co[k]) for k in ['a','b','alpha','beta']];q=a/b;v=.1;uc=1.545345
can=load('candidate_M256_original.json');j=load('joint_fields_original.json')
kap=np.zeros(512);kap[:64]=list(map(float,can['unknowns'][:64]));kap+=np.array(list(map(num,j['geometry_center_rational'])))
u=float(can['unknowns'][64])+num(j['source_center_du_dx_dy'][0]);z=complex(float(can['unknowns'][65]),float(can['unknowns'][66]))+complex(*map(num,j['source_center_du_dx_dy'][1:]));c=u+1j*v
A=1.0003;K=A/a

def phi_tay(l,r0,ddelta):
 """Value and two radial derivatives, using exact zero initial data at a,b."""
 der=-1/a**2 if r0==a else (alpha if l==0 else beta)
 cf=np.zeros(26);cf[1]=der
 for n in range(24):cf[n+2]=-(2*r0*(n+1)**2*cf[n+1]+(n*(n+1)+r0*r0-l*(l+1))*cf[n]+(2*r0*cf[n-1] if n>=1 else 0)+(cf[n-2] if n>=2 else 0))/(r0*r0*(n+2)*(n+1))
 return tuple(np.polynomial.polynomial.polyval(ddelta,cf if d==0 else np.polynomial.polynomial.polyder(cf,d)) for d in range(3))

def stable_modes(r,w,M):
 """sqrt(n+.5) A^-n H_n(r)/H_n(a) P_n(x(w)), plus radial derivative.
       The radial derivative holds physical angle fixed. P_n scaled before multiplication.
 """
 r=np.asarray(r,dtype=complex);w=np.asarray(w,dtype=complex);Q=len(w)
 sr=np.empty((Q,M),complex);sa=np.empty(M,complex);lp=np.empty((Q,M),complex)
 sr[:,0]=np.exp(1j*r);sa[0]=np.exp(1j*a);lp[:,0]=1
 if M>1:
  sr[:,1]=np.exp(1j*r)*(1-1j*r);sa[1]=np.exp(1j*a)*(1-1j*a);lp[:,1]=(1+w**-2)/2
 for n in range(1,M-1):
  sr[:,n+1]=sr[:,n]-r*r/((2*n-1)*(2*n+1))*sr[:,n-1]
  sa[n+1]=sa[n]-a*a/((2*n-1)*(2*n+1))*sa[n-1]
  lp[:,n+1]=(2*n+1)/(n+1)*(1+w**-2)/2*lp[:,n]-n/(n+1)*w**-2*lp[:,n-1]
 nn=np.arange(M);factor=(a/r)[:,None]*(a*w/(A*r))[:,None]**nn[None,:]*np.sqrt(nn+.5)[None,:]*lp/sa
 modes=factor*sr
 srder=np.empty_like(sr);srder[:,0]=1j*sr[:,0]
 srder[:,1:]=r[:,None]/(2*nn[1:]-1)[None,:]*sr[:,:-1]
 dr=factor*(srder-(nn+1)[None,:]/r[:,None]*sr)
 # Physical angle derivative in scaled Legendre form.
 ld=np.zeros_like(lp)
 if M>1:ld[:,1]=1/w
 for n in range(1,M-1):
  ld[:,n+1]=(2*n+1)/(n+1)*(lp[:,n]/w+(1+w**-2)/2*ld[:,n])-n/(n+1)*w**-2*ld[:,n-1]
 mu_der=(a/r)[:,None]*(a*w/(A*r))[:,None]**nn[None,:]*np.sqrt(nn+.5)[None,:]*ld*sr/sa
 return modes,dr,mu_der

def positives(x,L):return np.fft.fft(x,axis=0)[:L]/len(x)
def natural(x):return np.conj(x[(-np.arange(len(x)))%len(x)])
def compR(x):return (x+natural(x))/2
def compI(x):return (x-natural(x))/(2j)
def pu(x):return (compR(x)-u/v*compI(x))/alpha
def qu(x,mu):return compI(x)/v-beta*(5*mu**3-3*mu)/2*pu(x)

def main(N,M,Q,out):
 start=time.time();theta=2*np.pi*np.arange(Q)/Q;zet=np.exp(1j*theta)
 w=A*zet
 for it in range(12):
  mu=(w+1/w)/2;R=a+legval(mu,kap);w=K*zet*R
 mu_i=(w+1/w)/2;Ri=a+legval(mu_i,kap)
 Ti,Di,_=stable_modes(Ri,w,M);Tif=positives(Ti,M)
 ph0=phi_tay(0,a,Ri-a);ph3=phi_tay(3,a,Ri-a);p3=(5*mu_i**3-3*mu_i)/2
 incs=np.stack([ph0[0],ph3[0]*p3,np.exp(1j*Ri*mu_i)],axis=1)
 sc=la.solve(Tif,-positives(incs,M))
 totalco=sc[:,0]+c*sc[:,1]+z*sc[:,2]
 br_i=ph0[1]+c*ph3[1]*p3+z*1j*mu_i*np.exp(1j*Ri*mu_i)+Di@totalco
 # geometry input = real Legendre polynomials scaled by A^n/sqrt(n+.5)
 from numpy.polynomial.legendre import legvander
 hb=legvander(mu_i,N-1)*np.sqrt(np.arange(N)+.5)/A**np.arange(N)
 vel=la.solve(Tif,-positives(br_i[:,None]*hb,M))
 # solve the moving phase outer root; delta retained separately for auxiliary exact cancellations
 delta=np.zeros(Q,complex)
 for it in range(6):
  ro=b+delta;wo=K*zet*ro;mu=(wo+1/wo)/2;p3=(5*mu**3-3*mu)/2;p3d=(15*mu**2-3)/2
  To,Do,Mo=stable_modes(ro,wo,M)
  p0=phi_tay(0,b,delta);p3r=phi_tay(3,b,delta)
  rem=z*np.exp(1j*ro*mu)+To@totalco
  remr=z*1j*mu*np.exp(1j*ro*mu)+Do@totalco
  remmu=z*1j*ro*np.exp(1j*ro*mu)+Mo@totalco
  Nr=p0[1]/alpha+pu(remr);Nmu=pu(remmu)
  N0=p0[0]/alpha+pu(rem)
  muR=(1-wo**-2)/2*K*zet
  change=N0/(Nr+Nmu*muR);delta-=change
 # accurate physical coefficients on new contour
 ro=b+delta;wo=K*zet*ro;mu=(wo+1/wo)/2;p3=(5*mu**3-3*mu)/2;p3d=(15*mu**2-3)/2
 To,Do,Mo=stable_modes(ro,wo,M);p0=phi_tay(0,b,delta);p3r=phi_tay(3,b,delta)
 rem=z*np.exp(1j*ro*mu)+To@totalco;remr=z*1j*mu*np.exp(1j*ro*mu)+Do@totalco;remmu=z*1j*ro*np.exp(1j*ro*mu)+Mo@totalco
 d=p0[1]/alpha+pu(remr)
 m=p3*(p3r[0]-beta/alpha*p0[0])+qu(rem,mu)
 mr=p3*(p3r[1]-beta/alpha*p0[1])+qu(remr,mu)
 Hc=alpha*v+beta*v*(uc-u)*p3
 # R_plus'=-N_mu/N_r; F^flat and g physical angular derivatives (Q has angular multiplier)
 hmu=-pu(remmu)/d
 m_mu=p3d*(p3r[0]-beta/alpha*p0[0])+compI(remmu)/v-beta*p3d*pu(rem)-beta*p3*pu(remmu)+mr*hmu
 gprime=beta*v*(uc-u)*p3d*m+Hc*m_mu
 chi=(wo-wo**-1)/2/(ro-(wo-wo**-1)/2*hmu)
 V=To@vel
 hplus=-pu(V)/d[:,None]
 # pu, qu need explicit axis broadcasting below
 QV=compI(V)/v-beta*p3[:,None]*pu(V)
 col=Hc[:,None]*QV+(Hc*mr+gprime*chi)[:,None]*hplus
 B=p3r[0]*p3+To@sc[:,1];P=np.exp(1j*ro*mu)+To@sc[:,2]
 sources=np.stack([B,P,1j*P],axis=1)
 hsrc=-pu(sources)/d[:,None];hsrc[:,0]+=m/(alpha*d)
 scol=Hc[:,None]*(compI(sources)/v-beta*p3[:,None]*pu(sources))+(Hc*mr+gprime*chi)[:,None]*hsrc
 scol[:,0]+=beta*p3*m*(Hc/alpha-v)
 # source scaling x,y 1e17, order u,x,y
 scol[:,1:]/=1e17
 Jcols=positives(np.concatenate([col,scol],axis=1),N+3)[1:N+3]
 leakage=float(np.max(np.abs(Jcols.imag)))
 J=Jcols.real
 amp=np.zeros(N+3);amp[36]=np.sqrt(36.5)/A**36
 J=np.vstack([J,amp])
 # normalized geometry coordinates J_minus(h) instead of coefficient basis
 Hmap=positives(hb,N).real
 Jin=J.copy();Jin[:,:N]=la.solve(Hmap.T,J[:,:N].T).T
 sv=la.svdvals(Jin)
 # columns equilibrated only diagnostic with named scaling
 norms=la.norm(Jin,axis=0);Je=Jin/norms
 sve=la.svdvals(Je)
 gf=positives(Hc*m,N+3)[1:N+3].real
 rhs=-np.r_[gf,0.]
 ans=la.solve(Jin,rhs)
 vals={"status":"EXPLORATORY_NOT_INTERVAL_CERTIFICATE","N_geometry":N,"M_outgoing":M,"Q_fourier":Q,"coordinate":"J_minus projected physical polynomials; source=(du,1e17 dx,1e17 dy)","a":a,"b":b,"u_surrogate":u,"z_surrogate":[z.real,z.imag],"phase_input_condition":float(np.linalg.cond(Hmap)),"inner_trace_matrix_condition":float(np.linalg.cond(Tif)),"imaginary_fourier_coefficient_leakage":leakage,"smallest_12_singular_values":list(map(float,sv[-12:])),"largest_singular_value":float(sv[0]),"equilibrated_smallest_12":list(map(float,sve[-12:])),"equilibrated_condition":float(sve[0]/sve[-1]),"source_step_unvalidated":[float(ans[N]),float(ans[N+1]/1e17),float(ans[N+2]/1e17)],"matrix_discrete_residual":float(la.norm(Jin@ans-rhs)),"positive_phase_projected_norm":float(la.norm(gf)),"root_correction_last":float(np.max(np.abs(change))),"shape_values_center_only":True,"outgoing_tail_validated":False,"compact_remainder_tail_validated":False,"new_F_zero":False,"seconds":time.time()-start}
 out.mkdir(parents=True,exist_ok=True);np.savez_compressed(out/'finite_section.npz',J=Jin,source_scaling=np.array([1.,1e17,1e17]),Hmap=Hmap,Tminus=Tif,singular_values=sv,step=ans,rhs=rhs,inner_trace_values=Ti,phase_inner_w=w,phase_outer_w=wo)
 (out/'diagnostic.json').write_text(json.dumps(vals,indent=2));print(json.dumps(vals,indent=2),flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--N',type=int,default=96);ap.add_argument('--M',type=int,default=192);ap.add_argument('--Q',type=int,default=2048);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();main(args.N,args.M,args.Q,args.out)
