#!/usr/bin/env python3
"""Exact Laurent-polynomial checks for the NEW divided differences only."""
from fractions import Fraction as F
import json

def add(a,b):
    c=dict(a)
    for k,v in b.items(): c[k]=c.get(k,F(0))+v
    return {k:v for k,v in c.items() if v}
def scale(a,s): return {k:v*s for k,v in a.items() if v*s}
def mul(a,b):
    c={}
    for (i,j),v in a.items():
        for (k,l),w in b.items(): c[(i+k,j+l)]=c.get((i+k,j+l),F(0))+v*w
    return {k:v for k,v in c.items() if v}
def mono(i,j,c=1): return {(i,j):F(c)}
def shift(a,i,j): return {(k+i,l+j):v for (k,l),v in a.items()}
xmy=add(mono(1,0),mono(0,1,-1)); square=mul(xmy,xmy)
checks=0
for n in range(-24,25):
    if n>0:
        D={(n-1-j,j):F(1) for j in range(n)}
        U={(n-2-j,j):F(n-1-j) for j in range(max(n-1,0))}
        V={(n-2-j,j):F(-j-1) for j in range(max(n-1,0))}
        S={(n-3-j,j):F((j+1)*(n-2-j)) for j in range(max(n-2,0))}
    elif n<0:
        m=-n
        D={(m-1-j-m,j-m):F(-1) for j in range(m)}
        P={}
        for l in range(1,m+1):
            for k in range(l): P=add(P,mono(l-1-k,m-l+k))
        U=shift(P,-m-1,-m)
        V={(j,i):-v for (i,j),v in U.items()}
        S=shift({(m-1-j,j):F(-(j+1)*(m-j)) for j in range(m)},-m-1,-m-1)
    else: D=U=V=S={}
    dx=mono(n-1,0,n) if n else {};dy=mono(0,n-1,n) if n else {}
    assert mul(xmy,D)==add(mono(n,0),mono(0,n,-1)); checks+=1
    assert mul(xmy,U)==add(dx,scale(D,-1)); checks+=1
    assert mul(xmy,V)==add(dy,scale(D,-1)); checks+=1
    assert mul(square,S)==add(add(dx,dy),scale(D,-2)); checks+=1
    bound=F(abs(n)*(abs(n)+1)*(abs(n)+2),6)
    assert sum(abs(v) for v in S.values())<=bound;checks+=1
# Complete polynomial identity J-M^2=(x-y)^2(M S+U V).
h={-3:F(2,7),-1:F(-1,5),0:F(1,2),2:F(3,8),5:F(-1,9)}
b=F(7)
D=U=V=S={};px={};py={}
for n,c in h.items():
    if n>0:
        dn={(n-1-j,j):F(1) for j in range(n)}
        un={(n-2-j,j):F(n-1-j) for j in range(max(n-1,0))}
        vn={(n-2-j,j):F(-j-1) for j in range(max(n-1,0))}
        sn={(n-3-j,j):F((j+1)*(n-2-j)) for j in range(max(n-2,0))}
    elif n<0:
        m=-n;dn={(m-1-j-m,j-m):F(-1) for j in range(m)};p={}
        for l in range(1,m+1):
            for k in range(l):p=add(p,mono(l-1-k,m-l+k))
        un=shift(p,-m-1,-m);vn={(j,i):-v for (i,j),v in un.items()}
        sn=shift({(m-1-j,j):F(-(j+1)*(m-j)) for j in range(m)},-m-1,-m-1)
    else:dn=un=vn=sn={}
    D=add(D,scale(dn,c));U=add(U,scale(un,c));V=add(V,scale(vn,c));S=add(S,scale(sn,c))
    if n:px=add(px,mono(n-1,0,n*c));py=add(py,mono(0,n-1,n*c))
M=add(mono(0,0,b),D)
J=mul(add(mono(0,0,b),px),add(mono(0,0,b),py))
assert add(J,scale(mul(M,M),-1))==mul(square,add(mul(M,S),mul(U,V)));checks+=1
print(json.dumps({'exact_new_Laurent_identity_checks':checks,'status':'PASS',
 'scope':'finite algebra tests supporting the all-integer formulas in RESULT; not an independent audit'},indent=2))
