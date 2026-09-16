#!/usr/bin/env python3
"""Exact author checks for identities used in the new proof, not a PDE audit."""
from fractions import Fraction as F
from pathlib import Path
import math,json,argparse
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def dfac(n):return math.prod(range(n,0,-2)) if n>0 else 1
def moment(p,q):
 if p%2 or q%2:return F(0)
 return F(dfac(p-1)*dfac(q-1),dfac(p+q+1))
pol=[[F(1)],[F(0),F(1)]]
for n in range(1,10):
 nxt=[F(0)]*(n+2)
 for j,x in enumerate(pol[n]):nxt[j+1]+=F(2*n+1,n+1)*x
 for j,x in enumerate(pol[n-1]):nxt[j]-=F(n,n+1)*x
 pol.append(nxt)
def val(p,x):return sum((c*x**j for j,c in enumerate(p)),F(0))
def rotated(n,s):
 A=(s+1/s)/2;B=(s-1/s)/2;out={};powers=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
 for j,c in enumerate(pol[n]):
  for k in range(j+1):
   f=c*math.comb(j,k)*A**(j-k)*B**k;v=powers[k%4];key=(j-k,k)
   out[key]=add(out.get(key,(F(0),F(0))),(f*v[0],f*v[1]))
 return out
def inner(p,q):
 ans=F(0),F(0)
 for (j,k),x in p.items():
  for (l,m),y in q.items():
   mm=moment(j+l,k+m)
   if mm:
    z=mul(x,conj(y));ans=add(ans,(mm*z[0],mm*z[1]))
 return ans
def enc(x):return [str(x.numerator),str(x.denominator)]
checks=[]
for s in [F(1003,1000),F(51,50),F(3,2)]:
 rs=[rotated(n,s) for n in range(8)]
 for n in range(8):
  for m in range(8):
   got=inner(rs[n],rs[m]);want=val(pol[n],(s*s+s**-2)/2)/(2*n+1) if n==m else F(0)
   assert got==(want,F(0)),(s,n,m)
   checks.append({'s':enc(s),'n':n,'m':m,'sphere_average_real':enc(got[0]),'sphere_average_imaginary':enc(got[1])})
# Whole polynomial identities checked algebraically by exact rational evaluation;
# the RESULT gives their symbolic derivation and all-order proof.
proj=[]
for u in [F(-3,2),F(3,2),F(7,3)]:
 for x,y,z in [(F(2),F(3),F(1,4)),(F(-1,7),F(5,4),F(-2,3))]:
  al=F(-2,7);be=F(13,5);v=F(1,10)
  P=(x-u*y/v)/al;Q=y/v-be*z*P
  assert al*P+u*(Q+be*z*P)==x
  assert v*(Q+be*z*P)==y
  # Imag(gamma# V)/(alpha v) gives Q exactly.
  gam=(al+be*u*z,be*v*z);im=mul(conj(gam),(x,y))[1]
  assert Q==im/(al*v)
  proj.append({'u':enc(u),'x':enc(x),'y':enc(y),'P3_value':enc(z),'projection_p':enc(P),'projection_q':enc(Q)})
# all n induction step polynomial differences: upper a_n^2 <=1/(3n+1), lower a_n^2>=1/(4n)
ind=[]
for n in range(1,257):
 a=F(math.comb(2*n,n),4**n)
 assert a*a<=F(1,3*n+1) and a*a>=F(1,4*n)
 upper=(2*n+2)**2*(3*n+1)-(2*n+1)**2*(3*n+4)
 lower=(2*n+1)**2*(n+1)-(2*n+2)**2*n
 assert upper==n and lower==n+1
 ind.append({'n':n,'central_coefficient':enc(a),'upper_induction_difference':upper,'lower_induction_difference':lower})
# q auxiliary Taylor coefficients vanish through two radial derivatives by Helmholtz ODE.
b=F(7);al=F(-2,7);be=F(13,5)
f0=[F(0),al,-2*al/b,((6/b**2)-1)*al]
f3=[F(0),be,-2*be/b,((18/b**2)-1)*be]
q=[f3[j]-be*f0[j]/al for j in range(4)]
assert q[:3]==[0,0,0] and q[3]==12*be/b**2
out={'sphere_energy_checks':checks,'balanced_projection_checks':proj,'coefficient_bound_induction_checks':ind,'auxiliary_radial_derivatives':[enc(x) for x in q],'sphere_checks_count':len(checks),'new_identities_checks_status':'AUTHOR_EXACT_CHECKS_PASS','independent_audit':'NOT_RUN'}
(args.out/'identity_checks.json').write_text(json.dumps(out,indent=2));print('EXACT_ROTATION_CHECKS',len(checks),'PROJECTION_CHECKS',len(proj),'INDUCTION_CHECKS',len(ind))
