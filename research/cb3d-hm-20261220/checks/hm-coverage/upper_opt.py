from upper_box import *
from scipy.special import eval_chebyt, eval_chebyu
import warnings
def deform(seed,d):
 def g(r,*args):
  f,q=seed(r);a=1-r*r;z=1-2*r*r
  for j,c in enumerate(d):
   T=eval_chebyt(j,z)
   f+=c*a*a*T
   q+=c*(-4*r*a*T-(4*r*a*a*j*eval_chebyu(j-1,z) if j else 0))
  return f,q
 return g
def kernel(b,pen,k0,N=15):
 k=k0
 for i in range(N):
  A=b.mat(k,pen);e=1e-5
  B=(b.mat(k+e,pen)-b.mat(k-e,pen))/(2*e)
  y=la.inv(A,check_finite=False)
  ii,jj=np.unravel_index(np.argmax(abs(y)),y.shape)
  l=y[ii];r=y[:,jj]
  # near a simple zero y is asymptotically rank one
  s=l@B@r
  if abs(s)<1e-14:return None
  step=y[ii,jj]/s
  if abs(step)<1.0e-8:return k-step,l,r,s
  if abs(step)>.55 or k.real<.5:return None
  k-=step
 return None
def valid(g):
 f,q=g(np.linspace(0,1,1000))
 return bool(min(f)>-.8 and max(f)<6 and max(abs(q))<40 and f[0]>.01 and int((np.diff(np.sign(f))!=0).sum())==2)
def optimize(h,power,c,d,m,k0,p=8,N=12):
 seed=profile(h,power,c,d);b=op.Block(p,m)
 weights=.125/np.arange(1,7)**.85
 z=np.zeros_like(weights);k=k0
 for i in range(N+1):
  op.graph=deform(seed,z)
  a=kernel(b,b.pencil(0),k)
  if a is None:break
  k,l,r,s=a
  yield dict(index=i,k=[k.real,k.imag],pars=z.tolist())
  if k.imag>.01 or i==N:break
  grad=[];e=1e-5
  for vel in np.diag(weights):
   op.graph=deform(seed,z+e*vel);A=b.mat(k,b.pencil(0))
   op.graph=deform(seed,z-e*vel);B=b.mat(k,b.pencil(0))
   grad.append(float((-l@(A-B)@r/(2*e*s)).imag))
  step=weights*np.array(grad)/np.linalg.norm(grad)
  for length in [1.,.5,.25,.125,.0625,.03125]:
   zp=z+length*step
   op.graph=deform(seed,zp)
   if not valid(op.graph):continue
   q=kernel(b,b.pencil(0),k)
   if q and q[0].imag>k.imag and abs(q[0]-k)<.3:
    z=zp;k=q[0];break
  else:break
if __name__=='__main__':
 data=[json.loads(s) for s in (root/'upper-box.jsonl').read_text().splitlines()]
 data=sorted([v for v in data if v['best7'][0]<6],key=lambda v:-v['best7'][1])[:18]
 with (root/'upper-opt.jsonl').open('w',encoding='utf8') as fp:
  for d in data:
   h,power,c,x,m=[d[key] for key in ['h','power','c','d','m']]
   out=list(optimize(h,power,c,x,m,complex(*d['best7'])))
   if not out:continue
   best=out[-1]
   results=[]
   for p in [10,12,14]:
    op.graph=deform(profile(h,power,c,x),best['pars']);b=op.Block(p,m)
    q=kernel(b,b.pencil(0),complex(*best['k']))
    results.append([float(q[0].real),float(q[0].imag)] if q else None)
   print(json.dumps(dict(seed=d,trace=out,recheck=results)),file=fp,flush=True)
   print(best['k'],results,flush=True)
