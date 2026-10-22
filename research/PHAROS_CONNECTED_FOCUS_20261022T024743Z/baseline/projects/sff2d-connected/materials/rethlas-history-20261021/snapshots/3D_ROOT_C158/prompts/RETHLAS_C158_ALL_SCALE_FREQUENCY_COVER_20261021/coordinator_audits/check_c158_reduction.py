from fractions import Fraction as F
from pathlib import Path
import json

def out_fraction(q):
    return str(q.numerator) + "/" + str(q.denominator)

checks = []
def record(name, condition, **values):
    if not condition:
        raise AssertionError(name)
    checks.append({"name": name, "passed": True, **{
        k: out_fraction(v) if isinstance(v, F) else v for k,v in values.items()
    }})

def atan_interval(x, terms=12):
    # Alternating-series enclosure, 0<x<1.
    assert F(0)<x<F(1)
    s=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(terms)),F(0))
    nxt=x**(2*terms+1)/F(2*terms+1)
    return (s,s+nxt) if terms%2==0 else (s-nxt,s)

l5,u5=atan_interval(F(1,5))
l239,u239=atan_interval(F(1,239))
# Classical exact Machin identity: pi=16 atan(1/5)-4 atan(1/239).
pi_lo=16*l5-4*u239
record("Machin rational lower bound pi>157/50",pi_lo>F(157,50),
       lower=pi_lo,threshold=F(157,50))

G=lambda s:2*s**3-15*s**2+24*s+1
s_hi=F(644,125)
record("G brackets known unique root s_star>5",G(F(5))<0<G(s_hi),
       G_at_5=G(F(5)),G_at_s_hi=G(s_hi),s_hi=s_hi)
# G'(s)=6(s-1)(s-4)>0 for s>5, so this bracket bounds s_star.
sqrt_s_hi=F(227,100)
record("sqrt(s_star)<227/100",sqrt_s_hi**2>s_hi,
       squared_gap=sqrt_s_hi**2-s_hi)
rho_sq_lo=F(147,125)**2*2/(sqrt_s_hi*(s_hi-3))
rho_lo=F(1881,2500)
record("rho_new>1881/2500",rho_sq_lo>rho_lo**2,
       squared_lower=rho_sq_lo,squared_gap=rho_sq_lo-rho_lo**2)
record("old closed ratio region contains rho<=3/4",rho_lo>F(3,4),
       lower=rho_lo,overlap=rho_lo-F(3,4))

R2_hi=F(99,125)
record("Rmax^2<99/125", (2*R2_hi+3)**2>21,
       squared_gap=(2*R2_hi+3)**2-21)
record("Rmax^2<4/5",R2_hi<F(4,5),
       upper=R2_hi,coarser_upper=F(4,5))
knew_sq_lo=(F(157,50)**2/(1-rho_lo)**2+6)/R2_hi
record("old all-ratio cutoff k_new>29/2",knew_sq_lo>F(29,2)**2,
       squared_lower=knew_sq_lo,gap=knew_sq_lo-F(29,2)**2)

collision_lhs_upper=F(20)**2*F(4,5)
collision_rhs_lower=F(3)**2/(1-F(5,6))**2+6
record("rho>=5/6 impossible when 0<k<=20 under shell bound",
       collision_lhs_upper<collision_rhs_lower,
       strict_lhs_upper=collision_lhs_upper,
       strict_rhs_lower=collision_rhs_lower,
       gap=collision_rhs_lower-collision_lhs_upper)

record("product-frequency rectangle bounds",
       F(3,4)*F(29,2)==F(87,8) and F(5,6)*20==F(50,3),
       kappa_lower=F(87,8),kappa_upper=F(50,3))

simple=F(4,5)-F(35,2)*F(2967,1000000)-F(5,4)*F(582,15625)
record("C157 simplified margin exceeds 701/1000",simple>F(701,1000),
       margin=simple,gap=simple-F(701,1000))

result={
 "schema":"c158-exact-reduction-check-v1",
 "all_checks_passed":True,
 "arithmetic":"Python Fraction and integers only; no floating point",
 "premises":[
  "C155 accepted theorem: 0<rho<=rho_new excluded for every original k,d",
  "C155 accepted theorem: 0<k<=k_new excluded for every 0<rho<1,d",
  "C154/C155 necessary actual-collision energy: k^2 Rmax^2>pi^2/(1-rho)^2+6",
  "C155 constants: G(s_star)=0, s_star>5, r_c^2=2/(sqrt(s_star)*(s_star-3)), rho_new=(147/125)r_c",
  "Rmax^2=(sqrt(21)-3)/2",
  "Classical exact Machin identity for pi"
 ],
 "conclusion":"To exclude all 0<rho<1 and 0<k<=20 for d=e1, it suffices to exclude the remaining parameters within [3/4,5/6]rho x [29/2,20]k. This script does not prove that remaining physical exclusion.",
 "strict_endpoint_handling":"Old regions overlap the two lower rectangle sides; upper rho side is already excluded by a strict energy contradiction; k=20 remains included in the target.",
 "checks":checks,
 "check_count":len(checks)
}
dst=Path(__file__).with_name("C158_REDUCTION_CHECK.json")
dst.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"all_checks_passed":True,"check_count":len(checks),"output":str(dst)}))

