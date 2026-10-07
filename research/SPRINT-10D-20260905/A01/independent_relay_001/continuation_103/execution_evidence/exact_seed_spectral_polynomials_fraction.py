"""Six low degrees, exact integer/Fraction algebra only; no parameter scan."""
from fractions import Fraction as F
from math import comb
import json

def add(p,q):
    ans=p.copy()
    for key,value in q.items():
        ans[key]=ans.get(key,F(0))+value
        if not ans[key]: del ans[key]
    return ans

def scale(p,c): return {key:value*c for key,value in p.items() if value*c}

def mul(p,q):
    ans={}
    for (a,b),c in p.items():
        for (i,j),d in q.items(): ans=add(ans,{(a+i,b+j):c*d})
    return ans

def power(p,n):
    ans={(0,0):F(1)}
    for _ in range(n): ans=mul(ans,p)
    return ans

one={(0,0):F(1)}; aa={(1,0):F(1)}; bb={(0,1):F(1)}
rr={(1,0):F(1)}
C=[one,one]; D=[{},scale(rr,-1)]
for ell in range(1,6):
    C.append(add(scale(C[ell],2*ell+1),scale(mul(power(rr,2),C[ell-1]),-1)))
    D.append(add(scale(D[ell],2*ell+1),scale(mul(power(rr,2),D[ell-1]),-1)))

def at_b(p): return {(j,i):c for (i,j),c in p.items()}

def divide_b_minus_a(p):
    q={}; rem=p.copy()
    while rem:
        key=max(rem,key=lambda k:(k[1],k[0])); i,j=key
        assert j>0, ('nonzero remainder',rem)
        coeff=rem[key]; q=add(q,{(i,j-1):coeff})
        rem=add(rem,{(i,j):-coeff,(i+1,j-1):coeff})
    return q

def symmetric_TS(p):
    rem=p.copy(); ans={}
    while rem:
        i,j=max(rem,key=lambda k:(sum(k),k[0]))
        assert i>=j and (i+j)%2 == 0
        coeff=rem[i,j]; half=(i-j)//2
        rem=add(rem,scale(mul(power(mul(aa,bb),j),power(add(aa,bb),2*half)),-coeff))
        for k in range(half+1):
            ans=add(ans,{(j+half-k,k):coeff*comb(half,k)*4**(half-k)})
    # Independent exact back-substitution check to the original a,b quotient.
    restored={}; ss=power(add(bb,scale(aa,-1)),2)
    for (i,j),coeff in ans.items():
        restored=add(restored,scale(mul(power(mul(aa,bb),i),power(ss,j)),coeff))
    assert restored==p
    return ans

def repr_poly(p):
    return [{'T_power':i,'S_power':j,'coefficient':str(c)}
            for (i,j),c in sorted(p.items())]

rows=[]
seed_S={(2,0):F(2,5),(1,0):F(3),(0,0):F(15)}
for ell in range(1,7):
    numerator=add(mul(at_b(C[ell]),D[ell]),scale(mul(at_b(D[ell]),C[ell]),-1))
    quotient=divide_b_minus_a(numerator)
    assert at_b(quotient)==quotient
    in_TS=symmetric_TS(quotient)
    seed={}
    for (i,j),coeff in in_TS.items():
        seed=add(seed,scale(mul(power(aa,i),power(seed_S,j)),coeff))
    # A degree-n polynomial on [49/10,5] lies between its Bernstein coefficients.
    shifted={}; lo=F(49,10); width=F(1,10)
    for (n,j),coeff in seed.items():
        assert j==0
        for k in range(n+1): shifted=add(shifted,{(k,0):coeff*comb(n,k)*lo**(n-k)*width**k})
    deg=max((i for i,j in shifted),default=0)
    bern=[sum((shifted.get((j,0),F(0))*F(comb(k,j),comb(deg,j)) for j in range(k+1)),F(0))
          for k in range(deg+1)]
    sign='ZERO' if not seed else ('POSITIVE' if min(bern)>0 else ('NEGATIVE' if max(bern)<0 else 'UNDETERMINED'))
    rows.append({'ell':ell,'quotient_T_S':repr_poly(in_TS),'seed_polynomial':repr_poly(seed),
                 'Bernstein_coefficients':[str(c) for c in bern],'sign_on_T_49_10_to_5':sign})

print(json.dumps({'grade':'AUTHOR_EXACT_SYMBOLIC_CHECK_ONLY',
 'normalization':'a^(ell+1)*b^(ell+1)*phi_ell(b)/(b-a)',
 'seed_relation':'S=(b-a)^2=4*pi^2=(2*T^2+15*T+75)/5',
 'seed_interval_requires_separate_pi_or_old_radius_bounds':True,
 'rows':rows,'new_float_scattering':0,'parameter_scan':False,'old_certificate_replay':False,
 'no_spectral_or_physical_verdict_from_script_alone':True},indent=2))
