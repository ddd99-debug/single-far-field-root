"""Exact polynomial sanity test, not a physical existence certificate.
No third-party packages. Coefficients in Q[sqrt(3)][lambda,tau,K], K=k^2.
Straight contact curve, constant twist, two exactly ruled helical sheets.
"""
from fractions import Fraction as F
import json
from pathlib import Path

class P:
    def __init__(self,d=None): self.d={k:F(v) for k,v in (d or {}).items() if v}
    def __add__(self,o):
        o=lift(o); d=self.d.copy()
        for k,v in o.d.items(): d[k]=d.get(k,F(0))+v
        return P(d)
    __radd__=__add__
    def __neg__(self): return P({k:-v for k,v in self.d.items()})
    def __sub__(self,o): return self+-lift(o)
    def __rsub__(self,o): return lift(o)+-self
    def __mul__(self,o):
        o=lift(o); d={}
        for a,v in self.d.items():
            for b,w in o.d.items():
                c=tuple(a[i]+b[i] for i in range(3))+( (a[3]+b[3])%2, )
                d[c]=d.get(c,F(0))+v*w*(3 if a[3]+b[3]>=2 else 1)
        return P(d)
    __rmul__=__mul__
    def __truediv__(self,o): return self*F(1,o)
    def __bool__(self): return bool(self.d)
    def text(self):
        return ' + '.join(str(v)+'*'+'*'.join(n+'^'+str(e) for n,e in zip(['L','T','K','sqrt3'],a) if e) for a,v in sorted(self.d.items(),reverse=True)) or '0'
def lift(x): return x if isinstance(x,P) else P({(0,0,0,0):F(x)})
L=P({(1,0,0,0):1}); T=P({(0,1,0,0):1}); K=P({(0,0,1,0):1})
def J(c):
    j=len(c)-1; out=[P() for _ in c]
    for l,v in enumerate(c):
        if l<j: out[l+1]+=-(j-l)*v
        if l: out[l-1]+=l*v
    return out
def force(c):
    jc=J(c); jjc=J(jc)
    return [-(L*L+K)*v+2*L*T*w-T*T*z for v,w,z in zip(c,jc,jjc)]
def ray(c,q):
    if q==4:return sum(c,P())
    if q==6:
        j=len(c)-1
        return sum((v*P({(0,0,0,(j-l)%2):3**((j-l)//2)}) for l,v in enumerate(c)),P())
    assert q==3
    return sum((v*P({(0,0,0,l%2):3**(l//2)}) for l,v in enumerate(c)),P())
def solve(j,f,q):
    def generate(c1):
        c=[P(),lift(c1)]+[P() for _ in range(j-1)]
        for l in range(j-1):c[l+2]=(f[l]-(j-l)*(j-l-1)*c[l])/((l+2)*(l+1))
        return c
    c=generate(0); h=generate(1)
    h=[a-b for a,b in zip(h,c)]
    rh=ray(h,q); rc=ray(c,q)
    if not rh:return c,rc
    assert len(rh.d)==1
    key,v=next(iter(rh.d.items())); assert key[:3]==(0,0,0)
    inv=P({key:F(1,v)/(3 if key[3] else 1)})
    coeff=-rc*inv
    return [a+coeff*b for a,b in zip(c,h)],P()
def run(q,n):
    import math
    lead=[P() for _ in range(n+1)]
    for l in range(1,n+1,2):lead[l]=lift(math.comb(n,l)*(-1)**((l-1)//2))
    fields={n:lead}; rows=[]
    for j in range(n+1,n+2*q+1):
        if j-2 in fields:f=force(fields[j-2])
        else:f=[P() for _ in range(j-1)]
        c,ob=solve(j,f,q); fields[j]=c
        rows.append({'degree':j,'resonant':j%q==0,'obstruction':ob.text()})
        if ob:break
    return {'q':q,'n':n,'rows':rows}
def power(p,n):
    v=lift(1)
    for _ in range(n):v=v*p
    return v
def circle(q,n):
    import math
    lead=[P() for _ in range(n+1)]
    for l in range(1,n+1,2):lead[l]=lift(math.comb(n,l)*(-1)**((l-1)//2))
    fields={n:lead};rows=[]
    for j in range(n+1,n+q+1):
        f=[P() for _ in range(j-1)]
        for degree,c in fields.items():
            r=j-degree-1
            if r>=0:
                for l,v in enumerate(c):
                    if l<degree:f[l]+=(degree-l)*power(T,r+1)*v
            r=j-2-degree
            if r>=0:
                for l,v in enumerate(c):f[l]+=-(r+1)*power(T,r)*L*L*v
            if degree==j-2:
                for l,v in enumerate(c):f[l]+=-K*v
        c,ob=solve(j,f,q);fields[j]=c
        rows.append({'degree':j,'resonant':j%q==0,'obstruction':ob.text()})
    return {'geometry':'circle, T=curvature, tau=0, linear normal sheets','q':q,'n':n,'rows':rows}
if __name__=='__main__':
    out=[run(3,n) for n in [3,6,9]]+[run(4,n) for n in [4,8,12]]+[circle(3,n) for n in [3,6,9,12]]
    text=json.dumps(out,indent=2)
    Path(__file__).with_name('EXACT_HELICAL_RESONANCE_OUTPUT.json').write_text(text,encoding='utf-8')
    print(text)
