"""Exploratory oblique two-sphere scan. No error enclosure."""
import numpy as np
from scipy.special import spherical_jn as j,spherical_yn as y,roots_legendre as g
def h(l,r):return j(l,r)+1j*y(l,r)
def P(t,N):
 out=[]
 for m in range(N):
  if m==0:q=np.zeros_like(t)+np.sqrt(.5)
  else:q=-np.sqrt((m+.5)/m)*np.sqrt(np.maximum(0,1-t*t))*q
  v=[q];old=0;z=0
  for n in range(m+1,N):
   z2=np.sqrt((n*n-m*m)/(4*n*n-1))
   v.append((t*v[-1]-z*old)/z2)
   old=v[-2];z=z2
  out.append(np.stack(v,-1))
 return out
def solve(a,b,c,theta,N):
 n=np.arange(N)
 t,w=g(2*N+2)
 Q=P(t,N)
 def transfer(a,b,c):
  z=a*t-c;r=np.sqrt(a*a+c*c-2*a*c*t)
  mtx=h(n,r[:,None])/h(n,b)*w[:,None]
  return [q.T@(q2*mtx[:,m:]) for m,(q,q2) in enumerate(zip(Q,P(z/r,N)))]
 A=transfer(a,b,c);B=transfer(b,a,-c)
 rhs=-2*1j**n
 V=rhs*j(n,a);W=rhs*j(n,b)
 H=P(np.cos(theta),N)
 pairs=[]
 for m in range(N):
  F=V[m:,None]*H[m].T;G=W[m:,None]*H[m].T*np.exp(1j*c*np.cos(theta))
  vb=np.linalg.solve(np.eye(N-m)-B[m]@A[m],G-B[m]@F)
  va=F-A[m]@vb
  ca=va/h(n[m:],a)[:,None];cb=vb/h(n[m:],b)[:,None]
  pairs.append((ca,cb))
 def U(rho,z,phi):
  r0=np.hypot(rho,z);r1=np.hypot(rho,z-c)
  A=P(z/r0,N);B=P((z-c)/r1,N)
  h0=h(n,r0[...,None]);h1=h(n,r1[...,None])
  vv=[]
  for m,(ca,cb) in enumerate(pairs):
   f=(A[m]*h0[:,m:])@ca+(B[m]*h1[:,m:])@cb
   vv.append(f*(2 if m else 1))
  v=np.stack(vv,-1)@np.cos(np.outer(n,phi))
  u=np.exp(1j*(np.outer(z,np.cos(theta))[:,:,None]+np.outer(rho,np.sin(theta))[:,:,None]*np.cos(phi)[None,None,:]))+v
  return u
 return U
def trial(a,b,c,st=11,ph=23):
 theta=np.linspace(0,np.pi/2,st)
 phi=np.linspace(0,np.pi,ph)
 N=max(15,int(max(a,b)*1.45+11))
 U=solve(a,b,c,theta,N)
 r=np.arange(.2,1.5*max(a,b)+2,.5)
 z=np.arange(-.8*max(a,b),c+.8*max(a,b),.5)
 Z,R=np.meshgrid(z,r)
 keep=(np.hypot(R,Z)>a+.2)&(np.hypot(R,Z-c)>b+.2)
 R=R[keep];Z=Z[keep];x=R[:,None,None]*np.sin(phi)[None,None,:];y=R[:,None,None]*np.cos(phi)[None,None,:]
 z=Z[:,None,None]
 S=np.sin(theta)[None,:,None];C=np.cos(theta)[None,:,None]
 d=y*C-z*S
 D=np.hypot(x,np.maximum(0,np.maximum(d,-d-c*S)))-max(a,b)
 F=np.minimum(1,np.hypot(R,Z)-a)*np.minimum(1,np.hypot(R,Z-c)-b)
 A=abs(U(R,Z,phi))/F[:,None,None]
 A[D<.005]=np.inf
 i,l,k=np.unravel_index(A.argmin(),A.shape)
 return tuple(map(float,[A[i,l,k],D[i,l,k],a,b,c,theta[l],R[i],Z[i],phi[k]]))
if __name__=='__main__':
 best=[]
 for a in [2,3,4,5,6,7,8,9,10]:
  for gap in np.arange(.75,9.01,.5):
   t=trial(a,a,2*a+gap,11,23)
   best.append(t)
   if t[0]<.03: print('spot',t,flush=True)
  print('progress',a,min(best),flush=True)
 print('best',sorted(best)[:5])
