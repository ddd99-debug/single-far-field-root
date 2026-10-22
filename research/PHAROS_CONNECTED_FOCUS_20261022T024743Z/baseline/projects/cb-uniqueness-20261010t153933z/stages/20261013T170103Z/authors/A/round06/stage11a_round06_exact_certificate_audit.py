"""Exact finite audit of the printed complete W/B coefficients and root algebra.

This is supplementary symbolic evidence. It does not rederive the coefficient
generation, test any physical geometry, or check the unpaid n^3 coefficient.
Run only with pharos compute, default tier.
"""
import json
import re
from pathlib import Path
import sympy as S

root = Path(__file__).resolve().parents[1]
source = root / 'stages/20261013T170103Z/authors/A/round06/ADVICE_HIGH_COEFFICIENT_CERTIFICATE.txt'
rows = {}
all_text = source.read_text()
names = set(re.findall(r'\b[A-Za-z][A-Za-z0-9]*\b', '\n'.join(line for line in all_text.splitlines() if ' = ' in line)))
env = {name:S.Symbol(name) for name in names}
for line in all_text.splitlines():
    if re.match(r'^[WB][0-9]+ = ', line):
        key, value = line.split(' = ', 1)
        rows[key] = S.sympify(value, locals=env)
a,e,tau,u,I,I1,v,a1,e1,v1 = [env[z] for z in ('a','e','tau','u','I','I1','v','a1','e1','v1')]
x,y,x1,y1,c,g,d1,d2 = [env[z] for z in ('x','y','x1','y1','c','g','d1','d2')]
H4 = a**4-6*a*a*e*e+e**4
H6 = a**6-15*a**4*e*e+15*a*a*e**4-e**6
def deriv(p):
    return sum(S.diff(p,z)*dz for z,dz in [(a,a1),(e,e1),(I,I1),(v,v1)])
def transport3(p):
    return tau*(deriv(p)+6*u*p)
B = (2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2
     +tau*(a*a1-e*e1)-a*e*tau*tau-a1*e1-tau*(a1*y+e1*x)
     -3*tau*u*(a*y+e*x)-tau*u*(x*x-y*y)-tau*tau*x*y/2
     +u*u*(-2*a*e-a*x+e*y+v+x*y/2)
     +u*(-2*(a1*e+a*e1)-a1*x+e1*y+v1)+v*tau*tau)
Q = d1-d2+B
expected = {
    8:S.Integer(0), 7:S.Integer(0),
    6:transport3(H6)/720,
    5:transport3(7*H6/360+I*H4/24-a*e*(a*a-e*e)*v/6)
       -5*a**4*(tau*(I1+2*u*I)-Q)/24,
}
checks = {}
for p,target in expected.items():
    residual = S.expand(rows['W'+str(p)]+rows['B'+str(p)]-target)
    checks['full_printed_coefficient_'+str(p)] = residual == 0
    if residual != 0:
        checks['residual_'+str(p)] = str(residual)
ln,lm,A,C0,C9,C1,z = S.symbols('ln lm A C0 C9 C1 z')
D9=(ln-9)*(lm-9)
D1=(ln-1)*(lm-1)
Avalue=C9/D9+C1/D1
C0value=-C9*(ln+lm-9)/D9-C1*(ln+lm-1)/D1
G=lambda t:A*t+C0+C9/(t-9)+C1/(t-1)
for t,name in [(ln,'lower'),(lm,'upper')]:
    checks['two_origin_'+name] = S.cancel(G(t).subs({A:Avalue,C0:C0value}))==0
checks['ratio_endpoint_2_4'] = str(S.Rational(35*63,27*55))
checks['constant_case_C0'] = S.cancel(C0value.subs(C1,-C9*D1/D9)-8*C9/D9)==0
checks['unpaid_coefficient_n3_checked'] = False
checks['physical_geometries_sampled'] = 0
checks['status'] = 'COMPUTATIONAL_EVIDENCE_ONLY'
outfile=root/'computation/stage11a_round06_exact_certificate_audit.json'
outfile.write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks,indent=2))
