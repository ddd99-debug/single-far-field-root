"""Rational bounds on the input b and the polar gap. No numerical Bessel implementation."""
from fractions import Fraction as F
from math import factorial

def J(n,x):
    s=x*x/4
    vals=[(-s)**k/(factorial(k)*factorial(k+n)) for k in range(20)]
    assert 0<s<4
    return sum(vals),sum(vals[:-1])
def expplus(x):
    assert 0<x<1
    val=sum(x**k/factorial(k) for k in range(25))
    return val,val+2*x**25/factorial(25)
def show(name,L,U,d=8):
    m=10**d
    print(name,F(L*m//1,m),F((U*m//1)+1,m))
    print("  decimals",int(L*m)//m,".",str(int(L*m)%m).zfill(d), '..',int(U*m+1)//m,".",str(int(U*m+1)%m).zfill(d))
def p(B,sg):
    return F(1,2)*sg+(F(1)+F(95,24)+sg*(1+F(11,6)+B/15+F(1189,120)))/65
assert F(1,2)-F(4,6)+F(4**2,48)-F(4**3,720)>0
j0=F(240482555,10**8),F(240482556,10**8)
j1=F(383170597,10**8),F(383170598,10**8)
for k,(a,b) in enumerate((j0,j1)):
    assert J(k,a)[0]>0>J(k,b)[1]
L,U=(4*j1[0]**2-j0[1]**2)/3,(4*j1[1]**2-j0[0]**2)/3
show("b^2",L,U)
from math import isqrt
s=10**9
l,u=F(isqrt(int(s*s*L)),s),F(isqrt(int(s*s*U))+1,s)
assert 4<l<u
show("b",l,u)
delta=l*(expplus(p(L,1))[0]-1/expplus(-p(L,-1))[0])
Delta=u*(expplus(p(U,1))[1]-1/expplus(-p(U,-1))[1])
show("pole gap",delta,Delta)
assert delta>7
show("HT R",F(1),1/(1-(F(22,7)/delta)**2))
