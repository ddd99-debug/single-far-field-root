"""Exact outward dyadic arithmetic for NCM36-phase-sign.md. Python 3, no dependencies."""
from math import factorial as fact, isqrt, prod
D = 1 << 112
def rat(n, m=1):
    assert m > 0
    return (n*D//m, -((-n*D)//m))
def add(a, b): return (a[0]+b[0], a[1]+b[1])
def neg(a): return (-a[1], -a[0])
def mul(a,b):
    c = (a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return (min(c)//D, -((-max(c))//D))
def times(a,n): return (a[0]*n,a[1]*n) if n>=0 else (a[1]*n,a[0]*n)
def div(a,n):
    assert n>0
    return (a[0]//n,-((-a[1])//n))
def ca(a,b): return (add(a[0],b[0]),add(a[1],b[1]))
def cm(a,b):
    r,i=a
    u,v=b
    return (add(mul(r,u),neg(mul(i,v))), add(mul(r,v),mul(i,u)))
def cs(a,b): return (mul(a[0],b), mul(a[1],b))
def rec(a):
    c,d=a
    u,v=add(mul(c,c),mul(d,d))
    assert u>0
    return cs((c,neg(d)),(D*D//v,-((-D*D)//u)))
def ab(a):
    u,v=a
    return (0,isqrt(max(abs(u[0]),abs(u[1]))**2+max(abs(v[0]),abs(v[1]))**2)+1)
Z=rat(0)
O=rat(1)
zz=(Z,Z)
one=(O,Z)
irot=[one,(Z,O),(neg(O),Z),(Z,neg(O))]
def expi(y):
    assert -14*D<=y[0]<=y[1]<=14*D
    e=one
    for j in range(108,0,-1):
        e=ca(one,cs((neg(e[1]),e[0]),div(y,j)))
    assert 14**109*D<fact(109)
    return ca(e,((-1,1),(-1,1)))
L=15
R=100
M=200
P=[]
for a in range(-M,M+1):
    p=[O,rat(a,M)]
    for n in range(1,L):
        p.append(div(add(mul(rat((2*n+1)*a,M),p[-1]),times(p[-2],-n)),n+1))
    P.append(p)
def Hcoeff(n,x):
    return [cs(irot[(j-n-1)%4],rat(fact(n+j),fact(n-j)*fact(j)*(2*x)**j)) for j in range(n+1)]
def val(c,u):
    v=zz
    for a in reversed(c): v=ca(a,cs(v,u))
    return v
def sphj(n,x):
    t=rat(x**n,prod(range(1,2*n+2,2)))
    s=t
    for j in range(1,32):
        t=div(times(t,-x*x),2*j*(2*n+2*j+1))
        s=add(s,t)
    return add(s,(-max(map(abs,t)),max(map(abs,t))))
def dot(A,p):
    z=zz
    for b,v in zip(A,p): z=ca(z,cs(b,v))
    return z
def check(x):
    b=[]
    c=[]
    lrr=lmm=tail=0
    for n in range(L+1):
        cn=Hcoeff(n,x)
        c.append(cn)
        b.append(cs(cm(irot[n%4],rec(val(cn,O))),times(sphj(n,x),-2*n-1)))
        w=ab(b[-1])[1]*sum(ab(t)[1] for t in cn)
        h=n*(n+1)//2
        d=h*(n-1)*(n+2)//4
        lrr+=w*(n+7)**3
        lmm+=w*((n+5)*(d+16*h+64)+4*h+32)
        tail+=ab(b[-1])[1]*sum(-((-ab(t)[1])//4**j) for j,t in enumerate(cn))
    assert lrr<3*1700*D**2 and lmm<7100*D**2 and 5*tail<16*D**2
    fmin=100*D
    endpoints=[]
    for m in range(3*R+1):
        r=R+m
        A=[cs(cm(bn,val(cn,rat(R,r))),rat(R,r)) for bn,cn in zip(b,c)]
        if m==0:
            A1=[cm(bn,val([cs(v,rat(-j-1)) for j,v in enumerate(cn)],O))
                for bn,cn in zip(b,c)]
        phase=expi(rat(x*(2*r-R),R))
        step=expi(rat(-x*r,R*M))
        for i,p in enumerate(P):
            s=dot(A,p)
            if m:
                w=cs(ca(one,cm(phase,s)),rat(R,m))
            else:
                w=cm(phase,ca(dot(A1,p),cs((neg(s[1]),s[0]),rat(x*(2*M-i),M))))
                if i in (0,2*M): endpoints.append(w)
            fmin=min(fmin,10*w[0][0]+3*w[1][0])
            phase=cm(phase,step)
    assert 10*fmin>9*D
    print("x",x,"minimum times 1000 >=",100*fmin//D,
          "south and north wall dephased derivatives times 1000",
          [[(a*1000//D,-((-b*1000)//D)) for a,b in v] for v in endpoints],flush=True)
for x in [2,1]:
    check(x)
