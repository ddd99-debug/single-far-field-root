"""Exploratory finite-block phase/amplitude test. No exact range certificate."""
import math,json
from pathlib import Path

def sj(l,x):
 t=x**l/math.prod(range(1,2*l+2,2));v=t
 for m in range(1,150):
  t*=-x*x/(2*m*(2*l+2*m+1));v+=t
  if abs(t)<1e-18*max(abs(v),1e-290):break
 return v

def sy(n,x):
 v=[-math.cos(x)/x,-math.cos(x)/x**2-math.sin(x)/x]
 for l in range(1,n-1):v.append((2*l+1)*v[-1]/x-v[-2])
 return v

def mul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def solve(A,rhs):
 n=len(A);v=[r[:]+rhs[i][:] for i,r in enumerate(A)];nr=len(rhs[0])
 for p in range(n):
  q=max(range(p,n),key=lambda i:abs(v[i][p]));v[q],v[p]=v[p],v[q]
  if abs(v[p][p])<1e-18:raise ArithmeticError('small finite pivot')
  z=v[p][p];v[p]=[t/z for t in v[p]]
  for i in range(n):
   if i==p:continue
   z=v[i][p];v[i]=[x-z*y for x,y in zip(v[i],v[p])]
 return [r[n:n+nr] for r in v]
def detsign(A):
 v=[r[:] for r in A];sg=1;lg=0.
 for p in range(len(v)):
  q=max(range(p,len(v)),key=lambda i:abs(v[i][p]))
  if q!=p:v[q],v[p]=v[p],v[q];sg=-sg
  t=v[p][p]
  if t==0:return 0,float('-inf')
  sg*=1 if t>0 else -1;lg+=math.log(abs(t))
  for i in range(p+1,len(v)):
   t=v[i][p]/v[p][p]
   for j in range(p+1,len(v)):v[i][j]-=t*v[p][j]
 return sg,lg
P=(-15+math.sqrt(160*math.pi**2-375))/4;a=-math.pi+math.sqrt(math.pi**2+P);b=a+2*math.pi;r=a/b;kap=b*b*(15-a*a)/(a*a*(b*b-15))
N=40;n=N+10;ja=[sj(l,a) for l in range(n)];jb=[sj(l,b) for l in range(n)];ya=sy(n,a);yb=sy(n,b)
R=[(ja[l]*jb[l]+ya[l]*yb[l])/(ja[l]**2+ya[l]**2) for l in range(n)]
I=[(ja[l]*yb[l]-jb[l]*ya[l])/(ja[l]**2+ya[l]**2) for l in range(n)];R[0]=r;R[3]=-r/kap;I[0]=I[3]=0.
X=[[0.]*n for _ in range(n)]
for l in range(n-1):X[l][l+1]=X[l+1][l]=(l+1)/math.sqrt((2*l+1)*(2*l+3))
X3=mul(mul(X,X),X);M=[[(5*X3[i][j]-3*X[i][j])/2 for j in range(n)] for i in range(n)]
MIM=mul([[M[i][j]*I[j] for j in range(n)] for i in range(n)],M)
t=[math.sqrt(2*l+1)*(1j**l)*(-I[l]*ya[l]-1j*I[l]*ja[l]) for l in range(n)]
Mt=[sum(M[i][j]*t[j] for j in range(n)) for i in range(n)]
w=[r**(-l/2) for l in range(n)]

def calc(v):
 u=0
 A=[[(I[i]*(i==j)-kap*v*v*MIM[i][j]+v*(R[i]+kap*R[j])*M[i][j])*w[i]*w[j] for j in range(N)] for i in range(N+3)]
 h=[t[i]+1j*kap*v*Mt[i] for i in range(N+3)]
 F=[[h[i].imag*w[i],-h[i].real*w[i]] for i in range(N+3)]
 aug=[A[i]+F[i] for i in range(1,N+3)]
 return detsign(aug),A,F
lo,hi=3.,10.;sl=calc(lo)[0][0]
log=[]
for _ in range(45):
 mid=(lo+hi)/2;sg=calc(mid)[0][0]
 if sg==sl:lo=mid
 else:hi=mid
 if _<8:log.append([lo,hi])
mid=(lo+hi)/2;_,A,F=calc(mid)
# Compute a full-rank left inverse and a phase combination at the numerical root.
At=[list(r) for r in zip(*A)];G=mul(At,A);Q=solve(G,At)
Z=mul(Q,F);res=[[F[i][c]-sum(A[i][j]*Z[j][c] for j in range(N)) for c in range(2)] for i in range(N+3)]
g00=sum(r[0]**2 for r in res);g01=sum(r[0]*r[1] for r in res);g11=sum(r[1]**2 for r in res)
phase=[-g01/g00,1.];pn=math.sqrt(sum(x*x for x in phase));phase=[x/pn for x in phase]
record={'status':'NUMERICAL_OBSERVATION_ONLY','bracket':[lo,hi],'first_bisection_brackets':log,'Q_frobenius':math.sqrt(sum(x*x for row in Q for x in row)),'phase_pair':phase,'phase_angle':math.atan2(phase[1],phase[0]),'residual_combination_norm':math.sqrt(sum((r[0]*phase[0]+r[1]*phase[1])**2 for r in res)),'limits':'Finite augmented matrix at cutoff40; numerical sign and inverse, not a certified root or infinite solution.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
