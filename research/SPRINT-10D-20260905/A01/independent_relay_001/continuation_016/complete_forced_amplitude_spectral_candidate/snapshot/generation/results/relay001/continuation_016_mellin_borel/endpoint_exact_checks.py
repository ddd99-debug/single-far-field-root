"""Finite rational algebra and exact actual-radius constants; no asymptotic fit."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib,datetime,sys
import certify_blocks as ci
ROOT=Path.cwd().resolve();OUT=ROOT/'results/relay001/continuation_016_mellin_borel';LOG=ROOT/'logs/relay001/continuation_016_mellin_borel'
tests=[]
for a,b in [(F(4),F(8)),(F(9,2),F(31,4)),(F(3),F(5))]:
    c=(a/b)**2;beta=b*b/a;cB=a*a/(b*(1-c))
    for z in [F(1,10),F(1,100),F(1,1000)]:
        rb=-2*(1-c)/(c*b)*(2+z)/(2+3*z)+8*z/(b*(2+3*z)*(2+z))
        residual=-2-cB*rb
        exact=-4*z*(2+(1-c)*z)/((1-c)*(2+3*z)*(2+z))
        assert residual==exact
        tests.append({'a':str(a),'b':str(b),'inverse_degree':str(z),'outer_residual':str(residual),'closed_rational_expression':str(exact)})
    d=(b*b-a*a)/4+beta*beta*(c-1)/4
    assert d==-(b*b-a*a)**2/(4*a*a)
    assert (a/b)**2*d/b==-(b*b-a*a)**2/(4*b**3)
a,_=ci.root_interval('4.4934094579090641753078809272803220822155838722900408028958239619269503')
b,_=ci.root_interval('7.7252518369377071641950689330629866263781593046107911866493282167296450')
ja,_,_=ci.bessel(a,2);jb,_,_=ci.bessel(b,2)
Aa,Ab=ja[0],jb[0];alpha=a/b;c=alpha*alpha
Lambda=ci.I(2)*(b/Ab-b**4/(a**3*Aa))
positive_W_constant=Lambda/(b*(ci.I(1)-c))
radial_d=-(b*b-a*a)**2/(ci.I(4)*a*a)
log_constant=(b*b-a*a)**2/(ci.I(4)*b**3)
assert Aa.hi<0<Ab.lo and Lambda.lo>0 and positive_W_constant.lo>0 and radial_d.hi<0 and log_constant.lo>0
report={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'python':sys.version,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'interval_arithmetic_source_sha256':hashlib.sha256((OUT/'certify_blocks.py').read_bytes()).hexdigest(),'rational_identity_checks':tests,'radial_defect_algebra_cases':3,'scale':str(ci.Q),'root_intervals':[a.out(),b.out()],'constants':{'A_a':Aa.out(),'A_b':Ab.out(),'Lambda':Lambda.out(),'Lambda_over_b_one_minus_c':positive_W_constant.out(),'radial_relative_1_over_n_coefficient':radial_d.out(),'radial_Borel_log_coefficient':log_constant.out()},'scope':'Exact finite constants and rational identities only. No computed coefficient of the forced infinite W or Psi0, no signed-growth certificate, no verifier.'}
p=LOG/'endpoint_exact_checks.json';assert not p.exists();p.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
