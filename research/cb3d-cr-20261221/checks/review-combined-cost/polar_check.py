"""Check J.15 using a polar Fourier solve and the projected transport weight."""
import sympy as S
from functools import lru_cache
from collections import defaultdict
I=S.I
R=S.Rational
def add_scaled(V,U,s):
    for k,val in U.items(): V[k]=S.expand(V[k]+s*val)
def multiply(V,U):
    ans=defaultdict(int)
    for k,val in V.items():
        for l,w in U.items(): ans[k+l]+=val*w
    return {k:S.expand(val) for k,val in ans.items() if val}
unit={0:1}
cs={1:(1-I)/2,-1:(1+I)/2}
rad=[unit]
for _ in range(5): rad.append(multiply(rad[-1],cs))
# rho^n exp(ik theta) along q/p = t, then evaluate t=P^2/2-P^3/48
@lru_cache(None)
def factor(n,k,d):
    assert (n+k)%2==0
    return I**d*sum((-1)**(d-u)*S.binomial((n+k)//2,u)*S.binomial((n-k)//2,d-u) for u in range(d+1))
def side(h,f,der=False):
    # d is degree in t. At most d=2 needed through relative order 5.
    p={0:(0,1),2:(1,R(1,2)),3:(1,-R(1,48)),4:(2,R(1,4)),5:(2,-R(1,48))}
    val=0
    for n,F in f.items():
        if h-n not in p: continue
        d,w=p[h-n]
        if der:w*=d+1
        val+=w*sum(v*factor(n,k,d+int(der)) for k,v in F.items())
    return S.expand(val)
@lru_cache(None)
def wave(a,j):
    f={a:{abs(a):-I/2,-abs(a):I/2}}
    lam=2*(R(1,4)-j*j)
    for n in range(a+1,a+6):
        src=defaultdict(int)
        for r in range(n-a-1):
            add_scaled(src,multiply(rad[r],f[n-2-r]),-lam*(-1)**r*(r+1))
        f[n]=v=defaultdict(int)
        for k,b in src.items():
            if not b: continue
            assert n*n!=k*k
            v[k]=S.expand(b/(n*n-k*k))
        residual=side(n,f)
        if n%4==2:
            assert not residual
        else:
            # choose a cos(|n| phi)+b sin(|n| phi) correcting both rays
            m=abs(n)
            c=-residual
            s=c*(1-S.cos(m*S.pi/2))/S.sin(m*S.pi/2) if m%2 else 0
            v[m]+=c/2+s/(2*I)
            v[-m]+=c/2-s/(2*I)
            assert side(n,f)==0
    return [side(a+d,f,True) for d in range(6)]
def product(j,k):
    reg,sing=wave(2,j),wave(-6,k)
    metric={0:1,4:R(9,4),5:-R(1,4)}
    return sum(val*sum(reg[l]*sing[5-n-l] for l in range(6-n)) for n,val in metric.items()).expand()
a,b,c=product(0,3),product(1,2),product(1,4)
print("J.15 base, low, high:",a,b,c)
print("differences and period ratio:",b-a,c-a,b-a+R(5,4)*(c-a))
assert (b-a,c-a,b-a+R(5,4)*(c-a))==(R(14,15),-R(472,15),-R(192,5))
# Leading scalar in J.17, after adjoints
x=S.Symbol("x",positive=True)
w=-S.sin(x)
A=1/w**2
p=S.diff(4*w*A,x,2)-S.diff(6*S.diff(w,x)*A,x)-2*w*A
q=S.diff(A,x,4)+S.diff(A,x,2)
z=-S.diff(p/8,x,3)-S.diff(R(7,48)*p*S.cot(x),x,2)-S.diff(q*w/2,x)-q*S.cos(x)/6
print("J.17 leading coefficient",S.limit(z*x**6,x,0))
assert S.limit(z*x**6,x,0)==-R(1235,3)
