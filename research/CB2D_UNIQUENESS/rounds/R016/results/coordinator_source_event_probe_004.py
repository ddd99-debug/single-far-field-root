"""Discovery-only actual circular q and real shape sensitivity at one point.
No new geometry, source-zero existence, exact lock or paid Newton radius is claimed.
All first variations start from the full outgoing Dirichlet response formula.
"""
from pathlib import Path
import math,cmath,json,datetime
gamma=.577215664901532860606512090082402431
def J(n,x):
 t=(x/2)**n/math.factorial(n);ts=[t]
 for j in range(1,100):t*=-(x*x/4)/(j*(n+j));ts.append(t)
 return math.fsum(ts)
def harm(n):return math.fsum(1/j for j in range(1,n+1))
def Y(n,x):
 neg=math.fsum(math.factorial(n-j-1)/math.factorial(j)*(x/2)**(2*j-n) for j in range(n));t=(x/2)**n/math.factorial(n);ts=[]
 for j in range(100):
  if j:t*=-(x*x/4)/(j*(n+j))
  ts.append(t*(harm(j)+harm(n+j)-2*gamma))
 return (2*math.log(x/2)*J(n,x)-neg-math.fsum(ts))/math.pi
lo,hi=7.,7.1
for _ in range(60):
 mid=(lo+hi)/2
 if J(1,lo)*J(1,mid)>0:lo=mid
 else:hi=mid
b=(lo+hi)/2
HH={n:complex(J(n,b),Y(n,b)) for n in range(50)}
def q(n):return -2j*1j**abs(n)/(math.pi*b*HH[abs(n)])
def lam(n):m=abs(n);return m/b-HH[m+1]/HH[m]
def ev(c,theta):return sum(z*cmath.exp(1j*n*theta) for n,z in c.items())
qs={n:q(n) for n in range(-32,33)}
angle=min((2*math.pi*j/8192 for j in range(8192)),key=lambda th:abs(ev(qs,th)))
base=ev(qs,angle);controls=[]
for ell in range(3,9):
 for kind in ['cos','sin']:
  gp,gm=(.5,.5) if kind=='cos' else (-.5j,.5j)
  ds={n:-(lam(n)+1/b)*(gp*q(n-ell)+gm*q(n+ell)) for n in range(-32,33)}
  controls.append({'ell':ell,'kind':kind,'value':ev(ds,angle),'coeffs':ds})
rows=[]
for i,c in enumerate(controls):
 for d in controls[i+1:]:
  v,w=c['value'],d['value'];det=(v.conjugate()*w).imag
  if abs(det)<1e-14:continue
  t1=(-base.real*w.imag+base.imag*w.real)/det
  t2=(-v.real*base.imag+v.imag*base.real)/det
  cost=abs(t1)*(1+c['ell']+c['ell']**2)+abs(t2)*(1+d['ell']+d['ell']**2)
  rows.append({'controls':[(c['ell'],c['kind']),(d['ell'],d['kind'])],'linear_steps':[t1,t2],'real_jacobian_determinant':det,'C2_coefficient_cost_upper_for_linear_step':cost,'linear_residual':abs(base+t1*v+t2*w)})
rows.sort(key=lambda x:x['C2_coefficient_cost_upper_for_linear_step'])
# Exact before numerical evaluation: integral g Im(conj(q) qdot) ds
# equals minus the outgoing boundary-flux quadratic form for boundary g*q.
phase=[]
for c in controls:
 ell=c['ell'];gp,gm=(.5,.5) if c['kind']=='cos' else (-.5j,.5j)
 z={n:gp*q(n-ell)+gm*q(n+ell) for n in range(-32,33)}
 val=-2*math.pi*b*math.fsum(abs(v)**2*lam(n).imag for n,v in z.items())
 phase.append({'ell':ell,'kind':c['kind'],'phase_work_finite':val})
out={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'AUTHOR_FLOAT_DISCOVERY_ONLY','b_float':b,'theta_sample_min':angle,'q_value':[base.real,base.imag],'q_modulus':abs(base),'best_linear_two_control_trials':rows[:10],'phase_work':phase,'new_geometry':False,'nonlinear_zero_or_lock':False,'tail_or_interval_certified':False,'warning':'A real rank-two point sensitivity and a formal linear zero do not pay the full nonlinear shape correction or spectral lock.'}
p=Path(__file__).with_name('COORDINATOR_SOURCE_EVENT_PROBE_004.json')
with p.open('x',encoding='utf-8') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps(out))
