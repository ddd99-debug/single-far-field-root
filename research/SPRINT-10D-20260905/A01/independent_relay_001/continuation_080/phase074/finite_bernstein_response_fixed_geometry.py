import cmath,math,json
from pathlib import Path
out=Path(__file__).resolve().parent
M=80;Q=240;a=6.;c=2.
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

# Finite positive geometry: Bernstein degree8 controls, box[-1/5,9/5].
D=8
bern=lambda t,j:math.comb(D,j)*t**j*(1-t)**(D-j)
BV=[[bern((xi+1)/2,j) for j in range(D+1)] for xi in x]
columns=[]
for side in [1,-1]:
 for ell in range(D+1):
  b=proj([-row[ell]*gi for row,gi in zip(BV,g)])
  loc=evalc([mn*bn for mn,bn in zip(mult,b)])
  columns.append([side*(ph if side==1 else 1/ph)*li for ph,li in zip(phase,loc)])
H=[[2*math.pi*sum(wi*(ca.conjugate()*cb).real for wi,ca,cb in zip(w,columns[i],columns[j])) for j in range(18)] for i in range(18)]
cvec=[2*math.pi*sum(wi*(di.conjugate()*ci).real for wi,di,ci in zip(w,delta,col)) for col in columns]
Lips=sum(H[i][i] for i in range(18));beta=[0.]*18;yy=beta[:];tt=1.
for it in range(6000):
 grad=[cvec[i]+sum(H[i][j]*yy[j] for j in range(18)) for i in range(18)]
 bn=[min(1.8,max(-.2,yy[i]-grad[i]/Lips)) for i in range(18)]
 tn=(1+math.sqrt(1+4*tt*tt))/2
 yy=[bn[i]+(tt-1)/tn*(bn[i]-beta[i]) for i in range(18)];beta=bn;tt=tn
beta=json.loads((out/'FINITE_BERNSTEIN_RESPONSE.json').read_text(encoding='utf-8'))['beta']
linear=[di+sum(bi*col[q] for bi,col in zip(beta,columns)) for q,di in enumerate(delta)]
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
def rr(mu,coeff):return 6+sum(b*bern((mu+1)/2,j) for j,b in enumerate(coeff))
def solve_shape(coeff,Msolve=72,Qsolve=240):
 xx,ww=gauss(Qsolve);VV=[leg(xi,Msolve) for xi in xx];ha=hankels(6,Msolve)
 mats=[];rhs=[]
 for xi,wi,row in zip(xx,ww,VV):
  r=rr(xi,coeff);hr=hankels(r,Msolve)
  mats.append([math.sqrt(wi)*row[n]*hr[n]/ha[n] for n in range(Msolve+1)])
  rhs.append(-math.sqrt(wi)*cmath.exp(1j*r*xi))
 co,pivot=qrcomplex(mats,rhs)
 # Independent meridian points incl poles, actual composed whole-boundary values sampled.
 maxtrace=0.
 for i in range(513):
  mu=-1+2*i/512;r=rr(mu,coeff);hr=hankels(r,Msolve);p=leg(mu,Msolve)
  val=cmath.exp(1j*r*mu)+sum(co[n]*p[n]*hr[n]/ha[n] for n in range(Msolve+1))
  maxtrace=max(maxtrace,abs(val))
 far=[sum(co[n]*row[n]*(-1j)**(n+1)/ha[n] for n in range(Msolve+1)) for row in V]
 return dict(coeffs=[[z.real,z.imag] for z in co],pivot=pivot,sampled_boundary_max=maxtrace,far=far)
rows=[]
for frac in [1.]:
 cp=[frac*b for b in beta[:9]];cm=[frac*b for b in beta[9:]]
 sp=solve_shape(cp);sm=solve_shape(cm)
 residual=[ph*fp-fm/ph for ph,fp,fm in zip(phase,sp['far'],sm['far'])]
 lin=[di+frac*(li-di) for di,li in zip(delta,linear)]
 rows.append(dict(fraction=frac,plus_control=cp,minus_control=cm,linear_relative=norm(lin)/norm(delta),trial_full_relative=norm(residual)/norm(delta),trial_delta_norm=norm(residual),trial_nonlinear_remainder_norm=norm([ri-li for ri,li in zip(residual,lin)]),plus={k:v for k,v in sp.items() if k!='far'},minus={k:v for k,v in sm.items() if k!='far'}))
record={'scope':'Finite nonlinear outgoing trial fields; whole traces not yet certified, hence not identified with physical fields','radius':6,'centers':[2,-2],'degree':D,'box':[-.2,1.8],'Msolve':72,'Qsolve':240,'beta':beta,'base_delta_norm':norm(delta),'linear_relative_full_step':norm(linear)/norm(delta),'rows':rows}
(out/'FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in record.items() if k not in ['rows','beta']}))
for row in rows:print(json.dumps({k:v for k,v in row.items() if k not in ['plus','minus','plus_control','minus_control']}|{'plus_trace_sample':row['plus']['sampled_boundary_max'],'minus_trace_sample':row['minus']['sampled_boundary_max'],'plus_pivot':row['plus']['pivot'],'minus_pivot':row['minus']['pivot']}))
