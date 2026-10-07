import math,cmath,json
from pathlib import Path

def leg(x,N):
 p=[1.,x]
 for n in range(1,N):p.append(((2*n+1)*x*p[-1]-n*p[-2])/(n+1))
 return p[:N+1]

def gauss(N):
 xs=[];ws=[]
 for i in range(1,N+1):
  x=math.cos(math.pi*(i-.25)/(N+.5))
  for _ in range(20):
   pp=leg(x,N);dp=N*(x*pp[N]-pp[N-1])/(x*x-1);dx=pp[N]/dp;x-=dx
   if abs(dx)<2e-16:break
  pp=leg(x,N);dp=N*(x*pp[N]-pp[N-1])/(x*x-1)
  xs.append(x);ws.append(2/((1-x*x)*dp*dp))
 return xs,ws

def jn(n,z):
 fac=1.
 for t in range(n):fac*=z/(2*t+3)
 term=1.;s=1.
 for m in range(1,180):
  term*=-z*z/(2*m*(2*n+2*m+1));s+=term
  if abs(term)<1e-18*max(1,abs(s)):break
 return fac*s

def qrsolve(A,b):
 N=len(A[0]);R=[[0.]*N for _ in range(N)];Qv=[]
 for j in range(N):
  v=[row[j] for row in A]
  for repeat in range(2):
   for i,q in enumerate(Qv):
    r=sum(qi*vi for qi,vi in zip(q,v));R[i][j]+=r
    v=[vi-r*qi for vi,qi in zip(v,q)]
  R[j][j]=math.sqrt(sum(vi*vi for vi in v))
  if R[j][j]<1e-12:raise ValueError('rank threshold '+str(j))
  Qv.append([vi/R[j][j] for vi in v])
 rhs=[sum(qi*bi for qi,bi in zip(q,b)) for q in Qv];sol=[0.]*N
 for i in range(N-1,-1,-1):sol[i]=(rhs[i]-sum(R[i][j]*sol[j] for j in range(i+1,N)))/R[i][i]
 return sol,min(abs(R[i][i]) for i in range(N))

def qrcomplex(A,b):
 nc=len(A[0]);R=[[0j]*nc for _ in range(nc)];qq=[]
 for j in range(nc):
  v=[row[j] for row in A]
  for repeat in range(2):
   for i,q in enumerate(qq):
    r=sum(qi.conjugate()*vi for qi,vi in zip(q,v));R[i][j]+=r
    v=[vi-r*qi for vi,qi in zip(v,q)]
  R[j][j]=math.sqrt(sum(abs(vi)**2 for vi in v))
  if abs(R[j][j])<1e-13:raise ValueError('rank threshold '+str(j))
  qq.append([vi/R[j][j] for vi in v])
 rhs=[sum(qi.conjugate()*bi for qi,bi in zip(q,b)) for q in qq];sol=[0j]*nc
 for i in range(nc-1,-1,-1):sol[i]=(rhs[i]-sum(R[i][j]*sol[j] for j in range(i+1,nc)))/R[i][i]
 return sol,min(abs(R[i][i]) for i in range(nc))

def hankels(r,nn):
 yn=[-math.cos(r)/r,-math.cos(r)/r**2-math.sin(r)/r]
 for n in range(1,nn):yn.append((2*n+1)/r*yn[-1]-yn[-2])
 return [complex(jn(n,r),yn[n]) for n in range(nn+1)]

def factor(A):
 nc=len(A[0]);R=[[0j]*nc for _ in range(nc)];qq=[]
 for j in range(nc):
  v=[row[j] for row in A]
  for repeat in range(2):
   for i,q in enumerate(qq):
    z=sum(qi.conjugate()*vi for qi,vi in zip(q,v));R[i][j]+=z;v=[vi-z*qi for vi,qi in zip(v,q)]
  R[j][j]=math.sqrt(sum(abs(vi)**2 for vi in v))
  if abs(R[j][j])<1e-13:raise ValueError('rank threshold')
  qq.append([vi/R[j][j] for vi in v])
 return qq,R

def rhs_solve(qr,b):
 qq,R=qr;nc=len(R);rhs=[sum(qi.conjugate()*bi for qi,bi in zip(q,b)) for q in qq];co=[0j]*nc
 for i in range(nc-1,-1,-1):co[i]=(rhs[i]-sum(R[i][j]*co[j] for j in range(i+1,nc)))/R[i][i]
 return co
