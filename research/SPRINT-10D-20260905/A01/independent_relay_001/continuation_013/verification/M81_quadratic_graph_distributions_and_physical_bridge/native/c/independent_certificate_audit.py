"""Fresh tail reconstruction and complex error audit; no model or environment changes."""
from fractions import Fraction as F
from pathlib import Path
import json,argparse
from flint import arb,acb,fmpq,ctx
ctx.prec=384
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--output',default='INDEPENDENT_CERTIFICATE_AUDIT.json')
args=parser.parse_args()
assert Path(args.output).name==args.output
given=json.loads((root/'SUPPLIED_GRAPH_CHECKS.json').read_text())
replay=json.loads((root/'GRAPH_CHECKS.json').read_text())
assert given==replay
assert json.loads((root/'SUPPLIED_PARABOLOID_INTEGRALS.json').read_text())==json.loads((root/'PARABOLOID_INTEGRALS.json').read_text())
e=given['eigenfunction']; N=80
b=[F(1),F(3,2)]; db=[F(0),F(1,4)]
for n in range(2,N):
    b.append((24*b[-1]+b[-2])/(16*n*n))
    db.append((4*b[n-1]+24*db[-1]+db[-2])/(16*n*n))
A=F(6,4*N*N); B=F(1,16*N*N)
tail=((A+B)*b[-1]+B*b[-2])/(1-A-B)
dtail=((A+B)*db[-1]+B*db[-2]+(b[-1]+tail)/(4*N*N))/(1-A-B)
Ar=A*F(N,N-1); Br=B*F(N,N-2)
rtail=2*((Ar+Br)*(N-1)*b[-1]+Br*(N-2)*b[-2])/(1-Ar-Br)
assert A+B<1 and Ar+Br<1
for name,v in [('coefficient_tail_bound',tail),('parameter_derivative_tail_bound',dtail),('radial_derivative_tail_bound',rtail)]:assert v==F(e[name])
def aq(v):return arb(fmpq(v.numerator,v.denominator))
def pad(v,bound):return v+arb(0,aq(bound))
# Independently form exact coefficient polynomials in lambda, then evaluate.
polys=[[F(1)]]
for n in range(1,N):
    pn=[F(0)]*(n+1)
    for j,v in enumerate(polys[n-1]):pn[j+1]-=v/(4*n*n)
    if n>=2:
        for j,v in enumerate(polys[n-2]):pn[j]-=v/(16*n*n)
    polys.append(pn)
def ev(poly,lam):
    v=arb(0)
    for c in reversed(poly):v=v*lam+aq(c)
    return v
def vals(lam):
    aa=[ev(p,lam) for p in polys]
    dd=[ev([j*p[j] for j in range(1,len(p))],lam) for p in polys]
    return pad(sum(aa,arb(0)),tail),pad(sum(dd,arb(0)),dtail),pad(sum((2*n*v for n,v in enumerate(aa)),arb(0)),rtail)
assert vals(arb(5))[0]>0 and vals(arb(6))[0]<0
assert vals(arb(aq(F(11,2)),aq(F(1,2))))[1]<0
left,right=F(e['lambda_left']),F(e['lambda_right'])
assert right-left==F(1,2**210)
assert vals(aq(left))[0]>0 and vals(aq(right))[0]<0
lam=arb(aq((left+right)/2),aq((right-left)/2))
value,dvalue,radial=vals(lam)
assert value.contains(0) and not radial.contains(0)
assert radial.overlaps(arb(e['radial_derivative_at_one']))
# The displayed complex box, not its separate component bounds, controls the error.
re_radius=F(443,10**31); im_radius=F(181,10**31)
error_squared=re_radius**2+im_radius**2
assert error_squared<F(5,10**29)**2
error_bound=aq(error_squared).sqrt()
# Recompute the derivative integral using freshly reconstructed radial interval,
# a symmetry reduction and partition different from the supplied whole-interval call.
ctx.prec=256
T=80
def fun(t,analytic):
    return (1/t.cosh())*(acb(0,1)*(-t.tanh()/4-lam*t)).exp()*acb(0,1)*t.tanh()
positive=sum((acb.integral(fun,a,a+8,abs_tol=arb('1e-34'),rel_tol=arb('1e-34'),eval_limit=500000) for a in range(0,T,8)),acb(0))
# f(-t)=conj(f(t)); the whole derivative integral is exactly real.
whole=-2*arb.pi()*radial*(2*positive.real+arb(0,4*arb(-T).exp()))
approx=arb('0.0154319422339168318936546075')
assert not whole.contains(0)
assert abs(whole-approx)<arb('5e-29')
report={'supplied_and_replayed_graph_json_equal':True,'supplied_and_replayed_integral_json_equal':True,
 'tail_bounds_reconstructed_exactly':True,'infinite_tail_reason':'Sum b_n <= A b_(n-1)+B b_(n-2) from n=N; the finite partial sums are bounded by the displayed fixed-point bound and monotone convergence gives the infinite sum. Differentiate recurrence for parameter tail. Set e_n=n*b_n and bound its two coefficients at N for radial tail.',
 'entire_series_reason':'Uniformly on |lambda|<=L, choose M>=max(L,1). Induction gives |a_n|<=M^n/n!, since the two recurrence ratios sum to at most 1/(4n)+1/16<1. This also gives local analyticity in lambda and entire dependence on r squared.',
 'exact_polynomial_evaluation_endpoint_signs':True,'whole_5_6_parameter_derivative_negative':True,'exact_bracket_width':str(right-left),
 'independent_radial_interval':radial.str(65),'displayed_complex_error_squared_exact':str(error_squared),
 'displayed_complex_absolute_error_upper':error_bound.str(20),'complex_error_below_5e_minus29':True,
 'independent_partitioned_derivative_integral':whole.str(45),'independent_error_from_displayed_approximation':abs(whole-approx).str(20),
 'integrator_callback':'Only field operations, exp, tanh, cosh, and integer-order J0 in controlling program. Poles produce non-finite enclosures; no branch-cut function requires an explicit analytic flag branch.',
 'passed':True}
with (root/args.output).open('x',encoding='utf-8') as f:json.dump(report,f,indent=2)
print(json.dumps(report,indent=2))
