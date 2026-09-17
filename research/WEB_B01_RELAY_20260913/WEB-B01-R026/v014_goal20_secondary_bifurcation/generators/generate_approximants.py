import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import mpmath as mp
import numpy as np
from scipy.linalg import lu_factor,lu_solve
import json
mp.mp.dps=100
T=(-15+mp.sqrt(160*mp.pi**2-375))/4
a=-mp.pi+mp.sqrt(mp.pi**2+T);b=a+2*mp.pi;q=a/b;s0=-1/a**2;al=-1/(a*b);v=mp.mpf('.1')

def mult(n):
 d={}
 data=[(n-3,5*n*(n-1)*(n-2),2*(2*n-3)*(2*n-1)*(2*n+1)),(n-1,3*n*(n-1)*(n+1),2*(2*n-3)*(2*n+1)*(2*n+3)),(n+1,3*n*(n+1)*(n+2),2*(2*n-1)*(2*n+1)*(2*n+5)),(n+3,5*(n+1)*(n+2)*(n+3),2*(2*n+1)*(2*n+3)*(2*n+5))]
 for l,num,den in data:
  if l>=0 and num: d[l]=mp.mpf(num)/den
 return d

def M(l,n): return mult(n).get(l,mp.mpf(0))
def pol(n,x):
 term=mp.mpc(1);ss=term
 for j in range(1,n+1):
  term*=(-1j*x)/j*(2*(n-j+1))/mp.mpf(2*n-j+1)
  ss+=term
 return ss

def jfun(n,x):
 term=mp.mpf(1);ss=term
 for r in range(1,160):
  term*= -x*x/(2*r*(2*n+2*r+1));ss+=term
  if abs(term)<mp.mpf('1e-105') and r>20:break
 df=mp.factorial(2*n+1)/(2**n*mp.factorial(n))
 return x**n/df*ss

def build(N):
 es=[pol(n,b)/pol(n,a) for n in range(N+13)]
 es[0]=1
 be=-1/(b*b*q**4*es[3].real)
 es[3]=es[3].real
 V=[]
 for n,er in enumerate(es):
  x=(2*n+1)*1j**n*(jfun(n,b)-jfun(n,a)*q**(n+1)*er)
  V.append(x if n not in [0,3] else mp.mpc(0))
 coeff=[];scoeff=[]
 for l in range(N+6):
  row={}
  for j in range(max(0,l-6),min(N+9,l+7)):
   m=M(l,j);el=es[l];ej=es[j]
   mjm=sum(M(l,r)*q**(r-l+3)*es[r].imag*M(r,j) for r in range(max(0,l-3),l+4))
   c0=s0*(v*m*(al*q**3*el.real-be*q**(j-l+3)*ej.real)+(al*q**3*el.imag if l==j else 0)+be*v*v*mjm)
   c1=s0*m*(al*q**3*el.imag+be*q**(j-l+3)*ej.imag)
   c2=s0*be*mjm
   if c0 or c1 or c2:row[j]=[c0,c1,c2]
  coeff.append(row)
  mv=sum(M(l,r)*V[r] for r in range(max(0,l-3),l+4))
  c0=(al*V[l]-1j*v*be*mv)/q**(l-2);c1=be*mv/q**(l-2)
  scoeff.append([[c0.imag,c0.real],[c1.imag,c1.real]])
 return coeff,scoeff,be

def valrow(row,u,j):
 vs=row.get(j,[mp.mpf(0)]*3)
 return vs[0]+u*vs[1]+u*u*vs[2]

