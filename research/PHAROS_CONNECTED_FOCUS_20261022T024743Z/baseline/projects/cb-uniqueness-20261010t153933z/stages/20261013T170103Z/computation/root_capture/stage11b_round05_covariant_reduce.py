"""Reduce the remaining complete high coefficient by the actual inverse ODEs.
Run only under pharos compute DEFAULT. Symbolic evidence, not a proof.
"""
from pathlib import Path
import json
import sympy as s
src=Path(__file__).with_name('stage11b_round04_highcoeff_optimized.py').read_text()
exec(src.split('Vs=[{0:')[0])
loc={str(z):z for z in jets};loc.update(sym)
data=json.loads(Path(__file__).with_name('stage11b_round05_reduce_e3.json').read_text())
red=s.sympify(data['reduced'],locals=loc)
B=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2 \
  +tau*(a*dx(a)-e*dx(e))-a*e*tau*tau-dx(a)*dx(e) \
  -tau*(dx(a)*y+dx(e)*x)-3*tau*u*(a*y+e*x)-tau*u*(x*x-y*y) \
  -tau*tau*x*y/2+u*u*(-2*a*e-a*x+e*y+v+x*y/2) \
  +u*(-2*dx(a*e)-dx(a)*x+dx(e)*y+dx(v))+v*tau*tau
Q=d1-d2+B
Vexplicit=(dx(a*e)+(dx(a)*x-dx(e)*y)/2-dx(v)/2 \
          +u*(2*a*e+a*x-e*y-v-x*y/2))/tau+3*(a*y+e*x)/2+(x*x-y*y)/2
Vstar=k2+K/4-tau*tau+dx(l)+l*l
def Jop(z): return dx(dx(z))+4*l*dx(z)+(K-9*tau*tau+4*dx(l)+4*l*l)*z
Sm=x*xi2+y*xi1; Em=x*xi1-y*xi2; Tm=x*eta2+y*eta1
Gminus=x*y*(dx(l)+l*l-tau*tau)+Sm*l+tau*Em+K*x*y/4+Tm/4+s.Rational(5,12)*xi1*xi2
Rgeo=(v/2-a*e)*Vstar+(-a*Jop(x)+e*Jop(y))/8+3*tau*(a*dx(y)+e*dx(x))/4+l*tau*(a*y+e*x)/4+Gminus/4
rules={dx(I):Q/tau-2*u*I,dx(dx(I)):(dx(Q)+(2*l-2*u)*Q)/tau+(4*u*u-2*dx(u))*I,
       dx(J):Rgeo/tau-2*u*J,V:Vexplicit,dx(V):dx(Vexplicit)}
red=s.expand(red.subs(rules,simultaneous=True))
def A3actual(p):return s.expand((tau*dx(p)+6*tau*u*p).subs(rules,simultaneous=True))
SJ=-(5*a**4-6*a*a*e*e+5*e**4)/12
primitive=-I**3/3-6*A*I*I+J*SJ
after=s.expand(red-A3actual(primitive))
pol=s.Poly(after,I,J)
print('powers after primitive',pol.monoms(),flush=True)
FI=s.expand(after.coeff(I,1)); FC=s.expand(after.subs({I:0,J:0}))
Path(__file__).with_suffix('.txt').write_text('FI = '+str(s.factor(FI))+'\n\nFC = '+str(s.factor(FC))+'\n')
Path(__file__).with_suffix('.json').write_text(json.dumps({'FI':str(FI),'FC':str(FC),'Q':str(s.expand(Q)),
 'Rgeo':str(s.expand(Rgeo)),'Vexplicit':str(s.expand(Vexplicit)),'primitive':str(primitive),
 'remaining_other':str(s.expand(after-I*FI-FC))},indent=2)+'\n')
print('FI terms',len(s.Add.make_args(FI)),'FC terms',len(s.Add.make_args(FC)),flush=True)
