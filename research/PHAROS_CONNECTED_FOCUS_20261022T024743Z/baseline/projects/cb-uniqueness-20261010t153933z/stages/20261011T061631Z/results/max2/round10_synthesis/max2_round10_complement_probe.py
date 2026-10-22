"""Exact rational Q(exp(i*pi/3)) probe of the canonical zero-wall inverse.

Question: do repeatedly correlated GJ steps from a fixed nonharmonic
zero-wall polynomial display the same second factorial as harmonic seeds?
This is finite computational evidence, never a convergence proof.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import mpmath as mp

mp.mp.dps = 80

class E:
    __slots__ = ('a','b')
    def __init__(self,a=0,b=0): self.a,self.b=F(a),F(b)
    def __add__(x,y):
        if not isinstance(y,E): y=E(y)
        return E(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x): return E(-x.a,-x.b)
    def __sub__(x,y): return x+(-y if isinstance(y,E) else E(-y))
    def __mul__(x,y):
        if not isinstance(y,E): y=E(y)
        return E(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a+x.b*y.b)
    __rmul__=__mul__
    def __truediv__(x,y):
        if not isinstance(y,E): y=E(y)
        den=y.a*y.a+y.a*y.b+y.b*y.b
        assert den
        return x*E((y.a+y.b)/den,-y.b/den)
    def __bool__(x): return bool(x.a or x.b)
    def abs(x):
        s=x.a*x.a+x.a*x.b+x.b*x.b
        return mp.sqrt(mp.mpf(s.numerator)/s.denominator)
    def dump(x): return [str(x.a),str(x.b)]

omega=E(0,1)
powers=[E(1)]
for _ in range(5): powers.append(powers[-1]*omega)
assert not (powers[-1]*omega-E(1))

def ev(p,d,second=False):
    return sum((v*(powers[(2*a-d)%6] if second else E(1))
                for a,v in p.items()),E())

def add(p,a,v):
    p[a]=p.get(a,E())+v
    if not p[a]: del p[a]

def inverse(f,d):
    # Input degree d-2; output degree d. Exponent a indexes z^a w^(d-a).
    p={a+1:v/(4*(a+1)*(d-1-a)) for a,v in f.items()}
    p1,p2=ev(p,d),ev(p,d,True)
    cosine=(powers[d%6]+powers[-d%6])/2
    tau=p2-cosine*p1
    if d%3:
        sine=powers[d%6]-powers[-d%6]
        add(p,d,-p1/2-tau/sine)
        add(p,0,-p1/2+tau/sine)
    else:
        # Subtract the exact rank-one incompatible forcing before solving.
        tau_h=(powers[(d-2)%6]-powers[-(d-2)%6])/(4*(d-1))
        a=tau/tau_h/(4*(d-1))
        add(p,d-1,-a)
        add(p,1,a)
        add(p,d,-p1/2)
        add(p,0,-p1/2)
    assert not ev(p,d) and not ev(p,d,True)
    if not d%3: assert not (p.get(d,E())-p.get(0,E()))
    return p

starts={
  'G2_constant':(2,inverse({0:E(1)},2)),
  'G4_C2':(4,inverse({0:E(F(1,2)),2:E(F(1,2))},4)),
  'radial_H3_control':(5,inverse({3:E(1),0:E(-1)},5)),
}
out={'status':'FINITE_EXACT_ALGEBRA_WITH_NUMERIC_NORM_REPORT',
     'alpha':'pi/3','J_scalar':1,'max_iterations':60,'cases':{}}
for name,(d,p) in starts.items():
    rows=[]
    for j in range(61):
        norm=sum((v.abs() for v in p.values()),mp.mpf(0))
        if j<=8 or j%5==0:
            rows.append({'iteration':j,'degree':d,'terms':len(p),
              'log_norm':float(mp.log(norm)),
              'log_norm_plus_log_jfactorial':float(mp.log(norm)+mp.loggamma(j+1)),
              'log_norm_plus_2log_jfactorial':float(mp.log(norm)+2*mp.loggamma(j+1)),
              'norm':mp.nstr(norm,12),
              'pure_z':p.get(d,E()).dump() if j<=8 else None})
        if j==60: break
        d+=2
        p=inverse(p,d)
    out['cases'][name]=rows
target=Path(__file__).with_suffix('.json')
target.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'output':str(target),'checks':'every exact wall trace and resonant pure harmonic parameter passed',
                  'last_rows':{k:v[-1] for k,v in out['cases'].items()}},indent=2))
