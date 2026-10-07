"""Diagnostic only: real m=2 shape Hessian at exact SECOND Bernstein geometry.
Uses current total field from each independent full-wall outgoing fit.
No sphere response is used. Stdlib only. All numbers are unvalidated binary64.
"""
import cmath, math, json, time, sys
from pathlib import Path
OUT=Path(__file__).resolve().parent
M=int(sys.argv[1]) if len(sys.argv)>1 else 56
Q=int(sys.argv[2]) if len(sys.argv)>2 else 180
DEG=4
BETA_STRINGS=[['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2'],['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']]
def leg(x,N):
 p=[1.,x]
 for n in range(1,N):p.append(((2*n+1)*x*p[-1]-n*p[-2])/(n+1))
 return p[:N+1]
def assoc(x,N,m):
 p=[0.]*(N+1)
 fac=math.sqrt(max(0.,1-x*x));p[m]=1.
 for j in range(1,m+1):p[m]*=-math.sqrt((2*j-1)/(2*j))*fac
 if m<N:p[m+1]=math.sqrt(2*m+1)*x*p[m]
 for l in range(m+1,N):p[l+1]=((2*l+1)*x*p[l]-math.sqrt(l*l-m*m)*p[l-1])/math.sqrt((l+1)**2-m*m)
 return p
def gauss(N):
 xs=[];ws=[]
 for i in range(1,N+1):
  x=math.cos(math.pi*(i-.25)/(N+.5))
  for it in range(20):
   p=leg(x,N);dp=N*(x*p[N]-p[N-1])/(x*x-1);dx=p[N]/dp;x-=dx
   if abs(dx)<2e-16:break
  p=leg(x,N);dp=N*(x*p[N]-p[N-1])/(x*x-1)
  xs.append(x);ws.append(2/((1-x*x)*dp*dp))
 return xs,ws
def jn(n,z):
 fac=1.
 for t in range(n):fac*=z/(2*t+3)
 term=1.;s=1.
 for m in range(1,160):
  term*=-z*z/(2*m*(2*n+2*m+1));s+=term
  if abs(term)<1e-18*max(1,abs(s)):break
 return fac*s
def hankel(z,N):
 y=[-math.cos(z)/z,-math.cos(z)/z**2-math.sin(z)/z]
 for n in range(1,N):y.append((2*n+1)/z*y[-1]-y[-2])
 return [complex(jn(n,z),y[n]) for n in range(N+1)]
def derivatives(z,h):
 d=[(1j-1/z)*h[0]]+[h[n-1]-(n+1)/z*h[n] for n in range(1,len(h))]
 dd=[-2/z*d[n]-(1-n*(n+1)/z**2)*h[n] for n in range(len(h))]
 return d,dd
def factor(A):
 nc=len(A[0]);R=[[0j]*nc for _ in range(nc)];qq=[]
 for j in range(nc):
  v=[row[j] for row in A]
  for rep in range(2):
   for i,q in enumerate(qq):
    z=sum(a.conjugate()*b for a,b in zip(q,v));R[i][j]+=z;v=[a-z*b for a,b in zip(v,q)]
  R[j][j]=math.sqrt(sum(abs(a)**2 for a in v))
  if abs(R[j][j])<1e-13:raise ValueError('rank threshold '+str(j))
  qq.append([a/R[j][j] for a in v])
 return qq,R
def solve(qr,b):
 qq,R=qr;nc=len(R);rhs=[sum(a.conjugate()*bb for a,bb in zip(q,b)) for q in qq];co=[0j]*nc
 for i in range(nc-1,-1,-1):co[i]=(rhs[i]-sum(R[i][j]*co[j] for j in range(i+1,nc)))/R[i][i]
 return co
def ev(co,basis):return [sum(c*b for c,b in zip(co,row)) for row in basis]
def jacobi(A):
 n=len(A);a=[r[:] for r in A];v=[[float(i==j) for j in range(n)] for i in range(n)]
 for it in range(100*n*n):
  p,q=max(((i,j) for i in range(n) for j in range(i+1,n)),key=lambda ij:abs(a[ij[0]][ij[1]]))
  if abs(a[p][q])<1e-11:break
  ang=.5*math.atan2(2*a[p][q],a[q][q]-a[p][p]);c=math.cos(ang);s=math.sin(ang)
  app,aqq,apq=a[p][p],a[q][q],a[p][q]
  a[p][p]=c*c*app-2*s*c*apq+s*s*aqq;a[q][q]=s*s*app+2*s*c*apq+c*c*aqq;a[p][q]=a[q][p]=0.
  for i in range(n):
   if i not in (p,q):
    aip,aiq=a[i][p],a[i][q];a[i][p]=a[p][i]=c*aip-s*aiq;a[i][q]=a[q][i]=s*aip+c*aiq
   vip,viq=v[i][p],v[i][q];v[i][p]=c*vip-s*viq;v[i][q]=s*vip+c*viq
 vals=[a[i][i] for i in range(n)];idx=min(range(n),key=lambda i:vals[i])
 return vals,[v[j][idx] for j in range(n)]
X,W=gauss(Q);HA=hankel(6.,M);PH=[cmath.exp(2j*(1-x)) for x in X]
B0=[leg(x,M) for x in X];B2=[assoc(x,M,2)[2:] for x in X]
H=[[ (1-x*x)*leg(x,DEG)[j] for x in X] for j in range(DEG+1)]
def geometry(coeff,x):
 t=(x+1)/2
 return 6+sum(float(c)*math.comb(8,j)*t**j*(1-t)**(8-j) for j,c in enumerate(coeff))