class Centre:
 def __init__(self,N,u0,degree):
  self.N=N;self.u=mp.mpf(u0);self.coeff,self.src,self.be=build(N)
  self.G=[{j:valrow(row,self.u,j) for j in row if j<N} for row in self.coeff[3:3+N]]
  self.G1=[{j:row[j][1]+2*self.u*row[j][2] for j in row if j<N} for row in self.coeff[3:3+N]]
  self.G2=[{j:row[j][2] for j in row if j<N} for row in self.coeff[3:3+N]]
  AD=np.zeros((N,N))
  for i,row in enumerate(self.G):
   for j,vv in row.items():AD[i,j]=float(vv)
  self.lu=lu_factor(AD)
  self.X=[]
  for k in range(degree+1):
   rhs=[[mp.mpf(0)]*2 for _ in range(N)]
   for i in range(N):
    for m in range(2):
     if k==0:rhs[i][m]=self.src[i+3][0][m]+self.u*self.src[i+3][1][m]
     if k==1:rhs[i][m]=self.src[i+3][1][m]
     if k>=1:rhs[i][m]-=sum(vv*self.X[k-1][j][m] for j,vv in self.G1[i].items())
     if k>=2:rhs[i][m]-=sum(vv*self.X[k-2][j][m] for j,vv in self.G2[i].items())
   self.X.append(self.solve(rhs))
  self.C=[]
  for k in range(degree+3):
   row=[]
   for l in [1,2]:
    entry=[]
    for m in range(2):
     y=mp.mpf(0)
     if k==0:y=self.src[l][0][m]+self.u*self.src[l][1][m]
     if k==1:y=self.src[l][1][m]
     for j,vv in self.coeff[l].items():
      if j>=N:continue
      if k<len(self.X):y-=valrow(self.coeff[l],self.u,j)*self.X[k][j][m]
      if 0<=k-1<len(self.X):y-=(vv[1]+2*self.u*vv[2])*self.X[k-1][j][m]
      if 0<=k-2<len(self.X):y-=vv[2]*self.X[k-2][j][m]
     entry.append(y)
    row.append(entry)
   self.C.append(row)
 def solve(self,rhs):
  XD=lu_solve(self.lu,np.array([[float(vv) for vv in r] for r in rhs]))
  X=[[mp.mpf(float(vv)) for vv in r] for r in XD]
  for _ in range(9):
   R=[[rhs[i][m]-sum(vv*X[j][m] for j,vv in row.items()) for m in range(2)] for i,row in enumerate(self.G)]
   DD=lu_solve(self.lu,np.array([[float(vv) for vv in r] for r in R]))
   for i in range(self.N):
    for m in range(2):X[i][m]+=mp.mpf(float(DD[i,m]))
   if max(abs(vv) for r in R for vv in r)<mp.mpf('1e-75'):break
  return X
 def eval(self,u):
  d=mp.mpf(u)-self.u
  return [[sum(cc[i][j]*d**k for k,cc in enumerate(self.C)) for j in range(2)] for i in range(2)]
 def det(self,u):
  C=self.eval(u);return C[0][0]*C[1][1]-C[0][1]*C[1][0]
 def export(self,path):
  with open(path,'w') as f:json.dump({'N':self.N,'u0':str(self.u),'X':[[[mp.nstr(x,95) for x in r] for r in xx] for xx in self.X],'C':[[[mp.nstr(x,95) for x in r] for r in cc] for cc in self.C]},f,indent=2)


if __name__=='__main__':
 import argparse
 from pathlib import Path
 ap=argparse.ArgumentParser(description='Nonrigorous approximation generator; verify its outputs separately.')
 ap.add_argument('--out',type=Path,required=True)
 args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
 if (args.out/'approximants_200.json').exists() or (args.out/'preconditioner_128.json').exists():
  raise FileExistsError('Choose a new output directory')
 cen=Centre(200,'1.545345',6)
 cen.export(args.out/'approximants_200.json')
 G=np.array([[float(valrow(cen.coeff[i+3],cen.u,j)) for j in range(128)] for i in range(128)])
 B=np.linalg.inv(G)
 (args.out/'preconditioner_128.json').write_text(json.dumps([[float(x).hex() for x in row] for row in B]))
 print('Nonrigorous data written. Acceptance requires certify_secondary_bifurcation.py --inputs this_directory.')
