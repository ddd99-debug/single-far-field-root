"""Exact algebra diagnostics only; no numerical scattering claim."""
from fractions import Fraction as F
import json
from pathlib import Path

class QI:
    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)
    @staticmethod
    def of(x):
        return x if isinstance(x, QI) else QI(x)
    def __add__(self, y):
        y = self.of(y)
        return QI(self.a+y.a, self.b+y.b)
    __radd__ = __add__
    def __neg__(self):
        return QI(-self.a, -self.b)
    def __sub__(self, y):
        return self + -self.of(y)
    def __mul__(self, y):
        y = self.of(y)
        return QI(self.a*y.a-self.b*y.b, self.a*y.b+self.b*y.a)
    __rmul__ = __mul__
    def __truediv__(self, y):
        y = self.of(y)
        den = y.a*y.a+y.b*y.b
        return QI((self.a*y.a+self.b*y.b)/den,
                  (self.b*y.a-self.a*y.b)/den)
    def __eq__(self, y):
        y = self.of(y)
        return self.a == y.a and self.b == y.b
    def conj(self):
        return QI(self.a, -self.b)
    def text(self):
        return [str(self.a), str(self.b)]

def trim(p):
    while len(p)>1 and p[-1] == 0:
        p.pop()
    return p

def rem(p, q):
    p = p[:]
    while not (len(p)==1 and p[0]==0) and len(p)>=len(q):
        shift = len(p)-len(q)
        c = p[-1]/q[-1]
        for j, x in enumerate(q):
            p[j+shift] = p[j+shift]-c*x
        trim(p)
    return p

def gcd(p,q):
    p,q=trim(p[:]),trim(q[:])
    while not (len(q)==1 and q[0]==0):
        p,q=q,rem(p,q)
    return [x/p[-1] for x in p]

def pair(M,N,eta,t, amplitudes=None):
    a = amplitudes or {m: QI(1) for m in range(-N,M+1) if m}
    c = {0:QI(1)}
    for m in range(-N,M+1):
        if m: c[m]=eta*QI(t)*a[m]
    left=[QI() for _ in range(M+N+1)]
    right=[QI() for _ in range(M+N+1)]
    for m,cm in c.items():
        left[m+N]=cm
        right[M-m]=cm.conj()
    return left,right

out={"arithmetic":"Gaussian rationals using Python Fraction only",
     "scope":"finite polynomial hostile diagnostics, not physical fields", "cases":[]}
t=F(1,10)
for q in (1,2,3,4):
    for label,eta in [('locked_real',QI(1)),('radial_quarter_turn',QI(0,1))]:
        # Only actual extreme modes +/-q, no artificial leading zeros.
        amps={m:QI(0) for m in range(-q,q+1) if m}
        amps[-q]=amps[q]=QI(1)
        left,right=pair(q,q,eta,t,amps)
        g=gcd(left,right)
        expected=2*q if label=='locked_real' else 0
        assert len(g)-1==expected
        out['cases'].append({"M":q,"N":q,"eta":eta.text(),"t":str(t),
            "label":label,"exact_gcd_degree":len(g)-1,
            "gcd_coefficients":[x.text() for x in g],
            "unit_circle_zero":False if label=='locked_real' else None,
            "unit_circle_reason":"1+2t cos(q phi)>=1-2t=4/5" if label=='locked_real' else None})

for M,N in ((3,1),(1,3),(4,2),(2,4),(0,3),(3,0)):
    left,right=pair(M,N,QI(F(3,5),F(4,5)),t)
    g=gcd(left,right)
    assert len(g)-1==0
    out['cases'].append({"M":M,"N":N,"eta":["3/5","4/5"],
        "t":str(t),"label":"unequal_extremes","exact_gcd_degree":0})

root=Path(__file__).resolve().parent
text=json.dumps(out,indent=2)
(root/'EXACT_POLYNOMIAL_TESTS.json').write_text(text+'\n',encoding='utf-8')
print(text)
