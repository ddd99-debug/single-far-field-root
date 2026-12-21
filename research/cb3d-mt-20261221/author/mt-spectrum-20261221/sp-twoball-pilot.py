"""Truncated outgoing sphere expansion. Root scouting only."""
import numpy as np
from scipy.special import spherical_jn as j,spherical_yn as y,eval_legendre as p, roots_legendre as g
from scipy.optimize import root
def h(l,r):return j(l,r)+1j*y(l,r)
def solve(a,b,c,N=30):
 n=np.arange(N)
 t,w=g(2*N+4)
 P=(n[:,None]+.5)*w[None,:]*p(n[:,None],t[None,:])
 def transfer(a,b,c):
  # sphere center 0 relative +c
  z=a*t-c;r=np.sqrt(a*a+c*c-2*a*c*t)
  return P@(h(n,r[:,None])/h(n,b)*p(n,(z/r)[:,None]))
 A=transfer(a,b,c);B=transfer(b,a,-c)
 rhs=-(2*n+1)*1j**n
 V=rhs*j(n,a);W=rhs*j(n,b)*np.exp(1j*c)
 vb=np.linalg.solve(np.eye(N)-B@A,W-B@V)
 va=V-A@vb
 ca=va/h(n,a);cb=vb/h(n,b)
 def U(Y):
  x,z=Y
  r0=np.hypot(x,z);r1=np.hypot(x,z-c)
  return np.exp(1j*z)+(ca*h(n,r0[...,None])*p(n,(z/r0)[...,None])+cb*h(n,r1[...,None])*p(n,((z-c)/r1)[...,None])).sum(-1)
 return U
def trial(a,b,c,candidates=True,N=30):
 u=solve(a,b,c,N)
 X=np.arange(max(a,b)+.03,max(a,b)+4,.3)
 Z=np.r_[np.arange(-2,2.01,.35),np.arange(c-2,c+2.01,.35),np.arange(2,c-2,.45)]
 x,z=np.meshgrid(X,Z)
 mag=abs(u([x,z]));i,l=np.unravel_index(mag.argmin(),mag.shape)
 if mag.min()<.5 and candidates:
  def f(Y):
   w=u(Y);return [w.real,w.imag]
  best=None
  for q in np.argsort(mag.ravel())[:7]:
   i,l=np.unravel_index(q,mag.shape)
   sol=root(f,[X[l],Z[i]])
   if sol.success and max(abs(sol.fun))<1e-6 and (best is None or sol.x[0]>best[0]):best=sol.x
  if best is not None:return best[0]-max(a,b),*best,a,b,c
 return -1000,mag.min(),X[l],Z[i],a,b,c
if __name__=="__main__":
 best=[]
 for a in [1.5,2,2.5,3,3.5,4,4.5,5,6,7,8,9,10,12]:
  for gap in np.arange(.8,13.5,.4):
   r=trial(a,a,2*a+gap,N=int(a+19));best.append(r)
   if r[0]>0:print("found",r,flush=True)
  if a>2:print("progress",a,sorted(best,reverse=True)[:1],flush=True)
 print("top",sorted(best,reverse=True)[:6],flush=True)
