"""Exact coefficient checks with Python's standard library only.

Finite exact checks, not a substitute for the all-index written proof.
The original SymPy attempt and its import failure are preserved separately.
"""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import json
import sys

def add(a,b):
    out=[F(0)]*max(len(a),len(b))
    for j,v in enumerate(a):out[j]+=v
    for j,v in enumerate(b):out[j]+=v
    return out
def scale(a,c):return [v*c for v in a]
def legendre(n):
    if n==0:return [F(1)]
    a,b=[F(1)],[F(0),F(1)]
    for j in range(1,n):
        a,b=b,scale(add(scale([F(0)]+b,2*j+1),scale(a,-j)),F(1,j+1))
    return b
def derivative(a):return [j*a[j] for j in range(1,len(a))]
def rf(x,n):
    ans=F(1)
    for j in range(n):ans*=x+j
    return ans
def integral_weighted_monomial_times(a,p):
    out=F(0)
    for j,v in enumerate(a):
        m=j+p
        if m%2==0:out+=v*(F(2,m+1)-F(2,m+3))
    return out

projection=[]
for n in range(9):
    cn=derivative(legendre(n+1))
    leading=cn[-1]
    norm=F(2*(n+1)*(n+2),2*n+3)
    assert leading==2**n*rf(F(3,2),n)/factorial(n)
    for r in range(6):
        observed=integral_weighted_monomial_times(cn,n+2*r)/norm
        claimed=F(factorial(n+2*r),factorial(n)*4**r*factorial(r))/(
            leading*rf(n+F(5,2),r))
        assert observed==claimed,(n,r,observed,claimed)
        projection.append({'n':n,'r':r,'coefficient':str(observed)})

angular=[]
for n in range(2,13):
    cn=derivative(legendre(n+1))
    observed=-cn[n-2]/cn[n]
    claimed=F(n*(n-1),1)/(4*(n+F(1,2)))
    assert observed==claimed
    if n>=4:
        observed2=cn[n-4]/cn[n]
        claimed2=F(n*(n-1)*(n-2)*(n-3),1)/(32*(n+F(1,2))*(n-F(1,2)))
        assert observed2==claimed2
    angular.append({'n':n,'first_lower_positive_ratio':str(observed)})

class Poly:
    """Rational polynomials in three variables D,z,xi."""
    def __init__(self,value=0):
        self.p={k:F(v) for k,v in value.items() if v} if isinstance(value,dict) else ({(0,0,0):F(value)} if value else {})
    def __add__(self,other):
        other=other if isinstance(other,Poly) else Poly(other)
        out=self.p.copy()
        for k,v in other.p.items():out[k]=out.get(k,F(0))+v
        return Poly(out)
    __radd__=__add__
    def __neg__(self):return Poly({k:-v for k,v in self.p.items()})
    def __sub__(self,other):return self+-1*other
    def __rsub__(self,other):return other+-self
    def __mul__(self,other):
        other=other if isinstance(other,Poly) else Poly(other)
        out={}
        for k,v in self.p.items():
            for h,w in other.p.items():
                q=tuple(a+b for a,b in zip(k,h))
                out[q]=out.get(q,F(0))+v*w
        return Poly(out)
    __rmul__=__mul__
    def __pow__(self,n):
        out=Poly(1)
        for _ in range(n):out=out*self
        return out
    def substitute(self,values):
        out=Poly()
        for k,v in self.p.items():
            term=Poly(v)
            for e,val in zip(k,values):term=term*val**e
            out=out+term
        return out
    def record(self):return [{'powers_D_z_xi':list(k),'coefficient':str(v)} for k,v in sorted(self.p.items())]

D,z,x=Poly({(1,0,0):1}),Poly({(0,1,0):1}),Poly({(0,0,1):1})
A=(D-z*z)*F(1,4)
B=(D-z*z)**2*F(1,32)+(5*z*z-D)*F(1,8)
delta=D-z*z+z*z*x*x
assert not (4*A+z*z*x*x-delta).p
c2_scaled_raw=32*(A+B)-12*z*z*x*x+z**4*x**4+8*A*z*z*x*x
c2_scaled_compact=delta**2+4*(D+3*z*z*(1-x*x))
assert not (c2_scaled_raw-c2_scaled_compact).p
special_delta=delta.substitute([z*z*(1-x*x),z,x])
assert not special_delta.p
special_c2_scaled=c2_scaled_compact.substitute([z*z*(1-x*x),z,x])
assert not (special_c2_scaled-16*z*z*(1-x*x)).p

# The radial second coefficient of y_b/y_a: use aa=D, bb=z as
# independent dummy indeterminates in this purely polynomial identity.
aa,bb=D,z
ya1,yb1=aa*F(1,4),bb*F(1,4)
ya2,yb2=aa*aa*F(1,32)-aa*F(1,8),bb*bb*F(1,32)-bb*F(1,8)
ratio2=yb2+ya1*ya1-ya2-yb1*ya1
ratio2_claim=(bb-aa)**2*F(1,32)-(bb-aa)*F(1,8)
assert not (ratio2-ratio2_claim).p

result={
    'arithmetic':'Python standard-library arbitrary integers and Fraction; no floating-point arithmetic',
    'python_version':sys.version,
    'projection_checks':projection,
    'angular_checks':angular,
    'c2_times_32_z_squared_xi_squared':c2_scaled_compact.record(),
    'z_equals_b_c1':'0',
    'z_equals_b_c2':'(1-xi^2)/(2xi^2)',
    'all_assertions_satisfied':True,
    'scope':'Exact finite algebra checks only. Whole-tail and limiting claims are proved in EXACT_OUTPUT_TRANSFER.md. No actual-N noncancellation test.'}
out=Path(__file__).with_name('exact_coefficient_checks_stdlib.json')
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_assertions_satisfied':True,'projection_count':len(projection),
    'angular_count':len(angular),'z_equals_b_c2':result['z_equals_b_c2'],'output':str(out)},indent=2))

