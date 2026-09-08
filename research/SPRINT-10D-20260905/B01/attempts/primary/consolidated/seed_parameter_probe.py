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
out=[]
for u in [-10,-3,-1,0,1,3,10]:
 for v in [.03,.1,.3,1,3,10,30]:
  A=[[(I[i]*(i==j)-kap*(u*u+v*v)*MIM[i][j]+v*(R[i]+kap*R[j])*M[i][j]+u*(I[i]-kap*I[j])*M[i][j])*w[i]*w[j] for j in range(N)] for i in range(N+3)]
  h=[t[i]-kap*complex(u,-v)*Mt[i] for i in range(N+3)]
  F=[[h[i].imag*w[i],-h[i].real*w[i]] for i in range(N+3)]
  sol=solve(A[3:],F[3:])
  res=[[F[i][c]-sum(A[i][j]*sol[j][c] for j in range(N)) for c in range(2)] for i in [1,2]]
  det=res[0][0]*res[1][1]-res[0][1]*res[1][0]
  norm=math.sqrt(sum(x*x for row in res for x in row))
  minor_sign,minor_log=detsign(A[3:])
  out.append({'augmented_determinant_sign':minor_sign*(1 if det>0 else -1),'minor_log_abs_determinant':minor_log,'u':u,'v':v,'phase_residual_matrix':res,'determinant':det,'det_over_frobenius_squared':det/norm**2})
record={'status':'NUMERICAL_OBSERVATION_ONLY','cutoff':N,'normalization':'Rows3..42 used to solve for40 coefficients. Residual rows1,2 are approximate compatibility equations; infinite tail and rounding not certified.','data':out}
Path(__file__).with_suffix('.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'status':record['status'],'u_zero':[z for z in out if z['u']==0],'signed_determinant_range':[min(z['determinant'] for z in out),max(z['determinant'] for z in out)]},indent=2))
