"""Minimal owned Decimal helpers for finite diagnostics; not interval arithmetic."""
from decimal import Decimal, getcontext
from math import factorial
getcontext().prec=180
mpf=Decimal
eps=Decimal(10)**(-179)
class _Context:
    dps=180
mp=_Context()
def factorial(n):
    from math import factorial as f
    return Decimal(f(n))
def fac2(n):
    x=1
    for j in range(n,0,-2):x*=j
    return Decimal(x)
def fsum(xs):return sum(xs,Decimal(0))
def nstr(x,digits=20):return format(x,f'.{digits}g')
def sin(x):
    x=Decimal(x);term=x;value=x;k=0
    while True:
        k+=1;term*=-x*x/Decimal((2*k)*(2*k+1));new=value+term
        if new==value:return new
        value=new
def cos(x):
    x=Decimal(x);term=Decimal(1);value=term;k=0
    while True:
        k+=1;term*=-x*x/Decimal((2*k-1)*(2*k));new=value+term
        if new==value:return new
        value=new
def findroot(fn,bracket):
    lo,hi=bracket;fl=fn(lo);fh=fn(hi)
    assert fl*fh<0
    for unused in range(650):
        mid=(lo+hi)/2
        if mid==lo or mid==hi:break
        fm=fn(mid)
        if fm==0:return mid
        if fm*fl>0:lo=mid;fl=fm
        else:hi=mid
    return (lo+hi)/2
