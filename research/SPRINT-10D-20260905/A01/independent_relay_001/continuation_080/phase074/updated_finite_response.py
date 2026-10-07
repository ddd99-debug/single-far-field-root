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

old=json.loads((out/'FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json').read_text(encoding='utf-8'))
beta=old['beta'];Msolve=72;Qsolve=240
xx,ww=gauss(Qsolve);VV=[leg(z,Msolve) for z in xx];ha=hankels(6,Msolve)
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
def solver_with_derivative(control):
 radii=[rr(mu,control) for mu in xx];Hvals=[hankels(r,Msolve) for r in radii]
 mat=[[math.sqrt(wi)*p[n]*hr[n]/ha[n] for n in range(Msolve+1)] for wi,p,hr in zip(ww,VV,Hvals)]
 qr=factor(mat);co=rhs_solve(qr,[-math.sqrt(wi)*cmath.exp(1j*r*mu) for wi,r,mu in zip(ww,radii,xx)])
 ur=[]
 for r,mu,p,hr in zip(radii,xx,VV,Hvals):
  deriv=[(1j-1/r)*hr[0]]+[hr[n-1]-(n+1)/r*hr[n] for n in range(1,Msolve+1)]
  ur.append(1j*mu*cmath.exp(1j*r*mu)+sum(co[n]*deriv[n]/ha[n]*p[n] for n in range(Msolve+1)))
 derivative=[]
 for ell in range(9):
  rhs=[-math.sqrt(wi)*bern((mu+1)/2,ell)*ui for wi,mu,ui in zip(ww,xx,ur)]
  wc=rhs_solve(qr,rhs)
  derivative.append([sum(wc[n]*p[n]*(-1j)**(n+1)/ha[n] for n in range(Msolve+1)) for p in V])
 far=[sum(co[n]*p[n]*(-1j)**(n+1)/ha[n] for n in range(Msolve+1)) for p in V]
 return far,derivative
fp,dp=solver_with_derivative(beta[:9]);fm,dm=solver_with_derivative(beta[9:])
current=[ph*f1-f2/ph for ph,f1,f2 in zip(phase,fp,fm)]
columns=[[ph*z for ph,z in zip(phase,col)] for col in dp]+[[-z/ph for ph,z in zip(phase,col)] for col in dm]
H=[[2*math.pi*sum(wi*(ca.conjugate()*cb).real for wi,ca,cb in zip(w,columns[i],columns[j])) for j in range(18)] for i in range(18)]
cv=[2*math.pi*sum(wi*(di.conjugate()*ci).real for wi,di,ci in zip(w,current,col)) for col in columns]
Lips=sum(H[i][i] for i in range(18));eta=[0.]*18;yy=eta[:];tt=1
for it in range(6000):
 grad=[cv[i]+sum(H[i][j]*yy[j] for j in range(18)) for i in range(18)]
 en=[min(1.8-beta[i],max(-.2-beta[i],yy[i]-grad[i]/Lips)) for i in range(18)]
 tn=(1+math.sqrt(1+4*tt*tt))/2;yy=[en[i]+(tt-1)/tn*(en[i]-eta[i]) for i in range(18)];eta=en;tt=tn
linear_correction=[sum(ei*col[i] for ei,col in zip(eta,columns)) for i in range(Q)]
rows=[]
for frac in [.5,1.]:
 bn=[b+frac*e for b,e in zip(beta,eta)];sp=solve_shape(bn[:9],Msolve,Qsolve);sm=solve_shape(bn[9:],Msolve,Qsolve)
 residual=[ph*p-m/ph for ph,p,m in zip(phase,sp['far'],sm['far'])];lin=[di+frac*ci for di,ci in zip(current,linear_correction)]
 rows.append(dict(fraction=frac,plus_control=bn[:9],minus_control=bn[9:],linear_relative_current=norm(lin)/norm(current),trial_full_relative_current=norm(residual)/norm(current),trial_delta_norm=norm(residual),trial_nonlinear_remainder_norm=norm([ri-li for ri,li in zip(residual,lin)]),plus={k:v for k,v in sp.items() if k!='far'},minus={k:v for k,v in sm.items() if k!='far'}))
rec={'scope':'Updated whole outgoing trial response and Eulerian radial control; sampled old traces still require whole norm certification','base_file':'FINITE_BERNSTEIN_RESPONSE_FIXED_GEOMETRY.json','Msolve':Msolve,'Qsolve':Qsolve,'beta_previous':beta,'eta':eta,'current_trial_norm':norm(current),'rows':rows}
(out/'UPDATED_FINITE_RESPONSE.json').write_text(json.dumps(rec,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in rec.items() if k not in ['rows','beta_previous','eta']}))
for row in rows:print(json.dumps({k:v for k,v in row.items() if k not in ['plus','minus','plus_control','minus_control']}|{'plus_trace_sample':row['plus']['sampled_boundary_max'],'minus_trace_sample':row['minus']['sampled_boundary_max']}))
