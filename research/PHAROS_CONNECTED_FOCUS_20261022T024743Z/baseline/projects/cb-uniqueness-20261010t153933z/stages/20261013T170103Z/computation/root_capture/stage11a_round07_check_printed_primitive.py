"""Named check: printed B finite coefficient identity in A's differential ring.

No wall expansion is regenerated. This audit is supplementary evidence.
Run only through pharos compute, default tier.
"""
import json
import re
import time
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'stages/20261013T170103Z/authors/B/round04/WHOLE_Q3_RECOVERY.md'
OUT = ROOT / 'computation/stage11a_round07_check_printed_primitive_result.json'
body = SOURCE.read_text()
sections = {
    'third': body.split('## Complete third source e8 through e3', 1)[1].split('## Complete second source', 1)[0],
    'second': body.split('## Complete second source g6 through g1', 1)[1].split('## Raw third-source', 1)[0],
    'final': body.split('## Final FI, FC coefficient expressions', 1)[1],
}
raw = {}
for group, text in sections.items():
    for name, expr in re.findall(r'^(E\d+|FI|FC) = (.+)$', text, re.M):
        raw[group + '_' + name] = expr
names = set(re.findall(r'\b[A-Za-z][A-Za-z0-9_]*\b', ' '.join(raw.values())))
bases = ['a','e','c','g','u','v','x','y','l','I','J','V','K1','K2','d1','d2','r1','r2','t1','t2']
names.update(['tau','k2'])
for base in bases:
    names.add(base)
    names.update(base + str(j) for j in range(1, 7))
symbols = {name: s.Symbol(name) for name in names}
globals().update(symbols)
exprs = {key: s.sympify(expr, locals=symbols) for key, expr in raw.items()}
derivatives = {tau: -2*l*tau, k2: s.S.Zero}
for base in bases:
    derivatives[symbols[base]] = symbols[base+'1']
    for j in range(1, 6):
        derivatives[symbols[base+str(j)]] = symbols[base+str(j+1)]
def D(expr):
    unknown = expr.free_symbols - derivatives.keys()
    if unknown:
        raise ValueError('Missing derivative rules: '+str(unknown))
    return s.expand(sum(s.diff(expr, z)*derivatives[z] for z in expr.free_symbols))
def A(j, expr):
    return s.expand(tau*D(expr)+2*j*tau*u*expr)

Vstar = k2+(x*x+y*y)/4-tau*tau+D(l)+l*l
xi1,xi2 = D(x)-tau*y,D(y)+tau*x
eta1,eta2 = D(xi1)-tau*xi2,D(xi2)+tau*xi1
def Jop(z):
    return D(D(z))+4*l*D(z)+(x*x+y*y-9*tau*tau+4*D(l)+4*l*l)*z
Gminus = x*y*(D(l)+l*l-tau*tau)+(x*xi2+y*xi1)*l+tau*(x*xi1-y*xi2)+(x*x+y*y)*x*y/4+(x*eta2+y*eta1)/4+s.Rational(5,12)*xi1*xi2
R = (v/2-a*e)*Vstar+(-a*Jop(x)+e*Jop(y))/8+3*tau*(a*D(y)+e*D(x))/4+l*tau*(a*y+e*x)/4+Gminus/4
B = 2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2+tau*(a*D(a)-e*D(e))-a*e*tau*tau-D(a)*D(e)-tau*(D(a)*y+D(e)*x)-3*tau*u*(a*y+e*x)-tau*u*(x*x-y*y)-tau*tau*x*y/2+u*u*(-2*a*e-a*x+e*y+v+x*y/2)+u*(-2*D(a*e)-D(a)*x+D(e)*y+D(v))+v*tau*tau
Q = d1-d2+B
Vfull = (D(a*e)+(D(a)*x-D(e)*y)/2-D(v)/2+u*(2*a*e+a*x-e*y-v-x*y/2))/tau+3*(a*y+e*x)/2+(x*x-y*y)/2
Lambda=(a*a-e*e)/2
H4=a**4-6*a*a*e*e+e**4
H6=a**6-15*a**4*e*e+15*a*a*e**4-e**6
SJ=-(5*a**4-6*a*a*e*e+5*e**4)/12
SI=-s.Rational(133,12)*(a**4+e**4)+s.Rational(23,2)*a*a*e*e-6*a*e*v-Lambda*V

t0text = body.split('```text\nT0 = ',1)[1].split('\n```',1)[0].strip().rstrip('.')
T0=s.sympify(' '.join(t0text.splitlines()).replace('^','**'),locals=symbols)
T=T0+(s.Rational(11,2)*SJ-a*e*v)*V
Phi=Lambda*K1+(I+8*Lambda)*K2-I**3/3-6*Lambda*I*I+SJ*J+SI*I+T

sub = {I1:Q/tau-2*u*I,
       I2:(D(Q)+(2*l-2*u)*Q)/tau+(4*u*u-2*D(u))*I,
       J1:R/tau-2*u*J,
       V:Vfull, V1:D(Vfull), V2:D(D(Vfull))}
def reduce_first(expr):
    return s.expand(expr.subs(sub, simultaneous=True))
g={j:exprs['second_E'+str(j)] for j in range(1,7)}
F2=-g[2]-g[3]+4*g[4]
F1=-g[1]-g[2]+4*g[3]-16*g[4]
state_sub={K11:F1/tau-4*u*K1,K21:F2/tau-4*u*K2}
checks={}
t0=time.monotonic()
def check(name,expr):
    reduced=s.expand(expr)
    ok=reduced==0
    checks[name]={'zero':ok,'nonzero_terms':0 if ok else len(s.Add.make_args(reduced))}
    print(name,checks[name],flush=True)
    if not ok:
        checks[name]['first_terms']=str(reduced)[:2000]

print('e3_symbols',sorted(str(z) for z in exprs['third_E3'].free_symbols),flush=True)
check('g4',g[4]+A(2,H4/24))
check('g3',reduce_first(g[3]-A(2,-I*Lambda-5*H4/24+a*e*v)))
check('e6',exprs['third_E6']-A(3,H6/720))
check('e5',reduce_first(exprs['third_E5']-A(3,7*H6/360+I*H4/24-a*e*(a*a-e*e)*v/6)))
check('FI',reduce_first(exprs['final_FI']-A(2,SI)))
check('FC',reduce_first(exprs['final_FC']-SI*Q-A(3,T)))
check('full_e3_minus_A3Phi',reduce_first((exprs['third_E3']-A(3,Phi)).subs(state_sub,simultaneous=True)))
result={'status':'PASS' if all(v['zero'] for v in checks.values()) else 'MISMATCH',
        'scope':'Exact symbolic check of printed finite coefficients only; not a regenerated wall expansion or proof verdict',
        'source':str(SOURCE.relative_to(ROOT)),'checks':checks,'elapsed_seconds':time.monotonic()-t0}
OUT.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
