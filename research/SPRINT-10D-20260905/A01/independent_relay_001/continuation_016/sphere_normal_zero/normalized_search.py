import sys
from search import *

def norm_newton(x,mu):
    for it in range(60):
        if not 0.1<x<800 or not -1<mu<1:return None
        f,fx,fm=evaluate(x,mu)
        fx=fx-(2/x+1j*mu)*f
        fm=fm-1j*x*f
        jac=np.array([[fx.real,fm.real],[fx.imag,fm.imag]])
        try:step=np.linalg.solve(jac,np.array([f.real,f.imag]))
        except np.linalg.LinAlgError:return None
        if np.max(np.abs(step))<1e-7:
            return (float(x),float(mu),float(abs(f)),float(np.linalg.det(jac)),it)
        scale=max(1,abs(step[0])/min(x/2,20),abs(step[1])/.1)
        step/=scale
        x-=step[0];mu-=step[1]
    return None

roots=[];t=time.time()
for x0 in np.linspace(1,250,100):
  for m0 in np.r_[np.linspace(-.99,.99,31),1-10.**np.arange(-2,-9,-1)]:
    r=norm_newton(x0,m0)
    if r and all(abs(r[0]-s[0])+abs(r[1]-s[1])>1e-4 for s in roots):
        roots.append(r); print('CANDIDATE',r,flush=True)
  if int(x0)%25<3: print('progress',x0,len(roots),time.time()-t,flush=True)
(ROOT/'normalized_roots_diagnostic.json').write_text(json.dumps(roots,indent=2))
print('DONE',len(roots),time.time()-t)
