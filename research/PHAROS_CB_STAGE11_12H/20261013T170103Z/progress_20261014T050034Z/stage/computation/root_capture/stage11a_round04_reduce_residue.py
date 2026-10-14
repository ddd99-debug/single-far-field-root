"""Weighted integration by parts of the full parameter residue. Audit only."""
from pathlib import Path
base=Path(__file__).with_name('stage11a_round04_highcoeff.py').read_text()
exec(base.split('# Full marked-origin constant freedom')[0])
OUT=Path(__file__).with_name('stage11a_round04_reduced_residue')
raw=json.loads(Path(__file__).with_name('stage11a_round04_residue.json').read_text())
RE=s.sympify(raw['residue_E'],locals={str(z):z for z in jets})
for z in RE.free_symbols:
    if z not in jets:
        nn=str(z); stem=nn.rstrip('0123456789');jj=int(nn[len(stem):]) if nn[len(stem):] else 0
        jets[z]=(stem,jj)
mu=4*u+2*l
def adj(z): return s.expand(-dx(z)-mu*z)
coeff=[]
for jj in range(4): coeff.append(RE.coeff(J if jj==0 else s.Symbol('J'+str(jj))))
eff=s.Integer(0)
for jj,z in enumerate(coeff):
    for _ in range(jj): z=adj(z)
    eff+=z
eff=s.expand(eff)
free=s.expand(RE-sum(coeff[jj]*(J if jj==0 else s.Symbol('J'+str(jj))) for jj in range(4)))
Vstar=k2+(x*x+y*y)/4-tau*tau+dx(l)+l*l
Jx=dx(dx(x))+4*l*dx(x)+(K-9*tau*tau+4*dx(l)+4*l*l)*x
Jy=dx(dx(y))+4*l*dx(y)+(K-9*tau*tau+4*dx(l)+4*l*l)*y
S=x*xi2+y*xi1; Eaux=x*xi1-y*xi2;T2=x*eta2+y*eta1
Gminus=x*y*(dx(l)+l*l-tau*tau)+S*l+tau*Eaux+K*x*y/4+T2/4+5*xi1*xi2/12
R=s.expand((v/2-a*e)*Vstar+(-a*Jx+e*Jy)/8+3*tau*(a*dx(y)+e*dx(x))/4+l*tau*(a*y+e*x)/4+Gminus/4)
B=s.expand(2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-tau*u*(a*a-e*e)/2
  +tau*(a*dx(a)-e*dx(e))-a*e*tau*tau-dx(a)*dx(e)-tau*(dx(a)*y+dx(e)*x)
  -3*tau*u*(a*y+e*x)-tau*u*(x*x-y*y)-tau*tau*x*y/2
  +u*u*(-2*a*e-a*x+e*y+v+x*y/2)+u*(-2*dx(a*e)-dx(a)*x+dx(e)*y+dx(v))+v*tau*tau)
Vaux=s.expand((dx(a*e)+(dx(a)*x-dx(e)*y)/2-dx(v)/2+u*(2*a*e+a*x-e*y-v-x*y/2))/tau
             +s.Rational(3,2)*(a*y+e*x)+(x*x-y*y)/2)
Q0=d1-d2+B
guess=s.expand(eff-2*Q0)
text=['# Weighted adjoint J coefficient in Res E','eff = '+str(eff),
      'eff-2Q0 = '+str(s.factor(guess)),'R = '+str(R)]
OUT.with_suffix('.txt').write_text('\n\n'.join(text)+'\n')
OUT.with_suffix('.json').write_text(json.dumps({'eff_J':str(eff),'free':str(free),'R':str(R),'B':str(B),'Vaux':str(Vaux),'Vstar':str(Vstar)},indent=2))
print('eff terms',len(s.Add.make_args(eff)),'free terms',len(s.Add.make_args(free)),flush=True)
