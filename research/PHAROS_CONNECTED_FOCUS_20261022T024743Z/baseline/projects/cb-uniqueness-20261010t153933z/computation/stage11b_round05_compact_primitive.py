"""Algebraic compression and final full identity check; pharos compute only."""
from pathlib import Path
import json
import sympy as s
src=Path(__file__).with_name('stage11b_round04_highcoeff_optimized.py').read_text()
exec(src.split('Vs=[{0:')[0])
loc={str(z):z for z in jets};loc.update(sym)
def read(name):return json.loads(Path(__file__).with_name(name).read_text())
p=read('stage11b_round05_last_primitive.json');d=read('stage11b_round05_covariant_reduce.json')
T=s.sympify(p['primitive'],locals=loc);VE=s.sympify(d['Vexplicit'],locals=loc)
SJ=-(5*a**4-6*a*a*e*e+5*e**4)/12
T0=s.expand(T-(s.Rational(11,2)*SJ-a*e*v)*VE)
print('T0 terms',len(s.Add.make_args(T0)),flush=True)
Path(__file__).with_suffix('.txt').write_text('T0 = '+str(T0)+'\n')
Path(__file__).with_suffix('.json').write_text(json.dumps({'T0':str(T0),'T':str(T),'remaining':p['remainder']},indent=2)+'\n')
# Reconstruct the entire original e3, including BOTH forced second-state
# coefficients and their differential constraints, rather than only a remainder.
ee={int(z):s.sympify(vv,locals=loc) for z,vv in read('stage11b_round05_highcoeff_ring_d5.json')['coefficients'].items()}
rr=read('stage11b_round05_reduce_e3.json')
Q=s.sympify(d['Q'],locals=loc);Rgeo=s.sympify(d['Rgeo'],locals=loc)
F1=s.sympify(rr['F1'],locals=loc);F2=s.sympify(rr['F2'],locals=loc)
rules={dx(I):Q/tau-2*u*I,dx(dx(I)):(dx(Q)+(2*l-2*u)*Q)/tau+(4*u*u-2*dx(u))*I,
       dx(J):Rgeo/tau-2*u*J,V:VE,dx(V):dx(VE)}
F1=s.expand(F1.subs(rules,simultaneous=True));F2=s.expand(F2.subs(rules,simultaneous=True))
rules.update({dx(K1):F1/tau-4*u*K1,dx(K2):F2/tau-4*u*K2})
SI=-s.Rational(133,12)*(a**4+e**4)+s.Rational(23,2)*a*a*e*e-6*a*e*v-A*VE
Phi=A*K1+(I+8*A)*K2-I**3/3-6*A*I*I+SJ*J+SI*I+T
diff=s.expand((ee[3]-tau*dx(Phi)-6*tau*u*Phi).subs(rules,simultaneous=True))
print('FULL E3 coefficient minus A3(Phi):',str(diff),flush=True)
assert diff==0
Path(__file__).with_name('stage11b_round05_full_identity_check.json').write_text(json.dumps({'full_identity_difference':str(diff),'Phi':str(Phi)},indent=2)+'\n')
