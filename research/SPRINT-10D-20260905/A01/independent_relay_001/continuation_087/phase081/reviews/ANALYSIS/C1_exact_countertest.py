"""Independent exact stress tests of the C1 R1 argument."""
from fractions import Fraction as F
import json

def clean(p): return {m:c for m,c in p.items() if c}
def add(p,q):
    out=dict(p)
    for m,c in q.items(): out[m]=out.get(m,F(0))+c
    return clean(out)
def scale(p,s): return clean({m:c*s for m,c in p.items()})
def mul(p,q):
    out={}
    for (a,b),c in p.items():
        for (r,s),v in q.items():
            m=(a+r,b+s); out[m]=out.get(m,F(0))+c*v
    return clean(out)
one={(0,0):F(1)}; u={(1,0):F(1)}; v={(0,1):F(1)}
u2=mul(u,u); v2=mul(v,v); T=add(u2,v2)
rows=[]
for sigma in (1,-1):
    # k=a=1, axial d=sigma e, q=exp(iR)/R.
    alpha_u=scale(u,-1)
    alpha_v=scale(add(T,v),-1)
    beta_u=add(mul(add(one,scale(v,sigma)),T),v)
    beta_v=add(scale(mul(u,T),sigma),scale(u,-1))
    jac_num=add(mul(alpha_u,beta_v),scale(mul(alpha_v,beta_u),-1))
    bracket=add(add(mul(add(one,scale(v,sigma)),T),one),
                add(scale(v,2),scale(add(v2,scale(u2,-1)),sigma)))
    assert jac_num == mul(T,bracket)
    # At u=1,v=0, denominator T^2=1.
    equator=sum(c for (a,b),c in jac_num.items() if b==0)
    assert equator==2-sigma
    rows.append({"axial_sign":sigma,"J_at_u1_v0":str(equator)})
    if sigma==1:
        assert all(a%2==0 for a,b in jac_num)
        critical=sum(c*F(3,4)**(a//2)*F(-1,2)**b for (a,b),c in jac_num.items())
        assert critical==0
        assert 1+F(-1,2)==F(1,2)  # determinant for Re f, Im f remains nonzero.

assert F(3,5)**2+F(4,5)**2==1
nonaxial_phi_derivative_squared=F(3,5)**2*2
assert nonaxial_phi_derivative_squared==F(18,25)

# Independently verify rational bounds in G and H.
e_lower=F(8,3)
e_upper=F(8,3)+F(5,96) # n>=4 tail < (1/24)/(1-1/5).
assert e_upper==F(87,32) and e_upper<F(11,4)
alpha2_lower=4*(e_lower**2-e_lower**-2)
assert alpha2_lower==F(4015,144)
h_lower=alpha2_lower-11
assert h_lower>16
phase_span_lower=4-F(1,7)
assert phase_span_lower==F(27,7) and phase_span_lower>F(52,15)
radicand_lower=16/F(11,4)**2-1
assert radicand_lower==F(135,121)>0

print(json.dumps({
  "status":"EXACT_CHECKS_PASS",
  "scope":"Independent polynomial Jacobian identities, critical-locus counterattack, and rational barriers",
  "jacobian_rows":rows,
  "critical_ring":{"u_squared":"3/4","v":"-1/2","k":"1","a":"1","axial_sign":1,"J":"0"},
  "phase_fiber_rank_determinant_at_critical_ring":"1/2",
  "nonaxial_phase_phi_derivative_squared":"18/25",
  "alpha_squared_lower":str(alpha2_lower),
  "h_lower":str(h_lower),
  "phase_span_lower":str(phase_span_lower),
  "amplitude_graph_radicand_lower":str(radicand_lower),
  "counterexample_to_candidate":False,
  "warning":"Jacobian nontriviality is not pointwise nonvanishing; candidate correctly uses further lemmas.",
  "not_a_physical_counterpair":True
},indent=2))
