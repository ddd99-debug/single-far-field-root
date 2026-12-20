"""Audit fixed inequalities in geometry.md, wave-body.md and mirror-turn-union.md.
No PDE solver or use of approximate floating-point data. Run without -O.
"""
from fractions import Fraction as Q
from math import factorial
import sys
if not __debug__:
    sys.exit("Run without -O")

def cube(x):
    # Positive cube root enclosure with rational endpoints.
    assert x>=0
    n=10**15
    lo=0
    hi=n*(1+int(x))
    while hi-lo>1:
        mid=(hi+lo)//2
        if Q(mid,n)**3<=x:lo=mid
        else:hi=mid
    a,b=Q(lo,n),Q(hi,n)
    assert a**3<=x<b**3
    return a,b

def exp_neg(t,n):
    assert 0<=t<=1
    return sum((-t)**j/factorial(j) for j in range(n+1))

def L(s):
    a,b=cube(Q(".001")/Q(s))
    return exp_neg(b,13),exp_neg(a,14)

def lower(x,y):
    assert x>Q(y),(x,y)

def upper(x,y):
    assert x<Q(y),(x,y)

def geometry():
    # Integral of v times (v-1/4)(v-3/4). Use r dr = -b^2 v dv.
    F=lambda v:v**4/4-v**3/3+3*v**2/32
    cap=F(Q(1))-F(Q(3,4))
    ring=F(Q(3,4))-F(Q(1,4))
    assert cap==Q(59,3072)
    assert Q(1,3)+ring==Q(1,3)-Q(1,96)
    # Support, slope, and room brackets of the undeformed template.
    t0,t1=Q(".516"),Q(".517")
    assert t0**2<Q(4,15)<t1**2
    # min(v^2+1/v)=3*4^(-1/3) on (0,1]. min(-v^2+1/v)=0.
    upper(t1*(Q(35,16)-3*cube(Q(1,4))[0]),".16")
    lower(t0*Q(35,16),"1.12")
    upper(t1*Q(35,16),"1.15")
    lower(t0*Q(3,16),".09")
    upper(t1*Q(3,16),".1")
    upper(t1*Q(1,16),".04")
    lower(Q(7,135),Q(".2")**2)
    # sqrt(15)/4-sqrt(7)/4 > .30
    lower(Q(15,16),Q(".968")**2)
    upper(Q(7,16),Q(".662")**2)
    # pi between 3.14 and 22/7 suffices.
    for length,first_excluded in [(Q(5,4),6),(Q(2),10)]:
        lower((Q("3.14")*first_excluded/length)**2,225)
    upper(Q(22,7)**2*(Q(".78")**(-2)+5*Q(".84")**(-2)),196)
    print("G. |H|/(4*pi*tau*b^3) =",cap)
    print("G. |A triangle B|/(8*pi*tau*b^3) =",Q(1,3)+ring)
    print("G. spectral gap at selected scale at least",Q(225-196,2*(5*9**2+1)*225))

def w5():
    # max |z|/(1+.3 z^2) on [-1,1] is 1/1.3.
    m0,m1=Q(".944"),Q("1.06")
    e0=exp_neg(Q(".074")/Q("1.3"),13)
    assert e0>m0 and 1/e0<m1
    # Derivative of oscillatory term uses max v exp(-v)=1/e.
    b0,b1=cube(Q(40))
    lower(b0,"3.4")
    upper(Q(".2")*(1+b1)*exp_neg(Q(1),14)/3,".11")
    upper(Q("1.04")*m1,"1.103")
    for s,t in [(".1",".805"),(".4",".872"),(".8",".897"),(".55",".885"),(".28",".858")]:
        lower(L(s)[0],t)
    upper(L(".6")[1],".889")
    lower(Q("2.32")*m0*Q(".805")-Q(".2"),1)
    lower(Q("1.904")*m0*Q(".872")-Q(".2"),"1.36")
    # Lower bounds for 2a times derivative are concave quadratics in S.
    for i,j,M in [("0",".1","-.2"),(".1",".4","1"),(".4",".8","1.36")]:
        for s in [Q(i),Q(j)]:
            lower(Q(".8")+2*s*(Q(M)-1)-Q("1.103")*s**2-Q(".11")*s,0)
    lower(Q("1.28")*m0*Q(".897")-Q(".2"),".88")
    lower(Q(".8")*(Q(".8")-Q(".12")*Q("1.4")),".505")
    upper(Q("3.36")*m1*Q(".889")+Q(".2"),"3.37")
    upper(Q(".6")*(Q(".6")*Q("2.37")-Q(".8")),".374")
    lower(Q("2.736")*m0*Q(".805")-Q(".2"),1)
    upper(Q(".1")*(Q(".8")+Q("1.2")*Q(".1")),".48")
    upper(Q(".28")*Q("2.37"),".8")
    lower(Q(".55")*(Q("3.308")*m0*Q(".885")-Q("1.2")),".8")
    upper(Q(".95")**2/(1-Q(".95")**2),Q("3.05")**2)
    lower(Q("1.04")-Q("3.36")*Q(".074")*Q("3.05"),0)
    lower(3*m0*Q(".858")-Q(".2"),2)
    print("W5. exponential, fold, ordering, and inner transversality inequalities OK")
    return b0,b1

def contour(b):
    # theta=3 atan(t), t=1/cbrt(40), cos=R, sin=I.
    # tan(theta)=(3t-t^3)/(1-3t^2), with both numerator and denominator positive.
    t0,t1=1/b[1],1/b[0]
    assert 0<t0<t1 and 3*t1**2<1
    l=(3*t0-t1**3)/(1-3*t0**2)
    u=(3*t1-t0**3)/(1-3*t1**2)
    assert 1<l<u
    r0,r1=Q(".65"),Q(".66")
    i0,i1=Q(".75"),Q(".76")
    assert r0**2*(1+u**2)<1<r1**2*(1+l**2)
    assert i0**2*(1+l**2)<l**2 and i1**2*(1+u**2)>u**2
    # J8 entries A=H+(2I-J)s, B=2R-H-Js, |s|<=1, J in [0,I].
    # Early real part: H<=R/2, J=0, B>=3R/2.
    # Ascent H=R/2: A>=R/2 on s>=0, B>=3R/2 on s<=0.
    # Horizontal J=I: A+B=2R. Descent H=2I+1 and later real part: A>=1.
    lower(min(3*r0/2,r0/2,r0,Q(1)),".32")
    # No stationary phase on either real h piece from theta>pi/4.
    # Exponent comparisons in Section 6, without logarithmic factors.
    eps=Q(3)
    eta=eps*Q(4,5)
    assert min(2*eta,eps+eta,4+eps-eta,2*eps)>4
    print("W5. 0.65 < R < 0.66, 0.75 < I < 0.76, theta > pi/4")
    print("J8. leading pointwise maximum margin on detour > 0.32")
    print("J9. smallest exponent in discarded powers",min(2*eta,eps+eta,4+eps-eta,2*eps))

if __name__=="__main__":
    geometry()
    contour(w5())
