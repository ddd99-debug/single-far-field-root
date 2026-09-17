#!/usr/bin/env python3
"""Numerical predictor only, not a certificate of an infinite-dimensional physical zero.
Original Helmholtz source and outgoing ansatz retained; finite inner collocation and
outer full nonlinear scalar elimination using the constant Bezout projection.
"""
from __future__ import annotations
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import argparse,json,time
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.linalg import lu_factor,lu_solve

def leg(x,n):
 p=[mp.mpf(1)]
 if n>1:p.append(x)
 for k in range(1,n-1):p.append(((2*k+1)*x*p[-1]-k*p[-2])/(k+1))
 return p

def gauss(n):
 guess,_=np.polynomial.legendre.leggauss(n); xs=[];ws=[]
 for g in guess:
  x=mp.mpf(float(g))
  for _ in range(12):
   p=leg(x,n+1);d=n*(x*p[n]-p[n-1])/(x*x-1);dx=p[n]/d;x-=dx
   if abs(dx)<mp.eps*8:break
  p=leg(x,n+1);d=n*(x*p[n]-p[n-1])/(x*x-1)
  xs.append(x);ws.append(2/((1-x*x)*d*d))
 return xs,ws

def solve(A,B,tol=None):
 if tol is None:tol=mp.mpf(10)**(-mp.mp.dps+25)
 isc=any(mp.im(x) for x in A) or any(mp.im(x) for x in B)
 conv=complex if isc else lambda x:float(mp.re(x))
 fac=lu_factor(np.array([[conv(A[i,j]) for j in range(A.cols)] for i in range(A.rows)]))
 xd=lu_solve(fac,np.array([[conv(B[i,j]) for j in range(B.cols)] for i in range(B.rows)]))
 X=mp.matrix([[mp.mpc(x) if isc else mp.mpf(x) for x in row] for row in xd]);hist=[]
 norm=max([abs(x) for x in B]+[mp.mpf(1)])
 for _ in range(16):
  R=B-A*X;err=max(abs(x) for x in R);hist.append(mp.nstr(err,8))
  if err<tol*norm:return X,hist
  dd=lu_solve(fac,np.array([[conv(R[i,j]) for j in range(R.cols)] for i in range(R.rows)]))
  for i in range(X.rows):
   for j in range(X.cols):X[i,j]+=mp.mpc(dd[i,j]) if isc else mp.mpf(dd[i,j])
 raise ArithmeticError('refinement failure '+str(hist))

