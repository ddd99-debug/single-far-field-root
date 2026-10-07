from pathlib import Path
import json,io,contextlib,cmath,math
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={'__file__':str(p/'angle.py'),'__name__':'angle_for_diagonal_test'}
log=io.StringIO()
with contextlib.redirect_stdout(log):exec(compile((p/'angle.py').read_bytes(),str(p/'angle.py'),'exec'),ns)
(p/'test.log').write_bytes(log.getvalue().encode())
C,R=ns['C'],ns['R'];absR=ns['absR'];sqrtR=ns['sqrtR']
b=ns['b'];B=ns['Ab'];Bp=ns['Abp'];D=ns['D2']
def csqrt(z):
 mag=absR(z)
 assert z.im.lo>0 or z.im.hi<0
 s=1 if z.im.lo>0 else -1
 return C(sqrtR((mag+z.re)/2),s*sqrtR((mag-z.re)/2))
disc=4*B*B-12*D*C(b);sq=csqrt(disc)
equator=[]
for s in [1,-1]:
 x=(-2*B+s*sq)/(6*D)
 rho=C(b)+B*x+D*x*x
 residual=Bp*x
 assert absR(residual).lo>0
 equator.append({'xi':x.ser(),'abs_xi':absR(x).ser(),'rho':rho.ser(),'polar_stationarity_residual':residual.ser(),'abs_polar_residual':absR(residual).ser()})
def midR(x):return float((x.lo+x.hi)/2)
def mid(x):return complex(midR(x.re),midR(x.im))
bb=midR(b);dd=mid(D);cb=midR(ns['cb'])
gg={l:mid(ns['T'][l]*g) for l,g in ns['G'].items()}
def profiles(z):
 prev=[1+0j,0j,0j,0j,0j];cur=[z,1+0j,0j,0j,0j]
 out=[0j,0j,0j]
 for l in range(1,65):
  nxt=[((2*l+1)*(z*cur[j]+(j*cur[j-1] if j else 0))-l*prev[j])/(l+1) for j in range(5)]
  n=l+1
  for j in range(3):out[j]-=gg[n]*nxt[j+2]/cb
  prev,cur=cur,nxt
 return out
def fun(z,x):
 A,Ap,App=profiles(z)
 rho=bb+A*x+dd*x*x
 f=bb+2*A*x+3*dd*x*x
 g=(1-z*z)*Ap*x+2*z*rho
 fz=2*Ap*x;fx=2*A+6*dd*x
 gz=(1-z*z)*App*x+2*rho
 gx=(1-z*z)*Ap+2*z*(A+2*dd*x)
 return f,g,fz,fx,gz,gx,rho
roots=[]
for zr in [-.8,-.4,0,.4,.8]:
 for zi in [-.4,0,.4]:
  for sg in [1,-1]:
   z=complex(zr,zi);x=sg*cmath.sqrt(-bb/(3*dd))
   for it in range(60):
    if abs(z)>2 or abs(x)>.2:break
    f,g,fz,fx,gz,gx,rho=fun(z,x)
    det=fz*gx-fx*gz
    if abs(det)<1e-20:break
    dz=(f*gx-fx*g)/det;dx=(fz*g-f*gz)/det
    fac=min(1,.3/max(abs(dz),1e-100),.02/max(abs(dx),1e-100))
    z-=fac*dz;x-=fac*dx
    if abs(f)+abs(g)<1e-10:
     if not any(abs(z-r[0])+abs(x-r[1])<1e-6 for r in roots):roots.append((z,x))
     break
def serz(z):return [z.real,z.imag]
out={'scope':'ACTUAL geometry diagonal source test. Directed equatorial roots and nonzero polar stationarity residuals include the canonical infinite-tail enclosures. Subsequent two-complex-variable roots use finite head and double arithmetic ONLY: exploratory locations, NOT certified roots, NOT source amplitudes or asymptotics.', 'Ab':B.ser(),'Ab_prime':Bp.ser(),'D':D.ser(),'equatorial_xi_stationary_points':equator,'exploratory_joint_roots':[{'mu':serz(z),'xi':serz(x),'abs_mu':abs(z),'abs_xi':abs(x),'rho':serz(fun(z,x)[-1]),'residual':abs(fun(z,x)[0])+abs(fun(z,x)[1])} for z,x in roots],'finite_head_degree':65,'all_directed_assertions_passed':True}
(p/'test.json').write_bytes(json.dumps(out,indent=2).encode())
print(json.dumps(out,indent=2))
