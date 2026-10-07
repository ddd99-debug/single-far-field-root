import cmath,math,json
from pathlib import Path
out=Path(__file__).resolve().parent
M=48;Q=160;a=6.;c=2.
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
x,w=gauss(Q);V=[leg(xi,M) for xi in x]
y=[-math.cos(a)/a,-math.cos(a)/a**2-math.sin(a)/a]
for n in range(1,M):y.append((2*n+1)/a*y[-1]-y[-2])
j=[jn(n,a) for n in range(M+1)];h=[complex(j[n],y[n]) for n in range(M+1)]
fcoef=[1j*(2*n+1)*j[n]/h[n] for n in range(M+1)]
gcoef=[1j**(n-1)*(2*n+1)/(a*a*h[n]) for n in range(M+1)]
mult=[(-1j)**(n+1)/h[n] for n in range(M+1)]
evalc=lambda co:[sum(pi*ci for pi,ci in zip(row,co)) for row in V]
proj=lambda vals:[(2*n+1)/2*sum(wi*row[n]*vi for wi,row,vi in zip(w,V,vals)) for n in range(M+1)]
f=evalc(fcoef);g=evalc(gcoef);phase=[cmath.exp(1j*c*(1-xi)) for xi in x]
delta=[(ph-1/ph)*fi for ph,fi in zip(phase,f)]
norm=lambda v:math.sqrt(2*math.pi*sum(wi*abs(vi)**2 for wi,vi in zip(w,v)))
Ap=[];Am=[]
for ell in range(17):
 b=proj([-row[ell]*gi for row,gi in zip(V,g)]);base=evalc([mn*bn for mn,bn in zip(mult,b)])
 Ap.append([ph*bi for ph,bi in zip(phase,base)]);Am.append([-bi/ph for ph,bi in zip(phase,base)])
Dp=proj([di/ph for di,ph in zip(delta,phase)]);Dm=proj([di*ph for di,ph in zip(delta,phase)])
kp=evalc([mn*dn.conjugate() for mn,dn in zip(mult,Dp)]);km=evalc([mn*dn.conjugate() for mn,dn in zip(mult,Dm)])
qp=[(-gi*ki).real for gi,ki in zip(g,kp)];qm=[(gi*ki).real for gi,ki in zip(g,km)]
B=2*math.pi*sum(wi*(abs(qi)+abs(ri)) for wi,qi,ri in zip(w,qp,qm))

def J0(z):
 term=1.;ss=1.
 for n in range(1,100):
  term*=-z*z/(4*n*n);ss+=term
  if abs(term)<1e-17:break
 return ss
curvature=8*math.pi*sum(wi*(1-mu*mu)*math.cos(4*(1-mu))*abs(fi)**2 for wi,mu,fi in zip(w,x,f))
rows=[]
for t in [0,.25,.5,1,1.5]:
 norm2=4*math.pi*sum(wi*abs(fi)**2*(1-math.cos(4*(1-mu))*J0(2*t*math.sqrt(1-mu*mu))) for wi,mu,fi in zip(w,x,f))
 rows.append({'transverse_center_shift':t,'trial_exact_formula_norm2':norm2,'relative_norm':math.sqrt(norm2)/norm(delta),'exclusive_margin':6-.25-math.sqrt(5.5**2+t*t)})
rec={'scope':'Finite quadrature of exact full translated actual-field formula; no full-data interval certificate yet','curvature_norm2_at_zero':curvature,'rows':rows}
(out/'TRANSVERSE_SECOND_ORDER_TEST.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps(rec,indent=2))
