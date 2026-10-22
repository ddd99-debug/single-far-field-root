"""Check and recover explicit full geometric A3 primitive of the e3 remainder.
Run only with pharos compute DEFAULT. Does not replace the written identity.
"""
from pathlib import Path
import json
import sympy as s
src=Path(__file__).with_name('stage11b_round04_highcoeff_optimized.py').read_text()
exec(src.split('Vs=[{0:')[0])
loc={str(z):z for z in jets};loc.update(sym)
dd=json.loads(Path(__file__).with_name('stage11b_round05_covariant_reduce.json').read_text())
FI,FC,Q,VE=[s.sympify(dd[key],locals=loc) for key in ['FI','FC','Q','Vexplicit']]
SI=-s.Rational(133,12)*(a**4+e**4)+s.Rational(23,2)*a*a*e*e-6*a*e*v-A*VE
ci=s.expand(FI-tau*dx(SI)-4*tau*u*SI)
print('FI identity difference',str(ci),flush=True)
assert ci==0
rest=s.expand((FC-SI*Q)/tau)
primitive=s.Integer(0); steps=[]
families=['a','e','v','c','g','d1','d2','r1','r2','t1','t2','x','y','u','l']
for order in range(5,0,-1):
    for name in families:
        zz=s.Symbol(name+str(order)); prev=s.Symbol(name+str(order-1)) if order>1 else sym[name]
        if not rest.has(zz): continue
        cc=s.diff(rest,zz)
        if cc.has(zz):
            print('NONLINEAR',name,order,flush=True);continue
        pp=s.integrate(cc,prev)
        primitive=s.expand(primitive+pp)
        rest=s.expand(rest-dx(pp)-6*u*pp)
        steps.append({'jet':str(zz),'primitive':str(pp),'remaining_terms':len(s.Add.make_args(rest))})
        print('step',str(zz),len(s.Add.make_args(pp)),len(s.Add.make_args(rest)),flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps({'SI':str(SI),'primitive':str(primitive),
 'remainder':str(rest),'steps':steps},indent=2)+'\n')
Path(__file__).with_suffix('.txt').write_text('SI = '+str(s.factor(SI))+'\n\nT = '+str(s.factor(primitive))+'\n\nREMAINDER = '+str(s.factor(rest))+'\n')
print('REMAINDER',str(s.factor(rest)),flush=True)
