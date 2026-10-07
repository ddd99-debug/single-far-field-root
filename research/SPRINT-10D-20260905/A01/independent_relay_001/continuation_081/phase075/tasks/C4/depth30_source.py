import json,time,cmath,math
from pathlib import Path
pi=math.pi
out=Path(__file__).parent
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def surf(R,a,eps,ph,th):
 c,s=math.cos(ph),math.sin(ph);C,S=math.cos(th),math.sin(th)
 h=1+eps*(s+.37*math.sin(2*ph+th)+.23*math.cos(3*ph-2*th))
 hp=eps*(c+.74*math.cos(2*ph+th)-.69*math.sin(3*ph-2*th))
 ht=eps*(.37*math.cos(2*ph+th)+.46*math.sin(3*ph-2*th))
 rr=a*h;rp=a*hp;rt=a*ht;rho=R+rr*C
 x=(rho*c,rho*s,rr*S)
 xp=(rp*C*c-rho*s,rp*C*s+rho*c,rp*S)
 xt=((rt*C-rr*S)*c,(rt*C-rr*S)*s,rt*S+rr*C)
 normal=cross(xp,xt);nn=math.sqrt(dot(normal,normal))
 return x,tuple(v/nn for v in normal)
def G(x,y,n=None):
 z=tuple(a-b for a,b in zip(x,y));r=math.sqrt(dot(z,z));g=cmath.exp(1j*r)/(4*pi*r)
 return g if n is None else g*(1j-1/r)*dot(z,n)/r
def solve(A,b):
 n=len(b);A=[row[:]+[b[i]] for i,row in enumerate(A)]
 pivmin=1e300;pivmax=0
 for k in range(n):
  j=max(range(k,n),key=lambda j:abs(A[j][k]));A[k],A[j]=A[j],A[k]
  row=A[k];pivot=row[k];pivmin=min(pivmin,abs(pivot));pivmax=max(pivmax,abs(pivot))
  if abs(pivot)<1e-18:raise ValueError('tiny pivot')
  for i in range(k+1,n):
   ri=A[i];s=ri[k]/pivot;ri[k]=0
   for j in range(k+1,n+1):ri[j]-=s*row[j]
 x=[0j]*n
 for k in range(n-1,-1,-1):
  x[k]=(A[k][n]-sum(A[k][j]*x[j] for j in range(k+1,n)))/A[k][k]
 return x,pivmin,pivmax
def run(R,a,eps,inc,np_,nt):
 nodes=[(2*pi*i/np_,2*pi*j/nt) for i in range(np_) for j in range(nt)]
 xs=[surf(R,a,eps,p,t)[0] for p,t in nodes]
 ys=[surf(R,0.3*a,eps,p,t)[0] for p,t in nodes]
 d=(math.sin(inc),0.,math.cos(inc))
 rhs=[-cmath.exp(1j*dot(x,d)) for x in xs];mat=[[G(x,y) for y in ys] for x in xs]
 cc,pmin,pmax=solve(mat,rhs)
 def value(x):return cmath.exp(1j*dot(x,d))+sum(G(x,y)*c for y,c in zip(ys,cc))
 col=max(abs(sum(z*c for z,c in zip(row,cc))-b) for row,b in zip(mat,rhs))
 over=max(abs(value(surf(R,a,eps,p+2*pi*.37/np_,t+2*pi*.43/nt)[0])) for p,t in nodes)
 stats=[]
 for th in [0.,pi/2,pi,3*pi/2]:
  q=[]
  for i in range(4*np_+1):
   x,n=surf(R,a,eps,2*pi*i/(4*np_),th)
   q.append(1j*dot(n,d)*cmath.exp(1j*dot(x,d))+sum(G(x,y,n)*c for y,c in zip(ys,cc)))
  steps=[cmath.phase(b/a) for a,b in zip(q[:-1],q[1:])]
  stats.append(dict(theta=th,winding=sum(steps)/(2*pi),min_abs=min(map(abs,q)),max_phase_step=max(map(abs,steps))))
 return dict(coefficients=[[c.real,c.imag] for c in cc],source_locations=ys,R=R,a=a,eps=eps,inc=inc,nphi=np_,ntheta=nt,collocation_residual=col,oversampled_residual=over,coeffnorm=math.sqrt(sum(abs(c)**2 for c in cc)),pivot_min=pmin,pivot_max=pmax,loops=stats)
if __name__=='__main__':
 cases=[]
 for R,a in [(3.,.8),(5.,1.2),(7.,1.5),(3.,1.5)]:
  for eps in [.15,.35,.5]:
   for inc in [0.,.7,1.4]:cases.append((R,a,eps,inc,16,8))
 results=[]
 for args in cases:
  start=time.time()
  try:r=run(*args);r['seconds']=time.time()-start
  except Exception as e:r=dict(case=args,error=repr(e))
  results.append(r);print(json.dumps(r),flush=True)
  (out/'torus_scan_stdlib.json').write_text(json.dumps(results,indent=2))
