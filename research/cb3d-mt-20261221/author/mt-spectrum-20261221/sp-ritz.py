"""Rayleigh-Ritz diagnostic. Positive quadrature; no enclosure of interior gaps."""
import numpy as np
from scipy.special import eval_jacobi as Jac, roots_legendre as Leg
from scipy.linalg import eigvalsh
def diagnostic(p=4,nm=4,L=18,M=32,h0=None):
 sq,wq=Leg(L);t,wt=Leg(L);q=(1+sq)/2
 W=np.outer(wq/2,wt).reshape(L,L,1)*(2*np.pi/M)
 a=np.arange(M)*(2*np.pi/M)
 q,t,a=np.meshgrid(q,t,a,indexing='ij'); X=np.sqrt(1-q*q);Y=X*np.sin(a);Z=X*np.cos(a)
 if h0 is None:
  U=(Y+Z+Y*Z)/8;V=Y/8
  Uq= -q/(1-q*q)*(Y+Z+2*Y*Z)/8;Vq=-q/(1-q*q)*V
  Ua= (Z-Y+Z*Z-Y*Y)/8;Va=Z/8
 else:
  U=h0;V=0.;Uq=Vq=Ua=Va=0.
 w=q*q*U+t*q*(1+q*q*V)
 wq=2*q*U+q*q*Uq+t*(1+3*q*q*V+q**3*Vq)
 wt=q*(1+q*q*V)
 wa=q*q*Ua+t*q**3*Va
 r=4*np.exp(w)
 g=np.sqrt(W*wt*r)
 Fs=[]
 def J(n,x,a=0,b=0):
  return Jac(n,a,b,x),Jac(n-1,a+1,b+1,x)*(n+a+b+1)/2 if n>0 else 0.
 for m in range(nm+1):
  for me in ([1,-1] if m else [1]):
   u,ua=(np.cos(m*a),-m*np.sin(m*a)) if me>0 else (np.sin(m*a),m*np.cos(m*a))
   for i in range(p+1):
    f,fq=J(i,2*q-1,m,4)
    f,fq=f*q*q*X**m,2*fq*q*q*X**m+f*q*q*X**m*(2/q-m*q/(1-q*q))
    for j in range(p+1-i):
     e,et=J(j,t,2,2)
     e,et=e*(1-t*t),et*(1-t*t)-2*e*t
     G=f*et*u/wt
     Fs.append(np.stack([g*G,g*X*(fq*e*u-G*wq),g*(f*e*ua-G*wa)/X,g*r*f*e*u],axis=0).reshape(4,-1))
 F=np.array(Fs);del Fs
 A=sum(G@G.T for G in F[:,:3,:].transpose(1,0,2));B=F[:,3,:]@F[:,3,:].T
 print("dim",len(F),"shape",h0,"condition",np.linalg.cond(B),flush=True)
 print(eigvalsh(A,B,subset_by_index=[0,13]),flush=True)
if __name__=="__main__":
 for p in [3,5,7]:
  diagnostic(p,4,L=14+p,M=24)
