"""Independent angular Fourier inversion for the fifth relative term.
All radial powers use P,Q units. Coefficients of exp(i*k*phi) are exact.
Only relative orders 0,2,3,5 enter the product at relative order 5.
"""
from functools import lru_cache
from math import comb
import sympy as S
I=S.I
R=S.Rational
def accumulate(d,k,x):
    d[k]=S.expand(d.get(k,0)+x)
    if not d[k]:del d[k]
def convolve(d,e):
    f={}
    for j,x in d.items():
        for k,y in e.items():accumulate(f,j+k,x*y)
    return f
def gbin(n,k):
    return (-1)**k*comb(k-n-1,k) if n<0 else (comb(n,k) if n>=k else 0)
@lru_cache(None)
def trace(n,k,j):
    assert (k-n)%2==0
    # Coefficients of H(t)=t^2/2-t^3/48 raised to orders 0,1,2
    w={0:{0:1},2:{1:R(1,2)},3:{1:-R(1,48)},4:{2:R(1,4)},5:{2:-R(1,48)}}
    a=(n+k)//2
    b=(n-k)//2
    return sum(q*I**r*sum((-1)**(r-l)*gbin(a,l)*gbin(b,r-l) for l in range(r+1)) for r,q in w.get(j,{}).items())
def ev(A,j,diff=False):
    v=0
    for (n0,t),poly in A.items():
        if t>j:continue
        for k,x in poly.items():
            if not diff:
                v+=x*trace(n0,k,j-t)
            else:
                v+=x*I*((n0+k)*trace(n0-1,k-1,j-t)-(n0-k)*trace(n0-1,k+1,j-t))/2
    return S.expand(v)
@lru_cache(None)
def derive(n0,l):
    m=abs(n0)
    tau=(-1)**(m//2+1)
    op={1:(1-I)/2,-1:(1+I)/2}
    vals={(n0,0):{m:-I/2,-m:I/2}}
    for rel in [2,3,5]:
        n=n0+rel
        block={}
        for (degree,t),a in vals.items():
            r=n-degree-2
            if r<0:continue
            src=a
            for _ in range(r):src=convolve(src,op)
            for k,x in src.items():
                assert n*n!=k*k
                accumulate(block,k,-2*(R(1,4)-l*l)*(-1)**r*(r+1)*x/(n*n-k*k))
        vals[n,rel]=block
        err=ev(vals,rel)
        # Choose harmonic via the values at 0,pi/2, with vanishing free sine when even.
        c=-err
        ss=0 if n%2==0 else -err*(tau-S.cos(n*S.pi/2))/S.sin(n*S.pi/2)
        accumulate(block,n,(c-I*ss)/2)
        accumulate(block,-n,(c+I*ss)/2)
        assert ev(vals,rel)==0
        assert all(S.expand(x*I**k-tau*block.get(-k,0))==0 for k,x in block.items())
    return {j:ev(vals,j,True) for j in (0,2,3,5)}
def density(m,j,l):
    d=convolve(derive(2,j),derive(-m,l))
    return {s:S.expand(d[s]-(d[0]/4 if s==5 else 0)) for s in [0,2,3,5]}
if __name__=='__main__':
    a,b,c=[density(6,j,l)[5] for j,l in ((1,2),(1,4),(0,3))]
    print('J6', a,b,c,'differences',a-c,b-c)
    assert (a-c,b-c)==(R(14,15),-R(472,15))
    print('projected period divided by ell(1)',(a-c)+R(5,4)*(b-c))
    assert (a-c)+R(5,4)*(b-c)==-R(192,5)
    for m in (6,8,10,12,14,16,18,20,24,28,32):
        j,l=S.symbols('j l')
        d=density(m,j,l)
        assert d[0]==2*m
        assert S.simplify(d[2].coeff(l,2)+R(m,m-1))==0
        assert S.simplify(d[2].coeff(j,2)-R(m,3))==0
        assert not (d[3]+2*d[2]).expand().free_symbols
        aa=d[5].coeff(l,4)
        bb=d[5].coeff(j,2).coeff(l,2)
        assert aa==-R(m,(m-3)*(m-1)) and bb==R(2*m,3*(m-1))
        print(m,aa,bb)
