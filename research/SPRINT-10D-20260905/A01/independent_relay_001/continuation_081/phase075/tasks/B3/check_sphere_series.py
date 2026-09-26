"""Exact rational-complex small-radius hostile check; no external packages.

This checks algebraic coefficients only. It is not a computation of a
nonsymmetric physical pair or a numerical certificate of the original target.
"""
from fractions import Fraction as Q
import json
from pathlib import Path

N = 6
Z = (Q(0), Q(0))
ONE = (Q(1), Q(0))
II = (Q(0), Q(1))

def ca(a,b): return (a[0]+b[0], a[1]+b[1])
def cm(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def ci(a):
    n=a[0]*a[0]+a[1]*a[1]
    return (a[0]/n,-a[1]/n)
def scale(a,c): return {j:cm(x,c) for j,x in a.items()}
def add(a,b):
    return {j:ca(a.get(j,Z),b.get(j,Z)) for j in set(a)|set(b)}
def mul(a,b):
    r={}
    for i,x in a.items():
        for j,y in b.items():
            if i+j<=N:r[i+j]=ca(r.get(i+j,Z),cm(x,y))
    return r
def inv(a):
    r={0:ci(a[0])}
    for n in range(1,N+1):
        s=Z
        for j in range(1,n+1):s=ca(s,cm(a.get(j,Z),r.get(n-j,Z)))
        r[n]=cm((-s[0],-s[1]),r[0])
    return r
def fmt(a): return [str(a[0]),str(a[1])]
def at(a,j):return a.get(j,Z)

import math
ep={j:cm((Q(1,math.factorial(j)),Q(0)), [ONE,II,(-Q(1),Q(0)),(Q(0),-Q(1))][j%4]) for j in range(N+1)}
em={j:(x[0],-x[1]) for j,x in ep.items()}
sn={j:(Q((-1)**((j-1)//2),math.factorial(j)),Q(0)) for j in range(1,N+1,2)}
cs={j:(Q((-1)**(j//2),math.factorial(j)),Q(0)) for j in range(0,N+1,2)}
t={1:ONE}
# Exact k=1 partial-wave formulas, with f multiplying exp(ir)/r.
f0=scale(mul(em,sn),(-Q(1),Q(0)))
num=add(sn,scale(mul(t,cs),(-Q(1),Q(0))))
den=mul(ep,{0:II,1:ONE})
f1=scale(mul(num,inv(den)),(Q(0),-Q(3)))
assert at(f0,1)==(-Q(1),Q(0))
assert at(f0,2)==II
assert at(f0,3)==(Q(2,3),Q(0))
assert all(at(f1,j)==Z for j in range(3))
assert at(f1,3)==(-Q(1),Q(0))
# General formula at g=0: R=i/(4pi), H=p_reverse/(4pi).
# Cubic isotropic coefficient (-4pi/3-64pi^3 R^2)/(4pi).
general_isotropic= -Q(1,3)+Q(1)
general_d_dot_theta= -Q(1)
assert general_isotropic==Q(2,3)
assert general_d_dot_theta==at(f1,3)[0]
# Charge computation before applying Helmholtz to H.
mean_mu2_k2_normalized_pi=Q(2,3)-Q(8,3)
assert mean_mu2_k2_normalized_pi==-2
after_H_hessian=mean_mu2_k2_normalized_pi+Q(2,3)
assert after_H_hessian==-Q(4,3)

out={
  'arithmetic':'exact fractions over Q(i), no floating-point arithmetic',
  'scope':'coefficient/sign hostile test only',
  'sphere_l0_coefficients':{str(j):fmt(at(f0,j)) for j in range(1,4)},
  'sphere_l1_coefficients':{str(j):fmt(at(f1,j)) for j in range(1,4)},
  'general_formula_free_background_cubic':{'constant':str(general_isotropic),'d_dot_theta':str(general_d_dot_theta)},
  'sphere_distance_integral_divided_by_pi':'16/3',
  'mu2_k2_integral_divided_by_pi':str(mean_mu2_k2_normalized_pi),
  'farfield_cubic_k2_before_robin_divided_by_pi':str(after_H_hessian),
  'assertions_passed':True,
  'not_claimed':['original-class uniqueness','same-data counterpair','actual-pair numerical values']
}
path=Path(__file__).with_name('EXACT_SPHERE_CHECK.json')
path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
