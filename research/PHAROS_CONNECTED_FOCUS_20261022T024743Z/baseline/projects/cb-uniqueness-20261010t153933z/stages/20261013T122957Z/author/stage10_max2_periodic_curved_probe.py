"""Exact Fourier algebra check of the integrated n=-2 pole cancellation.

Algebraic periodic wall/frame data on D0 only; no closed curve is realized.
Uses the real angular recurrence of stage10_max2_angular_probe.
"""
import json,time
from pathlib import Path
from sympy import I, factor
from sympy.polys.domains import QQ_I
from sympy.polys.fields import field
import stage10_max2_angular_probe as A

RF,n=field('n',QQ_I)
def rf(x):return RF(x)
class Fourier:
    def __init__(self,a=0):
        if isinstance(a,Fourier):self.a=a.a.copy()
        elif isinstance(a,dict):self.a={q:rf(v) for q,v in a.items() if v}
        else:self.a={0:rf(a)} if a else {}
    def __add__(self,b):
        b=Fourier(b);d=self.a.copy()
        for q,v in b.a.items():d[q]=d.get(q,rf(0))+v
        return Fourier(d)
    __radd__=__add__
    def __neg__(self):return Fourier({q:-v for q,v in self.a.items()})
    def __sub__(self,b):return self+-Fourier(b)
    def __rsub__(self,b):return Fourier(b)+-self
    def __mul__(self,b):
        b=Fourier(b);d={}
        for q,v in self.a.items():
            for r,w in b.a.items():d[q+r]=d.get(q+r,rf(0))+v*w
        return Fourier(d)
    __rmul__=__mul__
    def __truediv__(self,b):
        b=Fourier(b)
        assert set(b.a)=={0},'only constant Fourier division is used'
        return Fourier({q:v/b.a[0] for q,v in self.a.items()})
    def __pow__(self,e):
        out=Fourier(1)
        for _ in range(e):out=out*self
        return out
    def der(self):return Fourier({q:rf(I*q)*v for q,v in self.a.items()})
    def value0(self):return sum(self.a.values(),rf(0))

A.RF=RF;A.n=n;A.rf=rf;A.Jet=Fourier
Z=Fourier();O=Fourier(1)
co=Fourier({1:rf(1)/2,-1:rf(1)/2})
si=Fourier({1:rf(-I)/2,-1:rf(I)/2})
a=1+co;e=2+si;v=2*a*e+rf(68)/27+si*rf(8)/9
B=(-2*a*e+3*v)*(a*a+e*e)+(a*a.der()-e*e.der())-a*e-a.der()*e.der()-2*a.der()-e.der()-1+v
Lam=(a*a-e*e)/2;Vaux=(a*e).der()+(a.der()-2*e.der())/2-v.der()/2+3*(2*a+e)/2-rf(3)/2
I0=1-co;IR=si/2
walls={1:{2:a,3:-v,4:Z,5:-B+si,6:e,7:Z},2:{2:e,3:v,4:Z,5:Z,6:Z,7:Z}}
A.tau=O;A.x=O;A.y=Fourier(2);A.ell=Z;A.delta=Z;A.u=Z;A.Kc=Fourier(5);A.k2=rf(2)
A.xi1=Fourier(-2);A.xi2=O;A.eta1=Fourier(-1);A.eta2=Fourier(-2);A.walls=walls
A.WC={(i,m,h):A.wall_power(i,m,h) for i in (1,2) for m in range(1,7) for h in range(1,m+1)}
z=-I0*(n*(n+3)/(n+2))-(Lam-Lam.value0())*(n*n*(n+3)/(n+2))-IR*(2*n/((n+1)*(n+2)))-(Vaux-Vaux.value0())*(n/(n+2))
started=time.time();V=[{0:(Z,O)}]
for j in (1,2,3,4):V.append(A.extend(V,j,z if j==2 else None))
compat=A.U(V,4,2)+sum((A.cs(q)*c for q,(c,s) in V[4].items()),Fourier())
assert not compat.a, 'forced periodic first row failed'
G5=A.source(V,5);get=lambda q,i:G5.get(q,A.pairzero())[i]
D1=-(n+5)*A.U(V,5,2)-get(-3,1)/(2*(n+1))+get(-1,1)/6-get(1,1)/(2*(n+3))+get(3,1)/2
D2=(n+5)*A.U(V,5,1)+get(-3,0)/(2*(n+1))+get(-1,0)/6+get(1,0)/(2*(n+3))+get(3,0)/2
E=A.U(V,6,1,True)+A.U(V,6,2,True)+a*D1+e*D2+A.proj(A.source(V,6),6)
r=E.a.get(0,rf(0))/n
out={'scope':'Exact algebraic periodic D0 coefficient data only; no closed curve/physical field',
     'seconds':time.time()-started,'period_normalized_by_2pi':str(factor(r.as_expr())),
     'numerator_degree':r.numer.degree(),'denominator':str(factor(r.denom.as_expr())),
     'forced_first_row':'identically zero at every Fourier mode',
     'all_longitudinal_modes_retained':True}
path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2),flush=True)
