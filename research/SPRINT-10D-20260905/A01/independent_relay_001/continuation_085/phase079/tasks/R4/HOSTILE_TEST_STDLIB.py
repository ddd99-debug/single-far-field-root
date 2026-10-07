"""Exact Laurent-polynomial arithmetic over Q[i], standard library only.

P is a formal real nonzero indeterminate; substitute P=pi after verification.
No finite-mode physical-field approximation occurs.
"""
from fractions import Fraction as Q
import json

def gc(a):
    return a if isinstance(a, tuple) else (Q(a), Q(0))
def ga(a,b):
    a,b=gc(a),gc(b)
    return (a[0]+b[0],a[1]+b[1])
def gm(a,b):
    a,b=gc(a),gc(b)
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def mon(n,c=1):
    return {n:gc(c)} if gc(c)!=(0,0) else {}
def add(*ps):
    r={}
    for p in ps:
        for n,c in p.items():
            r[n]=ga(r.get(n,(0,0)),c)
    return {n:c for n,c in r.items() if c!=(0,0)}
def mul(a,b):
    r={}
    for n,c in a.items():
        for m,d in b.items():
            r[n+m]=ga(r.get(n+m,(0,0)),gm(c,d))
    return {n:c for n,c in r.items() if c!=(0,0)}
def scale(p,c):
    return mul(p,mon(0,c))
def conj(p):
    return {n:(a,-b) for n,(a,b) in p.items()}
def sub(a,b):
    return add(a,scale(b,-1))

I=(Q(0),Q(1))
P=mon(1)
one=mon(0)
# Values and derivatives from the displayed exact elementary formulas.
j=mon(-1)
jprime=mon(-2,-2)
h=add(mon(-1),mon(-2,I))
hprime=add(mon(-1,I),mon(-2,-2),mon(-3,(Q(0),Q(-2))))
W=sub(mul(jprime,h),mul(j,hprime))
wronskian_residual=add(W,mon(-2,I))
assert wronskian_residual == {}
# q1/k=3i W/h; clear denominators to compare with 3/(P+i).
den=add(P,mon(0,I))
q1_residual=sub(mul(scale(W,(Q(0),Q(3))),den),scale(h,3))
assert q1_residual == {}
# rho*M=-4 P^2/(P+i). Conjugation computes twice its real part.
num=mon(2,-4)
normden=mul(den,conj(den))
assert sub(normden,add(mon(2),one)) == {}
twice_real_num=add(mul(num,conj(den)),mul(conj(num),den))
pressure_residual=sub(twice_real_num,mon(3,-8))
assert pressure_residual == {}
print(json.dumps({
  'status':'EXACT_Q_I_LAURENT_IDENTITIES_PASSED',
  'formal_variable':'P, then substitute P=pi',
  'wronskian_residual_coefficients':wronskian_residual,
  'q1_crossmultiplied_residual_coefficients':q1_residual,
  'pressure_crossmultiplied_residual_coefficients':pressure_residual,
  'q1':'3*k/(pi+i)',
  'pressure_shift_for_real_lambda':'-8*pi^3*lambda/(pi^2+1)',
  'scope':'Exact low-mode integrals of one actual sphere response; no original counterpair.'
},indent=2))