class Model:
 def __init__(self,N,M,Q):
  self.N=N;self.M=M;self.Q=Q;self.MV=M+24;self.scale=mp.mpf('1e17');self.v=mp.mpf('.1')
  T=(-15+mp.sqrt(160*mp.pi**2-375))/4;self.a=-mp.pi+mp.sqrt(mp.pi**2+T);self.b=self.a+2*mp.pi;self.q=self.a/self.b;self.alpha=-1/(self.a*self.b)
  self.Ha=self.hankel(self.a,self.MV)[0]
  self.ja=[mp.sqrt(mp.pi/(2*self.a))*mp.besselj(n+mp.mpf('.5'),self.a) for n in range(self.MV)]
  self.sv=[(2*n+1)*mp.j**n*self.ja[n] for n in range(self.MV)]
  self.xi,self.wi=gauss(M);self.xo,self.wo=gauss(Q)
  self.Pi=[leg(x,max(self.MV,N)) for x in self.xi];self.Po=[leg(x,max(self.MV,N+4)) for x in self.xo]
  self.proj=mp.matrix([[mp.mpf(2*l+1)/2*self.wo[i]*self.Po[i][l] for i in range(Q)] for l in range(N+4)])
  self.scales=[self.alpha*self.v*self.q**(2-l) for l in range(1,N+3)]
  print('MODEL_READY',N,M,Q,'dps',mp.mp.dps,flush=True)
 @staticmethod
 def hankel(r,n):
  hs=[-mp.j*mp.exp(mp.j*r)/r]
  if n>1:hs.append(-mp.exp(mp.j*r)*(r+mp.j)/(r*r))
  for l in range(1,n-1):hs.append((2*l+1)/r*hs[-1]-hs[-2])
  ds=[-hs[1] if n>1 else hs[0]*(mp.j-1/r)]
  ds += [hs[l-1]-(l+1)/r*hs[l] for l in range(1,n)]
  return hs,ds
 def base(self,r,mu,P,u,z):
  H,Hr=self.hankel(r,self.MV)
  bs=[H[n]/self.Ha[n]*P[n] for n in range(self.M)];br=[Hr[n]/self.Ha[n]*P[n] for n in range(self.M)]
  ph=[];phr=[]
  for n in [0,3]:
   ph.append(mp.re(H[n])*mp.im(self.Ha[n])-mp.im(H[n])*self.ja[n])
   phr.append(mp.re(Hr[n])*mp.im(self.Ha[n])-mp.im(Hr[n])*self.ja[n])
  plane=mp.exp(mp.j*r*mu)
  V=plane-mp.fsum(self.sv[n]*(H[n]/self.Ha[n])*P[n] for n in range(self.MV))
  Vr=mp.j*mu*plane-mp.fsum(self.sv[n]*(Hr[n]/self.Ha[n])*P[n] for n in range(self.MV))
  c=u+mp.j*self.v
  return ph[0]+c*ph[1]*P[3]+z*V,phr[0]+c*phr[1]*P[3]+z*Vr,ph[1]*P[3],V,bs,br
 def evaluate(self,x,amp,jac=True):
  N=self.N;M=self.M;Q=self.Q;kk=x[:N];u=x[N];z=(x[N+1]+mp.j*x[N+2])/self.scale
  mat=mp.matrix(M,M);rhs=mp.matrix(M,1);ins=[]
  for i,mu in enumerate(self.xi):
   r=self.a+mp.fsum(kk[n]*self.Pi[i][n] for n in range(N))
   if r<=self.a/2:raise ValueError('inner radius left region')
   val=self.base(r,mu,self.Pi[i],u,z);ins.append(val);rhs[i]=-val[0]
   for n in range(M):mat[i,n]=val[4][n]
  av,his=solve(mat,rhs);aa=list(av);ad=None
  if jac:
   drhs=mp.matrix(M,N+3)
   for i,val in enumerate(ins):
    Ur=val[1]+mp.fsum(aa[n]*val[5][n] for n in range(M))
    for n in range(N):drhs[i,n]=-Ur*self.Pi[i][n]
    drhs[i,N]=-val[2];drhs[i,N+1]=-val[3]/self.scale;drhs[i,N+2]=-mp.j*val[3]/self.scale
   ad,dhis=solve(mat,drhs)
  vals=[];hos=[];dv=mp.matrix(Q,N+3) if jac else None;maxreal=mp.mpf(0)
  for i,mu in enumerate(self.xo):
   h=mp.mpf(0)
   for it in range(12):
    val=self.base(self.b+h,mu,self.Po[i],u,z)
    U=val[0]+mp.fsum(aa[n]*val[4][n] for n in range(M));Ur=val[1]+mp.fsum(aa[n]*val[5][n] for n in range(M))
    rp=(mp.re(U)-u/self.v*mp.im(U))/self.alpha;drp=(mp.re(Ur)-u/self.v*mp.im(Ur))/self.alpha
    if abs(drp)<mp.mpf('.1'):raise ValueError('outer scalar derivative too small')
    dh=-rp/drp
    if abs(dh)<mp.mpf(10)**(-mp.mp.dps+25):break
    h+=dh
    if abs(h)>mp.mpf('.1'):raise ValueError('outer root outside tube')
   else:raise ArithmeticError('outer root did not converge')
   maxreal=max(maxreal,abs(rp));hos.append(h);vals.append(mp.im(U)/self.v)
   if jac:
    for j in range(N+3):
     Up=mp.fsum(val[4][n]*ad[n,j] for n in range(M))
     if j==N:Up+=val[2]
     if j==N+1:Up+=val[3]/self.scale
     if j==N+2:Up+=mp.j*val[3]/self.scale
     Rp=(mp.re(Up)-u/self.v*mp.im(Up))/self.alpha
     if j==N:Rp-=mp.im(U)/(self.alpha*self.v)
     hp=-Rp/drp;dv[i,j]=mp.im(Up+Ur*hp)/self.v
  cs=self.proj*mp.matrix(vals);res=mp.matrix(N+3,1)
  for l in range(1,N+3):res[l-1]=self.scales[l-1]*cs[l]
  res[N+2]=kk[36]-amp;J=None
  if jac:
   d=self.proj*dv;J=mp.matrix(N+3,N+3)
   for l in range(1,N+3):
    for j in range(N+3):J[l-1,j]=self.scales[l-1]*d[l,j]
   J[N+2,36]=1
  diag={'u':mp.nstr(u,60),'z':[mp.nstr(mp.re(z),60),mp.nstr(mp.im(z),60)],'amplitude':mp.nstr(amp,40),
        'normalized_residual':mp.nstr(max(abs(v) for v in res),20),'omitted_phase_zero':mp.nstr(cs[0],30),
        'next_phase_mode':mp.nstr(cs[N+3],30),'outer_scalar_error':mp.nstr(maxreal,10),'outer_sample_max':mp.nstr(max(abs(v) for v in hos),30),
        'finite_inner_solve_residual':his,'full_physical_zero_certified':False}
  return res,J,diag,aa,hos
 def initial(self,amp,path):
  j=json.loads(Path(path).read_text());C=[[mp.mpf(s) for s in row] for row in j['C'][0]]
  z=mp.mpc(1,-C[0][0]/C[0][1]);z/=abs(z)
  kk=[mp.mpf(row[0])*mp.re(z)+mp.mpf(row[1])*mp.im(z) for row in j['X'][0][:self.N]];fac=amp/kk[36]
  return [fac*k for k in kk]+[mp.mpf(j['u0']),fac*mp.re(z)*self.scale,fac*mp.im(z)*self.scale]

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--N',type=int,default=48);ap.add_argument('--M',type=int,default=72);ap.add_argument('--Q',type=int,default=160);ap.add_argument('--dps',type=int,default=110)
 ap.add_argument('--eval-only',action='store_true');ap.add_argument('--amplitude',default='1e-10');ap.add_argument('--inputs',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--maxiter',type=int,default=2)
 args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=False);mp.mp.dps=args.dps;model=Model(args.N,args.M,args.Q);amp=mp.mpf(args.amplitude)
 if args.resume:
  old=json.loads(args.resume.read_text());ox=[mp.mpf(v) for v in old.get('next_unknowns',old['unknowns'])]
  oldamp=mp.mpf(old['amplitude']); oldN=old['N']; x=model.initial(oldamp,args.inputs)
  for jj in range(min(oldN,args.N)):x[jj]=ox[jj]
  x[args.N:args.N+3]=ox[oldN:oldN+3]
  if oldamp!=amp:
   for j in list(range(args.N))+[args.N+1,args.N+2]:x[j]*=amp/oldamp
 else:x=model.initial(amp,args.inputs)
 logs=[]
 for it in range(args.maxiter):
  start=time.time();res,J,diag,aa,hos=model.evaluate(x,amp,not args.eval_only);diag['seconds']=time.time()-start;logs.append(diag)
  print('ITER',it,'u',diag['u'][:24],'z',diag['z'],'res',diag['normalized_residual'],'sec',diag['seconds'],flush=True)
  norm=max(abs(v) for v in res);ok=norm<abs(amp)*mp.mpf('1e-25')
  state={'amplitude':args.amplitude,'unknowns':[mp.nstr(v,args.dps) for v in x],
   'outgoing_corrections':[[mp.nstr(mp.re(v),args.dps),mp.nstr(mp.im(v),args.dps)] for v in aa],
   'outer_nodes':[mp.nstr(v,args.dps) for v in model.xo],'outer_displacements':[mp.nstr(v,args.dps) for v in hos],
   'diagnostic':diag,'N':args.N,'M':args.M,'Q':args.Q,'dps':args.dps,'finite_system_converged':ok,'full_physical_zero_certified':False}
  if not ok and not args.eval_only:
   for i in range(J.rows):J[i,args.N]/=abs(amp)
   step,hist=solve(J,-res,mp.mpf('1e-65'));step[args.N]/=abs(amp)
   damping=min(mp.mpf(1),mp.mpf('.25')/abs(step[args.N])) if abs(step[args.N])>2 else mp.mpf(1)
   state['step_u']=mp.nstr(step[args.N],30);state['step_residuals']=hist;state['damping']=mp.nstr(damping,30)
   state['next_unknowns']=[mp.nstr(x[j]+damping*step[j],args.dps) for j in range(len(x))]
   print('STEP du',state['step_u'],'maxk',mp.nstr(max(abs(step[j]) for j in range(args.N)),15),'damp',state['damping'],flush=True)
  path=args.out/f'state_{it:03}.json';path.write_text(json.dumps(state,ensure_ascii=False,indent=2));(args.out/'iterations.json').write_text(json.dumps(logs,ensure_ascii=False,indent=2))
  if ok or args.eval_only:break
  x=[mp.mpf(v) for v in state['next_unknowns']]
 print('END no infinite-tail or full-nonlinear certificate claimed',flush=True)
if __name__=='__main__':main()
