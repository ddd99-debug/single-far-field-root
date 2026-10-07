import cmath,math,json
from pathlib import Path
out=Path(__file__).resolve().parent
M=64;Q=192;a=6.;c=2.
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

# Actual normal-graph path r=a+t sqrt(1-mu^2)H(mu)cos(phi).
L=4
DV=[]
for mu,p in zip(x,V):DV.append([0.]+[n*(mu*p[n]-p[n-1])/(mu*mu-1) for n in range(1,M+1)])
lam=[1j-1/a]+[h[n-1]/h[n]-(n+1)/a for n in range(1,M+1)]
W=[];Rad=[]
for ell in range(L+1):
 bg=[0j]+[(2*n+1)/(2*n*(n+1))*sum(wi*(1-mu*mu)*dp[n]*p[ell]*gi for wi,mu,dp,p,gi in zip(w,x,DV,V,g)) for n in range(1,M+1)]
 W.append([-sum(b*mn*dp[n] for n,(b,mn) in enumerate(zip(bg,mult))) for dp in DV])
 Rad.append([-sum(b*ln*dp[n] for n,(b,ln) in enumerate(zip(bg,lam))) for dp in DV])
def Qform(v):
 hp=[sum(p[ell]*v[ell] for ell in range(L+1)) for p in V];hm=[sum(p[ell]*v[L+1+ell] for ell in range(L+1)) for p in V]
 wp=[sum(W[ell][i]*v[ell] for ell in range(L+1)) for i in range(Q)];wm=[sum(W[ell][i]*v[L+1+ell] for ell in range(L+1)) for i in range(Q)]
 rp=[sum(Rad[ell][i]*v[ell] for ell in range(L+1)) for i in range(Q)];rm=[sum(Rad[ell][i]*v[L+1+ell] for ell in range(L+1)) for i in range(Q)]
 first=2*math.pi*sum(wi*(1-mu*mu)*abs(ph*vp-vm/ph)**2 for wi,mu,ph,vp,vm in zip(w,x,phase,wp,wm))
 zp=[(1-mu*mu)*(-hh*rr+hh*hh*gi/a) for mu,hh,rr,gi in zip(x,hp,rp,g)];zm=[(1-mu*mu)*(-hh*rr+hh*hh*gi/a) for mu,hh,rr,gi in zip(x,hm,rm,g)]
 zfp=evalc([m*b for m,b in zip(mult,proj(zp))]);zfm=evalc([m*b for m,b in zip(mult,proj(zm))])
 second=4*math.pi*sum(wi*(di.conjugate()*(ph*pp-mm/ph)).real for wi,di,ph,pp,mm in zip(w,delta,phase,zfp,zfm))
 return first+second,first,second
nvar=2*(L+1);basis=[[1. if i==j else 0. for i in range(nvar)] for j in range(nvar)];diag=[Qform(v)[0] for v in basis]
HH=[[0.]*nvar for _ in range(nvar)]
for i in range(nvar):
 HH[i][i]=diag[i]
 for j in range(i):
  vv=[basis[i][k]+basis[j][k] for k in range(nvar)];val=(Qform(vv)[0]-diag[i]-diag[j])/2;HH[i][j]=val;HH[j][i]=val
# Jacobi eigenanalysis, finite diagnostic only.
E=[row[:] for row in basis];A=[row[:] for row in HH]
for sweep in range(200):
 p,q=max(((i,j) for i in range(nvar) for j in range(i)),key=lambda ij:abs(A[ij[0]][ij[1]]))
 if abs(A[p][q])<1e-11:break
 tau=(A[q][q]-A[p][p])/(2*A[p][q]);t=(1 if tau>=0 else -1)/(abs(tau)+math.sqrt(1+tau*tau));cs=1/math.sqrt(1+t*t);sn=t*cs
 app=A[p][p];aqq=A[q][q];apq=A[p][q];A[p][p]=cs*cs*app-2*cs*sn*apq+sn*sn*aqq;A[q][q]=sn*sn*app+2*cs*sn*apq+cs*cs*aqq;A[p][q]=A[q][p]=0
 for r in range(nvar):
  if r not in [p,q]:
   arp=A[r][p];arq=A[r][q];A[r][p]=A[p][r]=cs*arp-sn*arq;A[r][q]=A[q][r]=sn*arp+cs*arq
  erp=E[r][p];erq=E[r][q];E[r][p]=cs*erp-sn*erq;E[r][q]=sn*erp+cs*erq
idx=min(range(nvar),key=lambda i:A[i][i]);v=[E[i][idx] for i in range(nvar)];qv=Qform(v)
rec={'scope':'Finite diagnostic of exact physical second normal variation, no tail certificate or finite nonlinear endpoint','L':L,'M':M,'Q':Q,'hessian_eigenvalues':sorted(A[i][i] for i in range(nvar)),'selected_vector':v,'selected_quadratic':qv,'matrix':HH,'basis_diagonals':diag}
(out/'NONZONAL_SHAPE_HESSIAN.json').write_text(json.dumps(rec,indent=2),encoding='utf-8');print(json.dumps({k:v for k,v in rec.items() if k!='matrix'},indent=2))
