"""Independent low-order rational coefficient checks for X5-X8 and X17.
Uses only Python stdlib. No finite check enters the infinite estimates.
"""
from fractions import Fraction as F
from math import comb, factorial as fac
from itertools import product


def rise(k, j):
    return fac(k+j)//fac(k)


def fall(k, j):
    return fac(k)//fac(k-j)


def pas(n, m):
    return 0 if m<0 or m>n else comb(n, m)


def num(n, j):
    out=F(1)
    for a in range(j):
        out*=n*n-a*(a+1)
    return out


def star(n, j):
    return n*n*num(n, j-1) if j else F(1)


def dy(j, h):
    return pas(j-1,h-1) if h else int(j==0)


def f(k, n, j):
    return sum(dy(j,h)*num(n,h)/(fac(h)*rise(k,h)) for h in range(j+1))


def g(p, n, j):
    return sum(dy(j,h)*(-1)**h*star(n,h)/(fac(h)*fall(p,h)) for h in range(j+1))


def primitive(k, n, j):
    return sum(f(k,n,h)*g(k+j+1,n,j-h)/(k+h+1) for h in range(j+1))


def dual(k, n, j):
    return sum((k+h)*f(k,n,h)*g(k+j-1,n,j-h) for h in range(j+1))


def projected(k, r, m, n, q):
    return sum(f(k,m,h)*f(r,n,j)*g(k+r+q,m+n,q-h-j)
               for h in range(q+1) for j in range(q+1-h))


def contour(k, r, m, n, q, scale):
    out=F(0)
    for j in range(q+1):
        for a in range(j+1):
            for b in range(j-a+1):
                h=j-a-b
                term=F(fac(k)*fac(r)*dy(q,j),fac(k+r+j))
                term*=F(pas(k+r+a+b,k+a)*fall(k+r+j,h),fall(k+r+q,h))
                term*=scale**(q-j)
                term*=(scale**a*num(m,a))*(scale**b*num(n,b))*(-scale)**h*star(m+n,h)/(fac(a)*fac(b)*fac(h))
                out+=term
    return out


def run():
    modes=[F(-7,3),F(0),F(5,4)]
    count=0
    for k,n in product(range(6),modes):
        for j in range(11):
            fk=f(k,n,j)
            if j:
                assert fk*j*(k+j)==n*n*sum((j-h)*f(k,n,h) for h in range(j))
            assert sum(f(k,n,h)*g(k+j,n,j-h) for h in range(j+1))==int(j==0)
            if k>=1:
                # X17 tested in ordinary W representation.
                lhs=(k+j)*fk-((k+j-2)*f(k,n,j-2) if j>=2 else 0)
                rhs=k*f(k-1,n,j)-((k-n*n/(k+1))*f(k+1,n,j-2) if j>=2 else 0)
                assert lhs==rhs
            count+=1
    print("X5 X6 and X17 passed",count)
    count=0
    for k,r,m,n,q in product(range(3),range(3),modes,modes,range(7)):
        a=projected(k,r,m,n,q)
        for scale in (F(1),F(1,16),F(2,3)):
            b=contour(k,r,m,n,q,scale)
            assert a*scale**q==b,(k,r,m,n,q,a,b,scale)
            count+=1
    assert projected(0,0,F(1),F(0),2)==0
    assert contour(0,0,F(1),F(0),2,F(1,16))==0
    print("X7 X8 passed",count)


if __name__=="__main__":
    run()
