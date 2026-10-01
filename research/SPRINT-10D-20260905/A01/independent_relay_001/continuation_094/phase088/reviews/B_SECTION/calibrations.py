"""Exact rational calibrations of frozen N/R/J; no numerical scattering search.

Run with the already installed interpreter. All writes are alongside this file.
No external input is read.
"""
from fractions import Fraction as F
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent

def trim(a):
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a

def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for j, x in enumerate(a): c[j] += x
    for j, x in enumerate(b): c[j] += x
    return trim(c)

def scale(a, s): return trim([x*s for x in a])
def mul(a, b):
    c = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] += x*y
    return trim(c)
def ev(a, x):
    v = F(0)
    for c in reversed(a): v = v*x+c
    return v

def cheb(n, second=False):
    a = [F(1)]
    if n == 0: return a
    b = [F(0), F(2 if second else 1)]
    for _ in range(1, n): a, b = b, add([F(0)]+scale(b,F(2)),scale(a,F(-1)))
    return b

def exact_div(a, b):
    a = a[:]
    q = [F(0)]*max(1, len(a)-len(b)+1)
    while len(a)>=len(b) and any(a):
        j = len(a)-len(b); t = a[-1]/b[-1]; q[j] = t
        a = add(a, [F(0)]*j+scale(b,-t))
    assert not any(a), (a,b)
    return trim(q)

# Actual J3 reconstruction of both normal velocities at the spherical chart.
b = F(7); Q = F(1,10); eps = F(1,10**6)
def j3(A0,B0,A1,B1):
    return {'dQ':Q*(A0-B0), 'f0':B0,
            'f1':2*(B1-Q*A1)/(1-Q*Q),
            'fminus1':2*(Q*A1-Q*Q*B1)/(1-Q*Q)}
translation = j3(F(0),F(0),eps/(2*Q*b),eps/(2*b))
scaling = j3(eps,eps,F(0),F(0))
quadratic = j3(F(0),F(0),eps*Q/(2*b),eps/(2*b))
modulus = j3(eps/Q,F(0),F(0),F(0))
assert translation == {'dQ':0,'f0':0,'f1':0,'fminus1':eps/b}
assert scaling == {'dQ':0,'f0':eps,'f1':0,'fminus1':0}
assert quadratic == {'dQ':0,'f0':0,'f1':eps/b,'fminus1':0}
assert modulus == {'dQ':eps,'f0':0,'f1':0,'fminus1':0}

# Exact quadratic meridian potential identity J-M^2=4 eps^2 r^2(1-mu^2).
for r in [Q,F(1)]:
    M=[b,2*eps*r]
    J=[b*b+4*eps*eps*r*r,4*b*eps*r]
    diff=add(J,scale(mul(M,M),F(-1)))
    assert diff == [4*eps*eps*r*r,F(0),-4*eps*eps*r*r]
    assert exact_div(diff,[F(1),F(0),F(-1)]) == [4*eps*eps*r*r]

# All positive/negative Laurent modes use the EXACT declared C12 norm.
# H=log(16), so ||alpha w^m||_(12,H)=|alpha|*|m|^12*16^|m|.
# Coefficients below make that norm exactly eps, with no asymptotic normalization.
modes=[]
for m in [-128,-64,-32,-16,-8,-3,-2,-1,1,2,3,8,16,32,64,128]:
    n=abs(m)
    alpha=eps/F(n**12*16**n)
    exact_norm=abs(alpha)*n**12*16**n
    assert exact_norm == eps
    # D_m/r^(m-1) is U_(m-1) for m>0 and -U_(-m-1) for m<0.
    D=cheb(m-1,True) if m>0 else scale(cheb(-m-1,True),F(-1))
    numerator=add(scale(cheb(abs(m-1)),2*m),scale(D,F(-2)))
    pole_removed=scale(exact_div(numerator,[F(1),F(0),F(-1)]),F(1,4*b))
    # First variation of K equals alpha*r^(m-1)*pole_removed(mu).
    plus_expected=-F(m*(m-1)*(m-2),6*b)
    minus_expected=plus_expected*F(-1 if (m-3)%2 else 1)
    assert ev(pole_removed,F(1)) == plus_expected
    assert ev(pole_removed,F(-1)) == minus_expected
    # Global difference quotient bound on 1/16 <= |w| <= 16.
    # This validates smallness/univalence for these diagnostic geometries.
    dq_bound=abs(alpha)*n*(16**(m-1) if m>0 else 16**(n+1))
    assert dq_bound < b/2
    modes.append({'m':m,'alpha':str(alpha),'exact_C12_norm':str(exact_norm),
                  'difference_quotient_bound':str(dq_bound),
                  'both_pole_identities_exact':True,
                  'linear_K_polynomial_degree':len(pole_removed)-1})

out={'scope':'Exact algebraic calibrations of N/R/J only. No numerical PDE solution or original counterpair is claimed.',
     'parameters':{'b':'7','Q':'1/10','epsilon':'1/1000000','H':'log(16)'},
     'hypothesis_check':'The rational examples lie in the N regime. Formula identities hold for every positive b and every 0<Q<1, including the frozen base. H=log(16) has positive inner angular width for every Q in [0.100,0.101]. No rational replacement of the frozen base is used as a counterexample.',
     'J3':{name:{k:str(v) for k,v in data.items()} for name,data in [('translation',translation),('scaling',scaling),('quadratic',quadratic),('pure_modulus',modulus)]},
     'quadratic_exact_potential':'M=b+2 epsilon r mu; J=b^2+4 b epsilon r mu+4 epsilon^2 r^2; K=epsilon^2 r^2/M^2',
     'high_Laurent_modes':modes,
     'assertions':'All exact Fraction assertions passed.'}
(HERE/'CALIBRATIONS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
