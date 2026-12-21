"""Static trace derivative at order fourteen with respect to central order six.
Rational arithmetic. J1 notation, t,x in scaled units, y=u/sqrt(2).
Use input exp(i*n*theta), so the angular coefficient is lambda=1/4-n^2.
We use polynomial coefficients in lambda and subtract trace by the even harmonic.
"""
from fractions import Fraction as F
from math import comb

N = 14
H = {3:F(1,2),4:F(-1,48),7:F(119,2880),9:F(127,69120)}
def monomial(m,j,l):
    # [y^l] (y+H)^(m-j) (y-H)^j, since t=y+H, x=y-H
    W={0:F(1)}
    for i in range(m):
        Z={}
        for r,v in W.items():
            Z[r+1]=Z.get(r+1,0)+v
            for k,a in H.items():
                if r+k<=l:Z[r+k]=Z.get(r+k,0)+v*a*(-1 if i<j else 1)
        W=Z
    return W.get(l,0)

def trace(base,end):
    # coeff[m,j,p] = [t^(m-j) x^j lambda^p] W
    coeff={}
    def val(m,j,p): return coeff.get((m,j,p),0)
    for m in range(base,end+1):
        for p in range(N+1):
            for j in range(2,m+1,2):
                s=(m-j+2)*(m-j+1)*val(m,j-2,p)
                for q in range(m-j+1):
                    s+=(-1)**q*(q+1)*val(m-2-q,j-2,p-1)
                if s: coeff[m,j,p]=F(-s,j*(j-1))
        T=[F(0)]*(N+1)
        for (a,j,p),v in coeff.items(): T[p]+=v*monomial(a,j,m)
        if m==end:return T
        w=sum(comb(m,j)*(-1)**(j//2) for j in range(0,m+1,2))
        if not w: assert not any(T), (base,m,T)
        for p in range(N+1):
            c=-T[p]/w if w else F(int((m,p)==(base,0)))
            if c:
                for j in range(0,m+1,2):
                    coeff[m,j,p]=val(m,j,p)+c*comb(m,j)*(-1)**(j//2)

def symbolic(base,end):
    # convert lambda -> X + 1/4, X=partial_theta^2
    p=trace(base,end)
    return [sum(p[j]*comb(j,k)*F(1,4)**(j-k)
                   for j in range(k,N+1)) for k in range(N+1)]

if __name__=="__main__":
    a=symbolic(2,10)
    b=symbolic(6,14)
    assert a == [F(0),F(1,405),F(1,405)]+[F(0)]*(N-2)
    assert b == [F(64,9009),F(244,45045),F(-4,1287)]+[F(0)]*(N-2)
    print("32*T10, center 2:", *a[:3])
    print("128*T14, center 6:", *b[:3])

