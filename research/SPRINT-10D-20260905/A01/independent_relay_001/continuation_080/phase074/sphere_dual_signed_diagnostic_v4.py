import cmath,math,json
from pathlib import Path
out=Path(__file__).resolve().parent
M=64;Q=256;a=6.;c=2.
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
rows=[]
for L in []:
 cols=Ap[:L+1]+Am[:L+1]
 A=[[math.sqrt(2*math.pi*w[i])*col[i].real for col in cols] for i in range(Q)]+[[math.sqrt(2*math.pi*w[i])*col[i].imag for col in cols] for i in range(Q)]
 target=[-math.sqrt(2*math.pi*w[i])*delta[i].real for i in range(Q)]+[-math.sqrt(2*math.pi*w[i])*delta[i].imag for i in range(Q)]
 try:coeff,pivot=qrsolve(A,target)
 except ValueError as e:rows.append(dict(L=L,error=str(e)));continue
 corr=[sum(co*col[i] for co,col in zip(coeff,cols)) for i in range(Q)]
 hp=[sum(row[n]*coeff[n] for n in range(L+1)) for row in V];hm=[sum(row[n]*coeff[L+1+n] for n in range(L+1)) for row in V]
 q1=(2*math.pi*sum(wi*di.conjugate()*ci for wi,di,ci in zip(w,delta,corr))).real
 q2=2*math.pi*sum(wi*(hi*qi+hj*qj) for wi,hi,hj,qi,qj in zip(w,hp,hm,qp,qm))
 rows.append(dict(L=L,relative_residual=norm([di+ci for di,ci in zip(delta,corr)])/norm(delta),max_hplus=max(map(abs,hp)),max_hminus=max(map(abs,hm)),hplus_north=sum(coeff[:L+1]),hminus_south=sum(coeff[L+1+n]*(-1)**n for n in range(L+1)),min_qr_pivot=pivot,dual_identity_error=q1-q2,coeff=coeff))
trans=[]
for cn in [2,1.95,1.9,1.75,1.5,1,.5,0]:
 dn=[2j*math.sin(cn*(1-xi))*fi for xi,fi in zip(x,f)]
 trans.append(dict(center=cn,residual=norm(dn),relative=norm(dn)/norm(delta),exclusive_axial_margin=6+cn-7.75))
record=dict(scope='BINARY64 finite quadrature/mode diagnostic; no tail/interval/nonlinear certificate',implementation='Python standard library; no package install',M=M,Q=Q,radius=a,centers=[c,-c],norm_delta=norm(delta),norm_f=norm(f),dual_q_signed=2*math.pi*sum(wi*(qi+ri) for wi,qi,ri in zip(w,qp,qm)),dual_positive=2*math.pi*sum(wi*(max(qi,0)+max(ri,0)) for wi,qi,ri in zip(w,qp,qm)),dual_negative=2*math.pi*sum(wi*(max(-qi,0)+max(-ri,0)) for wi,qi,ri in zip(w,qp,qm)),dual_B=B,dual_L2_upper=math.sqrt(4*math.pi)*(norm(qp)+norm(qm)),g_L2=norm(g),g_sup_sample=max(map(abs,g)),quarter_control_lower_diagnostic=.75*norm(delta)**2/B,half_control_lower_diagnostic=.5*norm(delta)**2/B,rows=rows,translation=trans)
(out/'SPHERE_DUAL_SIGNED_DIAGNOSTIC_V4.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in record.items() if k!='rows'},indent=2))
for row in rows:print(json.dumps({k:v for k,v in row.items() if k!='coeff'}))
