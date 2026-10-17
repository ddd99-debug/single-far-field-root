"""Small exact polynomial check; standard library only. No scattering calculation."""
from fractions import Fraction as F
from pathlib import Path
import json
N=5
def c(a): return {(0,)*N:F(a)} if a else {}
def v(j): return {tuple(int(i==j) for i in range(N)):F(1)}
def add(*xs):
    y={}
    for x in xs:
        for k,a in x.items(): y[k]=y.get(k,F(0))+a
    return {k:a for k,a in y.items() if a}
def scale(x,a): return {k:a*b for k,b in x.items() if a*b}
def mul(x,y):
    z={}
    for k,a in x.items():
        for l,b in y.items():
            m=tuple(t+u for t,u in zip(k,l));z[m]=z.get(m,F(0))+a*b
    return {k:a for k,a in z.items() if a}
def powp(x,n):
    y=c(1)
    for _ in range(n): y=mul(y,x)
    return y
z,b,X,S,h=[v(i) for i in range(N)]
x=add(z,mul(h,X));y=add(b,mul(h,add(S,scale(b,-1))));T=mul(b,add(c(1),scale(h,-1)))
P=add(powp(x,4),powp(x,2),powp(y,2),scale(powp(T,2),-1),
      scale(add(powp(y,4),scale(mul(powp(y,2),powp(T,2)),-6),powp(T,4)),F(1,2)),c(-1))
P0=add(powp(z,4),powp(z,2),scale(powp(b,4),-2),c(-1))
d=add(mul(add(scale(z,2),scale(powp(z,3),4)),X),
      mul(add(scale(b,2),scale(powp(b,3),-4)),S),scale(powp(b,4),8))
A2=add(scale(mul(powp(z,2),powp(X,2)),6),scale(mul(powp(b,3),S),12),scale(powp(b,4),-12))
A3=add(scale(mul(z,powp(X,3)),4),scale(mul(b,powp(S,3)),2),scale(mul(powp(b,3),S),-12),scale(powp(b,4),8))
A4=add(powp(X,4),scale(powp(S,4),F(1,2)),scale(mul(b,powp(S,3)),-2),scale(mul(powp(b,3),S),4),scale(powp(b,4),-2))
cone=add(powp(X,2),powp(S,2),scale(mul(b,S),-2))
rhs=add(P0,mul(h,d),mul(powp(h,2),A2),mul(powp(h,3),A3),mul(powp(h,4),A4),mul(powp(h,2),cone))
res=add(P,scale(rhs,-1))
out={'identity_residual_monomials':{str(k):str(a) for k,a in res.items()},'zero':not res,
     'arithmetic':'Python standard-library exact Fraction','scope':'polynomial identity only, not continuation/uniqueness',
     'earlier_sympy_attempt':'ModuleNotFoundError; no install or environment changes',
     'new_model_request':False,'floating_scattering':False}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))

