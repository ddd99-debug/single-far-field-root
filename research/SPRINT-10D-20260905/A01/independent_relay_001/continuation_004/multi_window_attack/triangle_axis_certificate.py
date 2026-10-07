"""Arb certificate for the regular-triangle quadratic axis obstruction.

All root enclosures, finite terms and the analytic infinite tail are rigorous.
This certifies a coefficient in an auxiliary Poisson-field model, not a
physical scattering counterexample or a native verifier result.
"""
from fractions import Fraction
from math import comb
from pathlib import Path
import json
import sys
import flint
from flint import arb, fmpq, ctx

ctx.prec = 768

def A(q):
    if isinstance(q, Fraction):
        return arb(fmpq(q.numerator, q.denominator))
    return arb(q)

def root_bracket(lo, hi, increasing):
    lo, hi = Fraction(lo), Fraction(hi)
    def f(q):
        x=A(q)
        return x.sin()-x*x.cos()
    assert (f(lo)<0 and f(hi)>0) if increasing else (f(lo)>0 and f(hi)<0)
    enclosure=arb(A((lo+hi)/2), A((hi-lo)/2))
    derivative=enclosure*enclosure.sin()
    assert derivative>0 if increasing else derivative<0
    for _ in range(180):
        mid=(lo+hi)/2
        val=f(mid)
        assert val>0 or val<0
        if (val<0)==increasing:
            lo=mid
        else:
            hi=mid
    enclosure=arb(A((lo+hi)/2), A((hi-lo)/2))
    return lo,hi,enclosure

alo,ahi,a=root_bracket('4.4','4.6',False)
rlo,rhi,R=root_bracket('7.7','7.8',True)
assert a>arb.pi() and a<3*arb.pi()/2
assert R>2*arb.pi() and R<5*arb.pi()/2

def jl(l,x):
    return (arb.pi()/(2*x)).sqrt()*x.bessel_j(A(Fraction(2*l+1,2)))

other_denominators={}
for l in range(8):
    if l==1:
        continue
    value=jl(l,R)
    assert not value.contains(0)
    other_denominators[str(l)]=value.str(45)
assert 72>R*R  # l>=8: centrifugal Rayleigh lower bound excludes zeros.

L=100
finite=arb(0)
for l in range(2,L+1,2):
    p0=Fraction((-1)**(l//2)*comb(l,l//2),2**l)
    p2=-l*(l+1)*p0
    denominator=jl(l,R)
    assert not denominator.contains(0)
    finite+=(2*l+1)*jl(l,a)/denominator*A(p2)

# For l>=M, the alternating spherical-Bessel series gives
# 0<j_l(a)/j_l(R)<=q^l/[1-Rmax^2/(2(2M+3))].
# |P_l''(0)|<=l(l+1). Summation below bounds all l, including odd l.
M=L+1
q=A(ahi/rlo)
C=1/(1-A(rhi*rhi)/A(2*(2*M+3)))
assert q>0 and q<1 and C>0
s0=1/(1-q)
s1=q/(1-q)**2
s2=q*(1+q)/(1-q)**3
s3=q*(1+4*q+q*q)/(1-q)**4
tail=C*q**M*((2*M**3+3*M*M+M)*s0+(6*M*M+6*M+1)*s1+(6*M+3)*s2+2*s3)
total=finite+arb(0,tail.upper())
assert not total.contains(0)
quadratic=3*total/(32*arb.pi()*R*R*a*a)
assert not quadratic.contains(0)

report={
    'scope':'Exact regular-triangle Poisson-model quadratic coefficient at first j1 zero and second j1 pole; k scaled to 1.',
    'precision_bits':ctx.prec,
    'python_version':sys.version,
    'python_flint_version':flint.__version__,
    'flint_version':getattr(flint,'__FLINT_VERSION__','UNAVAILABLE'),
    'root_a':a.str(60), 'root_R':R.str(60),
    'a_rational_lower':str(alo),'a_rational_upper':str(ahi),
    'R_rational_lower':str(rlo),'R_rational_upper':str(rhi),
    'other_low_degree_denominators':other_denominators,
    'large_degree_nonresonance':'For l>=8, l(l+1)>=72>R^2.',
    'finite_cutoff':L,
    'finite_S2_sum':finite.str(60),
    'absolute_tail_bound':tail.str(50),
    'S2_with_infinite_tail':total.str(50),
    'quadratic_B':quadratic.str(50),
    'nonzero_coefficient_certified':True,
    'original_counterexample':False,
    'native_verifier_run':False,
}
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:report[k] for k in ['root_a','root_R','finite_S2_sum','absolute_tail_bound','S2_with_infinite_tail','quadratic_B','nonzero_coefficient_certified']},indent=2))
