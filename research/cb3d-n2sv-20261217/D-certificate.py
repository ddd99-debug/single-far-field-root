"""Exact integer certificate for the ordered real moment signs. Python 3."""
from math import factorial as fac, comb
from functools import reduce

def plus(a,b):
    v=[(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
       for i in range(max(len(a),len(b)))]
    while len(v)>1 and v[-1]==0:
        v.pop()
    return v

def times(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y
    return plus(v,[0])

def shift(p,t):
    return [sum(comb(i,j)*p[i]*t**(i-j) for i in range(j,len(p)))
            for j in range(len(p))]

def product(polys):
    return reduce(times,polys,[1])

def pair(l):
    # D_l = sum i^j (l+j)! / [2^j j! (l-j)!] times x^(l-j)
    re,im=[0]*(l+1),[0]*(l+1)
    for j in range(l+1):
        a,b=fac(l+j),2**j*fac(j)*fac(l-j)
        assert a%b==0
        (re if j%2==0 else im)[l-j]=(-1)**(j//2)*(a//b)
    return re,im

def polynomial(n,alpha):
    # Multiply Re M_n - alpha Im M_n by (2n+1)! and all squared denominators
    den=[plus(times(a,a),times(b,b)) for a,b in map(pair,range(n+1))]
    terms=[]
    for l in range(n+1):
        a,b=pair(l)
        num=fac(2*n+1)*fac(n)**2*(2*l+1)*(-1)**l
        div=fac(n-l)*fac(n+l+1)
        assert num%div==0
        terms.append(product(den[:l]+den[l+1:]+[[0]*l+[num//div],plus(a,times([alpha],b))]))
    return reduce(plus,terms,[0])

if __name__=="__main__":
    for n in [0,2,4,6]:
        q=polynomial(n,2)
        v=shift(times([(-1)**(n//2)],q),4)
        print(n,len(v)-1,min(v),v[-1],sum(x<0 for x in v))
        assert all(x>0 for x in v)
