"""Named bounded audit: sixth/seventh coefficients and the C1 pole seed.
This does not regenerate the large third-wall expansion.
"""
import json
from pathlib import Path
prefix = Path(__file__).with_name('stage11a_round07_check_printed_primitive.py').read_text().split('checks={}',1)[0]
exec(compile(prefix,'printed_primitive_definitions','exec'))
check_results={}
def check(label,expr):
    diff=s.expand(expr)
    check_results[label]={'zero':diff==0,'remainder':str(diff) if diff!=0 else '0'}
    print(label,check_results[label],flush=True)
for z, expected in [(t1,1),(t2,1),(r1,4*e),(r2,-4*a)]:
    check('g1_derivative_'+str(z),s.diff(g[1],z)-expected)

ell=l+2*u
V0=k2+(x*x+y*y)/4
M=Vstar-8*tau*tau+4*l*u+4*u*u+2*D(u)
def Tv(freq, pair):
    C,S=pair
    return s.Matrix([D(C)+ell*C-tau*freq*S,D(S)+ell*S+tau*freq*C])
def Rc(B,C):
    return s.Matrix([[B,-C],[C,B]])
Rrho=Rc(x,y); Rbeta=Rc(xi1,xi2); Reta=Rc(eta1,eta2)
z0=s.Matrix([0,1]); z1=3*s.Matrix([a,e]); z2=3*s.Matrix([2*a*e-v,J-V])
q0=Tv(-1,Tv(-1,z2))+V0*z2
q1=Rrho*Tv(-2,Tv(-2,z1))+Rbeta*Tv(-2,z1)+(x*x+y*y)*Rrho*z1/4+Reta*z1/4
q2=3*Rrho*Rrho*Tv(-3,Tv(-3,z0))/4+3*Rrho*Rbeta*Tv(-3,z0)/2+3*(x*x+y*y)*Rrho*Rrho*z0/16+3*Rrho*Reta*z0/8+5*Rbeta*Rbeta*z0/16
Ps=s.expand(-(q0+q1+q2)[1]/4)
j2=(D(R)+(2*l-2*u)*R)/tau+(4*u*u-2*D(u))*J
Ps_reduced=s.expand(Ps.subs({J1:R/tau-2*u*J,J2:j2},simultaneous=True))
check('Ps_J_coefficient',s.diff(Ps_reduced,J)+s.Rational(3,4)*Vstar)
check('Ps_no_fifth_sixth_seventh',sum(s.diff(Ps_reduced,z)**2 for z in [d1,d2,r1,r2,t1,t2]))
out=ROOT/'computation/stage11a_round07_source_weight_check_result.json'
result={'status':'PASS' if all(v['zero'] for v in check_results.values()) else 'MISMATCH','checks':check_results,
        'scope':'Coefficient and pole-seed checks only; no physical realization or verifier verdict'}
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
