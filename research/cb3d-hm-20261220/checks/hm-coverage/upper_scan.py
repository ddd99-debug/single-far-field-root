"""Upper-half graph pole searches. Exploratory double precision; no certificates."""
from pathlib import Path
import sys,os
for key in ["OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"]: os.environ[key]="1"
sys.path.append('../ht-20261220-deps')
import numpy as np
import scipy.linalg as la
import scipy.optimize as opt
import json,time
root=Path(__file__).resolve().parent
for folder in [root,root.parent/"hm-20261220",root.parent]:
 if (folder/"oblique_probe.py").exists():
  sys.path.insert(0,str(folder))
  break
import oblique_probe as op
def roots(l):
 a=[1.+0j]
 for n in range(1,l+1):
  a.append(a[-1]*(-2j/n)*((l-n+1)/(2*l-n+1)))
 return np.roots(a[::-1])
def approx(block,pencil,L=14):
 K,M,F=pencil
 R=block.R;l=block.l
 K=K+R*(F.T@(F*(l+1)[:,None]))
 mask=l<=L
 low=l[mask];F=F[mask]
 poles=np.concatenate([roots(j)/R for j in low])
 if np.any(poles.imag>=0):raise ValueError("bad Hankel root")
 G=F.repeat(low,axis=0)
 n,m=K.shape[0],G.shape[0]
 B=np.zeros((2*n+m,2*n+m),dtype=complex)
 B[:n,n:2*n]=np.eye(n)
 B[n:2*n]=la.solve(M,np.hstack([K,-1j*R*R*(F.T@F),-R*G.T]),assume_a='pos',check_finite=False)
 B[2*n:,n:2*n]=G
 B[2*n:,2*n:]=np.diag(poles)
 return la.eigvals(B,check_finite=False,overwrite_a=True)
def newton(block,pencil,k0,limit=8):
 k=k0; steps=[]
 for i in range(limit):
  A=block.mat(k,pencil); eps=1e-5
  d=(block.mat(k+eps,pencil)-block.mat(k-eps,pencil))/(2*eps)
  z=1/np.trace(la.solve(A,d,check_finite=False))
  steps.append([k.real,k.imag,abs(z)])
  k-=z
  if abs(z)<1e-9 or abs(z)>2:break
 return steps
def scan(profile,p=6,m=0,L=13,cap=11):
 op.graph=profile
 b=op.Block(p,m)
 pencil=b.pencil(0)
 v=approx(b,pencil,L)
 v=v[(v.imag>-0.35)&(v.real>0.01)&(v.real<cap)]
 return [[float(z.real),float(z.imag)] for z in v[np.argsort(-v.imag)]]
def shape(h,power=2,c=0.0,d=0.0):
 def graph(r,*args):
  a=1-r*r
  return (-.5*a+h*a**power+c*a*a*r*r+d*a**3*r*r,
              r-2*power*h*r*a**(power-1)+c*(2*r*a*a-4*r**3*a)+d*(2*r*a**3-6*r**3*a*a))
 return graph
if __name__=="__main__":
 out=root/"upper-scan.jsonl"
 with out.open("w",encoding="utf8") as fp:
  for m in [0,1,2]:
   for power in [2,3,5]:
    for h in [.56,.85,1.2,1.6,2,2.5,3,4,6]:
     a=scan(shape(h,power),m=m)
     print(json.dumps(dict(h=h,power=power,m=m,points=a)),file=fp,flush=True)
     if a and a[0][1]>0:print(h,power,m,a[:3],flush=True)
