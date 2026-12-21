"""Exact wall response at frozen c2,c6. Only fractions and commuting symbols.
x,t are divided by b. y=u/(sqrt(2)*b), H=h/(sqrt(2)*b), B=b^2.
A=b^2 c2 and L=b^6 c6 denote the incident-to-edge coefficients in these units.
Subscripts j on H are Taylor degrees. A number of apostrophes denotes derivatives in theta.
"""
from fractions import Fraction as F
from math import comb

class P(dict):
    def __init__(self,data=0):
        if isinstance(data,str): data={(data,):1}
        elif not isinstance(data,dict): data={():F(data)}
        super().__init__({m:F(c) for m,c in data.items() if c})
    def __add__(self,other):
        v=self.copy()
        for m,c in P(other).items():v[m]=v.get(m,0)+c
        return P(v)
    __radd__=__add__
    def __neg__(self):return P({m:-c for m,c in self.items()})
    def __sub__(self,other):return self+(-P(other))
    def __rsub__(self,other):return P(other)+(-self)
    def __mul__(self,other):
        v={}
        w=P(other)
        for m,c in self.items():
            for n,d in w.items():
                a=tuple(sorted(m+n))
                v[a]=v.get(a,0)+c*d
        return P(v)
    __rmul__=__mul__
    def __truediv__(self,d):return self*F(1,d)
    def drv(self):
        v=P()
        for m,c in self.items():
            for i,g in enumerate(m):
                if g=='B':continue
                v+=P({tuple(sorted(m[:i]+(g+"'",)+m[i+1:])):c})
        return v
    def __str__(self):
        return ' + '.join(str(c)+'*'+'*'.join(m) for m,c in sorted(self.items())) or '0'

A,B,L,H6,H7,H8,H9=map(P,'A B L H6 H7 H8 H9'.split())
H={3:P(F(1,2)),4:P(-F(1,48)),5:B/30,6:H6,7:H7,8:H8,9:H9}
def op(p,k):
    return (-1)**k*(k+1)*(p.drv().drv()+p/4)+(B*p if k==0 else 0)

def mono(n,j,degree):
    # coefficient of y^degree in t^{n-j}x^j, t=y+H, x=y-H
    q={0:P(1)}
    for i in range(n):
        p=q.copy()
        for r,s in q.items():
            for l,c in H.items():
                k=r+l-1
                if k<=degree-n:p[k]=p.get(k,P())+(-1 if i<j else 1)*s*c
        q=p
    return q.get(degree-n,P())

def solve(N,input2,input6):
    coeff={}
    traces={}
    for n in range(2,N+1):
        # Here j is x degree
        coeff[n,0]=P()
        for j in range(2,n+1,2):
            s=coeff[n,j-2]*(n-j+2)*(n-j+1)
            for k in range(n-j+1):s+=op(coeff.get((n-2-k,j-2),P()),k)
            coeff[n,j]=-s/(j*(j-1))
        trail=sum((v*mono(l,j,n) for (l,j),v in coeff.items()),P())
        traces[n]=trail
        w=sum(comb(n,j)*(-1)**(j//2) for j in range(0,n+1,2))
        if w: c=-trail/w
        else: c={2:input2,6:input6}.get(n,P())
        for j in range(0,n+1,2):coeff[n,j]+=c*comb(n,j)*(-1)**(j//2)
    return coeff,traces

def log_series(deg):
    # log(1+(2y+2H+2y^2+2H^2))/2 and sum a_j ((y-H)/R)^j
    def mul(f,g):
        return [sum((f[i]*g[k-i] for i in range(k+1)),P()) for k in range(deg+1)]
    def unit():return [P(1)]+[P()]*deg
    x=[P(int(k==1))-H.get(k,P()) for k in range(deg+1)]
    t=[P(int(k==1))+H.get(k,P()) for k in range(deg+1)]
    w=[2*s+q+r for s,q,r in zip(t,mul(t,t),mul(x,x))]
    log=[P()]*(deg+1)
    d=unit()
    v=unit()
    c=F(1)
    for j in range(1,deg+1):
        d=mul(d,w)
        c*=F(1-2*j,2*j)
        v=[q+c*r for q,r in zip(v,d)]
        log=[q+F((-1)**(j+1),2*j)*r for q,r in zip(log,d)]
    v=mul(x,v)
    g=unit()
    a=[]
    for j in range(1,deg+1):
        g=mul(g,v)
        assert g[j]==P(1)
        a.append(log[j])
        log=[q-a[-1]*r for q,r in zip(log,g)]
    assert not any(log)
    return a
if __name__=='__main__':
    coeff,trace=solve(10,A,L)
    for j in range(2,11):
        print('center',j,coeff[j,0])
        if j%4==2:print('trace',j,trace[j])
    print('P5')
    a=log_series(5)
    for j,p in enumerate(a,1):print(j,p)
    coeff,trace=solve(6,P(F(1,2)),P())
    assert not trace[6]
    assert coeff[4,0]==P(F(1,4))-(B+F(1,4))/24
    assert not coeff[3,0] and not coeff[5,0] and not coeff[6,0]
    assert a==[P(1),P(1),P(F(11,6)),P(F(95,24)),B/15+F(1189,120)]