def make_side(strings):
 radii=[geometry(strings,x) for x in X];hr=[hankel(r,M) for r in radii]
 derivs=[derivatives(r,h) for r,h in zip(radii,hr)]
 bases={}
 for m,b in [(0,B0),(2,B2)]:
  bases[m]=[[bl*hh/HA[l] for l,(bl,hh) in enumerate(zip(([0.]*m+row),hv)) if l>=m] for row,hv in zip(b,hr)]
 qr={m:factor([[math.sqrt(w)*a for a in row] for w,row in zip(W,bb)]) for m,bb in bases.items()}
 bc=solve(qr[0],[-math.sqrt(w)*cmath.exp(1j*r*x) for w,r,x in zip(W,radii,X)])
 far_basis={m:[[row[l-m]*(-1j)**(l+1)/HA[l] for l in range(m,M+1)] for row in b] for m,b in [(0,B0),(2,B2)]}
 far=ev(bc,far_basis[0])
 ur=[1j*x*cmath.exp(1j*r*x)+sum(bc[l]*d[0][l]/HA[l]*row[l] for l in range(M+1)) for r,x,row,d in zip(radii,X,B0,derivs)]
 urr=[-x*x*cmath.exp(1j*r*x)+sum(bc[l]*d[1][l]/HA[l]*row[l] for l in range(M+1)) for r,x,row,d in zip(radii,X,B0,derivs)]
 wr=[];wf=[];wco=[]
 for h in H:
  co=solve(qr[2],[-math.sqrt(w)*hh*u for w,hh,u in zip(W,h,ur)]);wco.append(co)
  wf.append(ev(co,far_basis[2]))
  wr.append([sum(co[l-2]*d[0][l]/HA[l]*row[l-2] for l in range(2,M+1)) for row,d in zip(B2,derivs)])
 trace=max(abs(cmath.exp(1j*r*x)+sum(bc[l]*basis[l] for l in range(M+1))) for r,x,basis in zip(radii,X,bases[0]))
 return dict(qr=qr,far=far,ur=ur,urr=urr,wr=wr,wf=wf,far_basis=far_basis,baseline_co=bc,wco=wco,trace=trace)
start=time.time();SIDES=[make_side(b) for b in BETA_STRINGS]
DEL=[p*a-b/p for p,a,b in zip(PH,SIDES[0]['far'],SIDES[1]['far'])]
COLS=[[p*a for p,a in zip(PH,c)] for c in SIDES[0]['wf']]+[[-a/p for p,a in zip(PH,c)] for c in SIDES[1]['wf']]
N=2*(DEG+1)
G=[[2*math.pi*sum(w*(a.conjugate()*b).real for w,a,b in zip(W,COLS[i],COLS[j])) for j in range(N)] for i in range(N)]
# J'' positive part is 2 integral_phi cos^2=2pi, hence G above.
S=[[0.]*N for _ in range(N)]
for side,data in enumerate(SIDES):
 sign=1 if side==0 else -1
 for i in range(DEG+1):
  for j in range(i,DEG+1):
   # Azimuthal mean of mixed second Eulerian derivative: -1/2*(Hi Wjr+Hj Wir+Hi Hj Urr).
   # Hessian D2U[vi,vj] boundary=-vi Wjr-vj Wir-vi vj Urr. Average cos²=1/2.
   b=[-.5*(H[i][q]*data['wr'][j][q]+H[j][q]*data['wr'][i][q]+H[i][q]*H[j][q]*data['urr'][q]) for q in range(Q)]
   co=solve(data['qr'][0],[math.sqrt(w)*z for w,z in zip(W,b)]);zfar=ev(co,data['far_basis'][0])
   # For i=j: b=-Hi Wri-(Hi^2/2)Urr, exactly the azimuthal mean of U'', not U''/2.
   pair=4*math.pi*sum(w*(dd.conjugate()*sign*(p if side==0 else 1/p)*zz).real for w,dd,p,zz in zip(W,DEL,PH,zfar))
   ii=side*(DEG+1)+i;jj=side*(DEG+1)+j;S[ii][jj]=S[jj][ii]=pair
HH=[[G[i][j]+S[i][j] for j in range(N)] for i in range(N)]
eig,vec=jacobi(HH)
def qform(A,v):return sum(v[i]*A[i][j]*v[j] for i in range(len(v)) for j in range(len(v)))
maxh=max(abs(sum(vec[s*(DEG+1)+j]*H[j][q] for j in range(DEG+1))) for s in range(2) for q in range(Q))
vec=[v/maxh for v in vec]
rec=dict(scope='UNVALIDATED current-second-Bernstein full-response trial Hessian; not actual-field certificate',M=M,Q=Q,beta_exact_strings=BETA_STRINGS,delta_trial_norm=math.sqrt(2*math.pi*sum(w*abs(z)**2 for w,z in zip(W,DEL))),baseline_sampled_traces=[s['trace'] for s in SIDES],G=G,S=S,Hessian=HH,eigenvalues=eig,direction=vec,direction_normalization='sampled max radial amplitude one',positive_term=qform(G,vec),second_pairing=qform(S,vec),curvature=qform(HH,vec),elapsed=time.time()-start)
(OUT/f'HESSIAN_M{M}_Q{Q}.json').write_text(json.dumps(rec,indent=2))
print(json.dumps({k:v for k,v in rec.items() if k not in ['G','S','Hessian','beta_exact_strings']},indent=2),flush=True)
