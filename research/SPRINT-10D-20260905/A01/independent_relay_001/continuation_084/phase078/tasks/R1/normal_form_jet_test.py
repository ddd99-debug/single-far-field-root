"""Exact finite Taylor-jet audit using standard-library rational arithmetic.

The full analytic proof is in PROOF_AND_FAILURE.md. This execution does not
claim that a finite jet proves a complete scattering field or a full identity.
Monomials use exponents (x,y,z,k), retaining the prescribed symbolic k.
"""
from fractions import Fraction as Q
from math import factorial
import json

def add(a,b):
    c = a.copy()
    for mon,coef in b.items():
        c[mon] = c.get(mon,Q(0)) + coef
        if not c[mon]: del c[mon]
    return c

def derivative(a,axis):
    c = {}
    for mon,coef in a.items():
        if mon[axis]:
            m=list(mon); m[axis]-=1
            c[tuple(m)] = coef*mon[axis]
    return c

def k2(a):
    return {(i,j,l,n+2):q for (i,j,l,n),q in a.items()}

def helmholtz(a):
    b=k2(a)
    for axis in range(3): b=add(b,derivative(derivative(a,axis),axis))
    return b

def truncate(a,degree):
    return {m:q for m,q in a.items() if sum(m[:3])<=degree}

u={(0,0,2*n+1,2*n+1):Q((-1)**n,factorial(2*n+1)) for n in range(5)}
v={}
for n in range(1,6):
    v[(2*n,0,0,2*n)]=Q((-1)**n,factorial(2*n))
    v[(0,2*n,0,2*n)]=-Q((-1)**n,factorial(2*n))

assert truncate(helmholtz(u),7)=={}
assert truncate(helmholtz(v),8)=={}
assert truncate(u,1)=={(0,0,1,1):Q(1)}
assert truncate(v,1)=={}
assert truncate(v,2)=={(2,0,0,2):Q(-1,2),(0,2,0,2):Q(1,2)}

print(json.dumps({
 'scope':'finite exact Taylor-jet audit of an auxiliary entire Helmholtz example',
 'runtime':'standard library only; original missing-SymPy attempt retained',
 'u':'sin(k*z)',
 'v':'cos(k*x)-cos(k*y)',
 'real_Helmholtz_residual_through_spatial_degree_7':{},
 'imag_Helmholtz_residual_through_spatial_degree_8':{},
 'Jacobian_origin':[['0','0','k'],['0','0','0']],
 'rank_origin_for_k_positive':1,
 'remaining_trace_quadratic':'(k^2/2)*(y^2-x^2)',
 'full_analytic_argument':'Re F=0 forces z=0 locally; cos(k*x)-cos(k*y)=-2*sin(k*(x+y)/2)*sin(k*(x-y)/2), so zeros are two lines',
 'physical_status':'Not a physical coefficient-one-plane scattering field; diagnostic only',
 'assertions_passed':5
},indent=2))
