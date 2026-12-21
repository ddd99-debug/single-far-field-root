"""Exact polynomial cross-checks for the circular boundary calculation.
Uses the scaled variables t/b and x/b and derivatives of generic circle jets.
"""
import sympy as S
from math import comb
from functools import lru_cache
B=S.Symbol('B')
jets={name:S.symbols(name+'_0:14') for name in ('A','L','H6','H7','H8','H9')}
der={a:b for row in jets.values() for a,b in zip(row,row[1:])}
def diff(f):
    return S.expand(sum(f.diff(x)*der[x] for x in f.free_symbols if x in der))
def Lk(k,f):
    return S.expand((-1)**k*(k+1)*(diff(diff(f))+f/4)+(B*f if k==0 else 0))
zero=S.Integer(0)
A,L,H6,H7,H8,H9=[row[0] for row in jets.values()]
fixed={3:S.Rational(1,2),4:-S.Rational(1,48),5:B/30,6:H6,7:H7,8:H8,9:H9}
def trace(p,H,n):
    # coefficients of (H/y)^q, where y=u/(sqrt(2)b)
    @lru_cache(None)
    def prod(q,j):
        if j<0:return zero
        if q==0:return S.Integer(j==0)
        return sum((v*prod(q-1,j+1-k) for k,v in H.items() if k<=j+1),zero)
    def weight(d,i):
        return sum(comb(d-i,k)*comb(i,l)*(-1)**l*prod(k+l,n-d)
                   for k in range(d-i+1) for l in range(i+1) if k+l<=n-d)
    return S.expand(sum(v*weight(d,i) for (d,i),v in p.items() if d<=n))
def particular(p,n,center):
    p[n,0]=center
    for j in range(2,n+1,2):
        term=(n-j+2)*(n-j+1)*p[n,j-2]
        term+=sum(Lk(k,p.get((n-2-k,j-2),zero)) for k in range(n-j+1))
        p[n,j]=S.expand(-term/S.Integer(j*(j-1)))
def check(name,lhs,rhs=zero):
    delta=S.expand(lhs-rhs)
    assert delta==0,(name,delta)
    print(name,'OK',flush=True)
p={}
centers={2:S.Rational(1,2),4:S.Rational(1,4)-(B+S.Rational(1,4))/24}
for n in range(2,7):
    particular(p,n,centers.get(n,zero))
    if n>=3:
        h=S.Symbol('h')
        H={**{i:v for i,v in fixed.items() if i<n-1},n-1:h}
        check('T2 scaled residual n='+str(n),trace(p,H,n),2*(h-fixed.get(n-1,zero)))
p={}
for n in range(2,11):
    particular(p,n,zero)
    t=trace(p,fixed,n)
    divisor=sum(comb(n,i)*(-1)**(i//2) for i in range(0,n+1,2))
    if divisor:center=-t/divisor
    else:
        if n<10:check('resonance n='+str(n),t)
        center={2:A,6:L,10:zero}[n]
    for j in range(0,n+1,2):p[n,j]=S.expand(p[n,j]+center*comb(n,j)*(-1)**(j//2))
    if n<10:check('true polynomial trace n='+str(n),trace(p,fixed,n))
K=H7-2*H6
A1,A2,_,A4=jets['A'][1:5]
R=S.Rational
claimed=(A*(-R(143,51840)+R(2881,15120)*B-R(407,14175)*B**2+R(2,567)*B**3)
    +A2*(R(1,48)-R(158,945)*B+R(4,567)*B**2)+A4*(R(1,405)+R(2,567)*B)
    +A*(4*H9+H6/18-(1+4*B)*H7/9)
    +(2*A*diff(diff(K))+4*A1*diff(K)-4*A2*K)/9-R(128,105)*B*L)
check('T4 full polynomial with generic angular derivatives',t,claimed)
print('32 b^10 T10 expanded monomials',len(t.as_ordered_terms()))
m,b,Y=S.symbols('m b Y',positive=True)
h3,h5=1/(4*b**2),1/(120*b**2)
L0,L2=1+Y/b**2,3*Y/b**4
raw=m*h5-m*h3*L0/(4*(m+1))+(m*h3*L0+L2/4)/(4*(m+3))-L2/(48*(m+1))
check('T3 for general m after removing sigma',S.cancel(raw-m*(m-2)*(m+6)/(120*b**2*(m+1)*(m+3))))
y=S.Symbol('y')
H=sum(fixed[i]*y**i for i in range(3,6))
r2=1+2*(y+H)+2*(y*y+H*H)
v=S.series((y-H)/S.sqrt(r2),y,0,6).removeO()
P5=v+v**2+R(11,6)*v**3+R(95,24)*v**4+(B/15+R(1189,120))*v**5
check('O2: log radius P5',S.series(S.log(r2)/2-P5,y,0,6).removeO())
