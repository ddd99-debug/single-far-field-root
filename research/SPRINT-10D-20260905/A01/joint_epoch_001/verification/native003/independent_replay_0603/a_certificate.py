"""Exact finite algebra checks for A's moving-geometry obstruction.

Uses only standard-library integer/Fraction arithmetic. The infinite theorem
and physical scope are supplied in SCOPED_PROOF.md; this is not a PDE proof
or a floating-point residual test.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json, hashlib

def mul_real(v,c): return (v[0]*c,v[1]*c)
def sub(u,v): return (u[0]-v[0],u[1]-v[1])
def coeff(l,m):
    return Q(factorial(2*m)*factorial(l+m),2**(2*m)*factorial(m)**2*factorial(l-m))

checks=0
for r in [Q(7,10),Q(77,100),Q(1),Q(3,2),Q(7)]:
    # v_l=r exp(-ir) h_l(r); v_0=-i, v_1=-1-i/r.
    vals=[(Q(0),Q(-1)),(Q(-1),-1/r)]
    for l in range(1,24): vals.append(sub(mul_real(vals[l],Q(2*l+1)/r),vals[l-1]))
    for l,(re,im) in enumerate(vals):
        lhs=re*re+im*im
        rhs=sum((coeff(l,m)/r**(2*m) for m in range(l+1)),Q(0))
        assert lhs==rhs
        checks+=1
        for m in range(1,l+1):
            j=l-m+1
            assert coeff(l,m-1)/coeff(l,m)<=Q(1,j)

rho=Q(1,6)
band_ratio=Q(8,5)*rho+Q(6,5)*rho**2+Q(8,5)*rho**3
assert band_ratio==Q(83,270)<Q(1,3)
# pi^2<10, P<5, b>6 give a<5/6, so A(1/n)<1 for n>=10.
rows=[]
for n in [10,16,32,64,100]:
    assert Q(5,6)*(1+Q(1,n))<1
    assert (n+1)**n >= 2*n**n
    # Analytic magnitude bound yields |d_(n^2)|>2^(n-1).
    rows.append({'parameter_exact':f'1/{n}','harmonic_degree':n*n,
                 'defect_ratio_lower_bound':str(2**(n-1)-1),
                 'bound_type':'strict lower bound via exact positive Hankel magnitude lemma'})

result={'status':'EXACT_FINITE_ALGEBRA_CHECKS_PASSED',
        'finite_hankel_identities_checked':checks,
        'critical_band_ratio_upper':str(band_ratio),
        'radius_and_binomial_bounds':rows,
        'scope':'Exact finite algebra supporting the analytic infinite-mode theorem; not terminal scattering equality.',
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))

