"""Exploratory primary-pressure grid of a separated two-sphere model. No error enclosure."""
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
 h0=h(n,a);j0=j(n,a)
 k=1j/(a*a*j0*h0)
 amp=[k[m:,None]*h0[m:,None]*u for m,(u,v) in enumerate(pairs)]
 def q(t,phi):
  Y=P(t,N)
  v=np.stack([(1 if m==0 else 2)*(Y[m]@Q) for m,Q in enumerate(amp)],-1)
  return v@np.cos(np.outer(n,phi))
 return q

from scipy.optimize import root
def pressure(a,b,gap,sgn=1,N=0,x0=0):
 c=a+b+gap
 S=(a/np.sqrt(2)-x0)/c;C=sgn*np.sqrt(1-S*S)
 t=(C+S)/np.sqrt(2)
 Q=solve(a,b,c,np.array([np.arccos(C)]),N or int(max(a,b)*1.3+12))
 return Q(np.array([t]),np.array([0 if (S-C)*S>0 else np.pi]))[0,0,0]
def grid(a,sgn,bs,ds,frac):
 arr=np.array([[pressure(a,b,d,sgn,x0=b+frac) for d in ds] for b in bs])
 R=arr[1:]/arr[:-1]
 M=np.angle(R[:,1:])+np.angle(arr[1:,:-1]/arr[1:,1:])-np.angle(R[:,:-1])-np.angle(arr[:-1,:-1]/arr[:-1,1:])
 print('grid',a,sgn,frac,'min',abs(arr).min(),'arg',np.unravel_index(abs(arr).argmin(),arr.shape),flush=True)
 for i,l in zip(*np.where(abs(M)>2)):
  def f(w):
   v=pressure(a,*w,sgn,27,x0=w[0]+frac)
   return [v.real,v.imag]
  try:r=root(f,[bs[i],ds[l]])
  except:continue
  if r.success:print(r.x,flush=True)

if __name__=="__main__":
 a=4.55
 for w in ([4,2.9],[5.1,5.9],[5.7,9]):
  def f(w):
   v=pressure(a,*w,1,30,x0=0)
   return [v.real,v.imag]
  t=root(f,w)
  print("shared sphere trial",a,t.x,t.fun,t.success)
 for frac in [.05,2.]:
  for sign in [1,-1]:
   grid(4.55,sign,np.arange(.8,13,.6),np.arange(.35,12,.47),frac)
