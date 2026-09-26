import json,math,cmath,time,sys
from pathlib import Path
import torus_scan_stdlib as ts
out=Path(__file__).parent
tag=sys.argv[1] if len(sys.argv)>1 else 'torus_candidate'
r=json.loads((out/(tag+'.json')).read_text())
cc=[complex(*c) for c in r['coefficients']];ys=r['source_locations'];d=(math.sin(.7),0.,math.cos(.7));pi=math.pi
def q(phi,theta):
 x,n=ts.surf(3.,.8,.15,phi,theta)
 return 1j*ts.dot(n,d)*cmath.exp(1j*ts.dot(x,d))+sum(ts.G(x,y,n)*c for y,c in zip(ys,cc))
def jac(p,t):
 h=1e-5;return (q(p+h,t)-q(p-h,t))/(2*h),(q(p,t+h)-q(p,t-h))/(2*h)
seeds=[]
for i in range(96):
 for j in range(9):
  p=2*pi*i/96;t=1.54+j*.0125;z=q(p,t)
  seeds.append((abs(z),p,t))
seeds.sort();sol=[]
for _,p,t in seeds[:20]:
 history=[]
 for it in range(15):
  z=q(p,t);a,b=jac(p,t);det=a.real*b.imag-a.imag*b.real
  history.append(dict(phi=p,theta=t,q=[z.real,z.imag],det_fd=det))
  if abs(z)<1e-12:break
  if abs(det)<1e-9:break
  dp=(z.real*b.imag-z.imag*b.real)/det;dt=(a.real*z.imag-a.imag*z.real)/det
  if abs(dp)+abs(dt)>.2:
   f=.2/(abs(dp)+abs(dt));dp*=f;dt*=f
  p=(p-dp)%(2*pi);t-=dt
 z=q(p,t)
 if abs(z)<1e-9 and 1.3<t<1.85 and not any(abs(cmath.phase(cmath.exp(1j*(p-v['phi']))))+abs(t-v['theta'])<1e-5 for v in sol):
  a,b=jac(p,t);sol.append(dict(phi=p,theta=t,q=[z.real,z.imag],jacobian_fd=[[a.real,b.real],[a.imag,b.imag]],det_fd=a.real*b.imag-a.imag*b.real,history=history))
report=dict(field=tag,scope='floating point roots of auxiliary finite-source normal trace; not physical zeros or a certificate',roots=sol)
(out/(tag+'_qzeros.json')).write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
