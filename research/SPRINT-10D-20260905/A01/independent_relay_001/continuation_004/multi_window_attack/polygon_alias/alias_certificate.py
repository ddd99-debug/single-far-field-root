"""Bounded Arb check of first-alias coefficients for N=4,5,6 only.

Independent output path; never imports or executes the frozen triangle script.
The full analytic tail is included. No native/physical certificate is claimed.
"""
from fractions import Fraction
from math import factorial
from pathlib import Path
import json,sys,flint
from flint import arb,fmpq,ctx
ctx.prec=768

def A(q):
    return arb(fmpq(q.numerator,q.denominator)) if isinstance(q,Fraction) else arb(q)

def root_bracket(lo,hi,increasing):
    lo,hi=Fraction(lo),Fraction(hi)
    def f(q):
        z=A(q)
        return z.sin()-z*z.cos()
    assert (f(lo)<0 and f(hi)>0) if increasing else (f(lo)>0 and f(hi)<0)
    z=arb(A((lo+hi)/2),A((hi-lo)/2))
    assert z*z.sin()>0 if increasing else z*z.sin()<0
    for _ in range(180):
        mid=(lo+hi)/2
        v=f(mid)
        assert v>0 or v<0
        if (v<0)==increasing: lo=mid
        else: hi=mid
    return lo,hi,arb(A((lo+hi)/2),A((hi-lo)/2))

alo,ahi,a=root_bracket('4.4','4.6',False)
rlo,rhi,R=root_bracket('7.7','7.8',True)
assert arb.pi()<a and a<3*arb.pi()/2
assert 2*arb.pi()<R and R<5*arb.pi()/2

def jl(l,z):
    return (arb.pi()/(2*z)).sqrt()*z.bessel_j(A(Fraction(2*l+1,2)))

low={}
for l in range(8):
    if l==1: continue
    v=jl(l,R)
    assert not v.contains(0)
    low[str(l)]=v.str(40)
assert R*R<72

L=100
M=L+1
q=A(ahi/rlo)
C=1/(1-A(rhi*rhi)/A(2*(2*M+3)))
assert 0<q and q<1 and C>0
results=[]
for N in [4,5,6]:
    m=N-1
    finite=arb(0)
    for l in range(m,L+1,2):
        derivative=Fraction((-1)**((l-m)//2)*factorial(l+m),2**l*factorial((l-m)//2)*factorial((l+m)//2))
        denominator=jl(l,R)
        assert not denominator.contains(0)
        finite+=(2*l+1)*jl(l,a)/denominator*A(derivative)
    # Exact coefficient formula gives |P_l^(m)(0)| <= (l+m)!/l! <= (2l)^m.
    # For l>=M, successive l^(m+1)q^l ratios are <=q(1+1/M)^(m+1).
    ratio=q*A(Fraction(M+1,M))**(m+1)
    assert ratio<1
    tail=3*2**m*C*M**(m+1)*q**M/(1-ratio)
    total=finite+arb(0,tail.upper())
    coefficient=N*total/(4*arb.pi()*R*R*2**m*factorial(m)*a**m)
    assert not total.contains(0)
    assert not coefficient.contains(0)
    results.append({'N':N,'m':m,'finite_sum':finite.str(55),'absolute_tail_bound':tail.str(45),'full_sum':total.str(45),'first_alias_B':coefficient.str(45),'nonzero_certified':True})

report={
    'scope':'First aliases for regular N-gons N=4,5,6 at first j1 zero a and second j1 pole R; k=1.',
    'precision_bits':ctx.prec,'python_version':sys.version,'python_flint_version':flint.__version__,'flint_version':getattr(flint,'__FLINT_VERSION__','UNAVAILABLE'),
    'a':a.str(60),'R':R.str(60),
    'a_lower':str(alo),'a_upper':str(ahi),'R_lower':str(rlo),'R_upper':str(rhi),
    'low_degree_nonresonance':low,'large_degree_nonresonance':'l>=8 implies l(l+1)>=72>R^2',
    'cutoff':L,'results':results,'all_N_nonvanishing_claimed':False,'native_verifier_run':False,'physical_counterexample':False,
}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results,indent=2))
