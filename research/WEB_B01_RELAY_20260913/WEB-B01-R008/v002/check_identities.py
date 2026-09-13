#!/usr/bin/env python3
"""Exact tests of real projection and border signs, not PDE simulations."""
from fractions import Fraction as F
import json

def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sc(a,t):return (a[0]*t,a[1]*t)
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
count=0
for n in range(1,41):
    u=F(8,100)+F(n,10000);v=F(1,10);zeta=(u,v)
    R=lambda a:a[0]-u*a[1]/v
    S=lambda a:a[1]/v
    b=(F(n+1,7),F(n+3,11))
    br=R(b);bs=S(b)
    assert br!=0
    J=lambda a:S(a)-bs*R(a)/br
    y=(F(n,13),F(1-n,17));x=(F(3-n,19),F(n+1,23))
    assert add((R(y),F(0)),sc(zeta,S(y)))==y;count+=1
    assert R(zeta)==0 and S(zeta)==1 and J(zeta)==1;count+=1
    assert J(b)==0;count+=1
    h=R(add(y,sc(x,-1)))/br
    residual=add(add(x,sc(b,h)),sc(y,-1))
    assert R(residual)==0;count+=1
    assert residual==sc(zeta,J(residual));count+=1
    # Scalar J equation is precisely the only nonconstant equation after R recovery.
    assert J(residual)==J(x)-J(y);count+=1
    # Two arbitrary fixed real covectors with ell(zeta)!=0 define the quotient.
    ell=lambda a:F(2)*a[0]-F(3)*a[1]
    assert ell(zeta)!=0
    pi=lambda a:add(a,sc(zeta,-ell(a)/ell(zeta)))
    assert pi(sc(zeta,F(n,29)))==(0,0);count+=1
    assert pi(pi(y))==pi(y);count+=1
print(json.dumps({'exact_real_border_identity_checks':count,'status':'PASS',
 'scope':'new finite rational algebra checks only; not a physical matrix or independent audit'},indent=2))
