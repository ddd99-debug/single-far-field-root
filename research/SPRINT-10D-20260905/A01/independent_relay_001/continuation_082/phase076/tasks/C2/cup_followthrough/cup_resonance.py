from fractions import Fraction as Q
from math import comb, factorial
import json

# Exact polynomial arithmetic in T=1/A and L=(k ell)^2, ell=delta/sqrt(2).
class P:
    def __init__(self,a=0):
        self.c=a.copy() if isinstance(a,dict) else ({(0,0):Q(a)} if a else {})
        self.c={e:Q(c) for e,c in self.c.items() if c}
    def __add__(self,b):
        b=b if isinstance(b,P) else P(b); z=self.c.copy()
        for e,c in b.c.items():z[e]=z.get(e,Q(0))+c
        return P(z)
    __radd__=__add__
    def __neg__(self):return P({e:-c for e,c in self.c.items()})
    def __sub__(self,b):return self+-P.coerce(b)
    def __rsub__(self,b):return P.coerce(b)+-self
    @staticmethod
    def coerce(a):return a if isinstance(a,P) else P(a)
    def __mul__(self,b):
        b=P.coerce(b);z={}
        for e,c in self.c.items():
            for f,d in b.c.items():
                v=(e[0]+f[0],e[1]+f[1]);z[v]=z.get(v,Q(0))+c*d
        return P(z)
    __rmul__=__mul__
    def __truediv__(self,b):return self*Q(1,b)
    def __pow__(self,n):
        z=P(1)
        for _ in range(n):z=z*self
        return z
    def __repr__(self):return ' + '.join(f'({c}) T^{e[0]} L^{e[1]}' for e,c in sorted(self.c.items())) or '0'

def smul(a,b,N=4):
    out=[P() for _ in range(N+1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<=N:out[i+j]=out[i+j]+x*y
    return out
def spow(a,m,N=4):
    out=[P(1)]+[P() for _ in range(N)]
    for _ in range(m):out=smul(out,a,N)
    return out

# s(z)=sqrt(2-exp(2z)), with s0=1; solve s² coefficient recurrence.
s=[Q(1)]
for j in range(1,6):
    target=-Q(2**j,factorial(j))
    s.append((target-sum(s[h]*s[j-h] for h in range(1,j)))/2)
r=[-x for x in s];r[0]=Q(0)
T=P({(1,0):1}); L=P({(0,1):1})
c2=P(r[2])-T/2
c3=P(r[3])+T**2/2
c4=P(r[4])+r[2]*T**2/2-5*T**3/8
c5=P(r[5])+r[3]*T**2/2-r[2]*T**3+7*T**4/8
G=[P(1),c2,c3,c4,c5]
q=[L+T**2/4,-T**3/2,3*T**4/4]
print('r1..r5 =',[str(x) for x in r[1:]])
print('c2=',c2,'\nc3=',c3,'\nc4=',c4,'\nc5=',c5)

def harm(d):return {j:P((-1)**((j-1)//2)*comb(d,j)) for j in range(1,d+1,2)}
def diag(poly):return sum(poly.values(),P())
def trace_coeff(polys,n,j):
    ans=P()
    for d,pd in polys.items():
        order=n+j-d
        if 0<=order<=4:
            for r,coef in pd.items():ans=ans+coef*spow(G,d-r)[order]
    return ans
def run(n):
    norm=(-4)**(n//4)
    polys={n:{j:v/norm for j,v in harm(n).items()}}
    for j in range(1,5):
        d=n+j;rhs={}
        for ll in range(min(j-2,2)+1):
            lower=polys[d-2-ll]
            for r,coef in lower.items():rhs[r]=rhs.get(r,P())-q[ll]*coef
        pd={1:P()}
        for r in range(1,d-1,2):
            pd[r+2]=(rhs.get(r,P())-(d-r)*(d-r-1)*pd[r])/((r+2)*(r+1))
        polys[d]=pd
        defect=trace_coeff(polys,n,j)
        hd=harm(d);den=diag(hd).c.get((0,0),Q(0))
        if den:
            amp=-defect/den
            polys[d]={r:pd.get(r,P())+amp*v for r,v in hd.items()}
            assert not trace_coeff(polys,n,j).c
        else:
            assert j==4
            return defect

out={}
for n in [4,8,12,16,20,24]:
    defect=run(n);print('n=',n,' resonance=',defect)
    out[n]={f'T{e[0]}L{e[1]}':str(c) for e,c in sorted(defect.c.items())}
with open(__file__.replace('.py','.json'),'w',encoding='utf8') as f:json.dump(out,f,indent=2)
print('Scope: finite exact leading-order diagnostics only; not an all-order exclusion.')
