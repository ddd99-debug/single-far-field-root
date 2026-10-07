import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np, math, json, time
from pathlib import Path
ROOT=Path(__file__).parent

def leg(mu,N):
    mu=np.asarray(mu); P=np.empty(mu.shape+(N+1,)); D=np.empty_like(P)
    P[...,0]=1.;D[...,0]=0.
    if N:
        P[...,1]=mu;D[...,1]=1.
    for l in range(1,N):
        P[...,l+1]=((2*l+1)*mu*P[...,l]-l*P[...,l-1])/(l+1)
        D[...,l+1]=((2*l+1)*(P[...,l]+mu*D[...,l])-l*D[...,l-1])/(l+1)
    return P,D

def hankel(r,N):
    r=np.asarray(r); h=np.empty(r.shape+(N+1,),complex); hp=np.empty_like(h)
    h[...,0]=-1j*np.exp(1j*r)/r
    if N: h[...,1]=-np.exp(1j*r)*(1+1j/r)/r
    if N==0:hp[...,0]=h[...,0]*(1j-1/r)
    else:
      hp[...,0]=-h[...,1]
      for l in range(1,N):h[...,l+1]=(2*l+1)/r*h[...,l]-h[...,l-1]
      for l in range(1,N+1):hp[...,l]=h[...,l-1]-(l+1)/r*h[...,l]
    return h,hp

class TwoBall:
 def __init__(self,a1,a2,gap,N=20,M=None):
    self.a=np.array([a1,a2]);self.c=np.array([0.,a1+a2+gap]);self.N=N
    M=M or 2*N+12
    mu,w=np.polynomial.legendre.leggauss(M);P,_=leg(mu,N)
    proj=((2*np.arange(N+1)+1)/2)[:,None]*P.T*w
    self.ha=np.array([hankel(a,N)[0] for a in self.a])
    mat=np.eye(2*(N+1),dtype=complex);rhs=np.empty(2*(N+1),complex)
    for i in [0,1]:
      j=1-i;delta=self.c[i]-self.c[j];a=self.a[i]
      r=np.sqrt(a*a+delta*delta+2*a*delta*mu);mj=(a*mu+delta)/r
      cross=hankel(r,N)[0]/self.ha[j]*leg(mj,N)[0]
      si=slice(i*(N+1),(i+1)*(N+1));sj=slice(j*(N+1),(j+1)*(N+1))
      mat[si,sj]=proj@cross
      rhs[si]=-proj@np.exp(1j*(self.c[i]+a*mu))
    self.b=np.linalg.solve(mat,rhs).reshape(2,N+1)
 def field(self,i,mu,radius=None):
    mu=np.asarray(mu);a=self.a[i] if radius is None else radius
    z=self.c[i]+a*mu;u=np.exp(1j*z)
    for j in [0,1]:
      delta=self.c[i]-self.c[j]
      r=np.sqrt(a*a+delta*delta+2*a*delta*mu);mj=(a*mu+delta)/r
      u+=np.sum(self.b[j]*hankel(r,self.N)[0]/self.ha[j]*leg(mj,self.N)[0],axis=-1)
    return u
 def q(self,i,mu):
    mu=np.asarray(mu);a=self.a[i];q=1j*mu*np.exp(1j*(self.c[i]+a*mu))
    for j in [0,1]:
      delta=self.c[i]-self.c[j]
      r=np.sqrt(a*a+delta*delta+2*a*delta*mu);mj=(a*mu+delta)/r
      eta=(a+delta*mu)/r;mdot=(mu-mj*eta)/r
      h,hp=hankel(r,self.N);P,D=leg(mj,self.N)
      q+=np.sum(self.b[j]/self.ha[j]*(hp*P*eta[...,None]+h*D*mdot[...,None]),axis=-1)
    return q
 def normalized_q(self,i,mu):
    return self.q(i,mu)*np.exp(-1j*(self.c[i]+self.a[i]*np.asarray(mu)))

def root(a1,a2,gap,mu,i,N=20):
  for it in range(25):
    if not .025<gap<30 or not -.999999<mu<.999999:return None
    obj=TwoBall(a1,a2,gap,N);f=obj.normalized_q(i,mu)
    eg=1e-4;em=1e-5
    fg=(TwoBall(a1,a2,gap+eg,N).normalized_q(i,mu)-TwoBall(a1,a2,gap-eg,N).normalized_q(i,mu))/(2*eg)
    fm=(obj.normalized_q(i,mu+em)-obj.normalized_q(i,mu-em))/(2*em)
    jac=np.array([[fg.real,fm.real],[fg.imag,fm.imag]])
    try:step=np.linalg.solve(jac,[f.real,f.imag])
    except np.linalg.LinAlgError:return None
    if max(abs(step))<2e-13 and abs(f)<2e-13:return (float(gap),float(mu),float(abs(f)),float(np.linalg.det(jac)),it)
    step/=max(1,abs(step[0])/1.,abs(step[1])/.15)
    gap-=step[0];mu-=step[1]
  return None

if __name__=='__main__':
  t=time.time();records=[]
  for a1,a2 in [(1,1),(2,2),(3,3),(5,5),(.5,2),(2,.5),(1,3),(3,1)]:
    gaps=np.linspace(.15,15,151);mus=np.linspace(-.99,.99,201)
    Q=np.empty((2,len(gaps),len(mus)),complex)
    for gi,g in enumerate(gaps):
      obj=TwoBall(a1,a2,g,N=22)
      for i in [0,1]: Q[i,gi]=obj.normalized_q(i,mus)
    for i in [0,1]:
      q=Q[i];angles=np.angle(q)
      wrap=lambda v:(v+np.pi)%(2*np.pi)-np.pi
      winding=wrap(angles[1:,:-1]-angles[:-1,:-1])+wrap(angles[1:,1:]-angles[1:,:-1])+wrap(angles[:-1,1:]-angles[1:,1:])+wrap(angles[:-1,:-1]-angles[:-1,1:])
      inds=np.argwhere(abs(winding)>np.pi)
      print('GRID',a1,a2,'ball',i,'winding cells',len(inds),'minabs',float(abs(q).min()),'elapsed',time.time()-t,flush=True)
      for gi,mi in inds:
        r=root(a1,a2,(gaps[gi]+gaps[gi+1])/2,(mus[mi]+mus[mi+1])/2,i,N=22)
        if r:
          rec={'a1':a1,'a2':a2,'ball':i,'N':22,'root':r}
          if all(not (s['a1']==a1 and s['a2']==a2 and s['ball']==i and abs(s['root'][0]-r[0])<1e-5 and abs(s['root'][1]-r[1])<1e-5) for s in records):
            records.append(rec);print('ROOT',rec,flush=True)
            (ROOT/'roots_diagnostic.json').write_text(json.dumps(records,indent=2))
  (ROOT/'roots_diagnostic.json').write_text(json.dumps(records,indent=2))
  print('DONE',len(records),time.time()-t,flush=True)

