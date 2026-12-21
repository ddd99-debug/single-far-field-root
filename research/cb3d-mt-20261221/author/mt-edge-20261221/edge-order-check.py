"""Finite exact cross-check. Python standard library, no PDE solver needed.
Angular polynomials are dictionaries n -> rational coefficient of exp(i*n*phi).
Corrections for all angular frequencies of all earlier terms are kept.
"""
from math import comb
from fractions import Fraction as Q

def plus(*args):
    c = {}
    for d in args:
        for t,x in d.items():
            c[t] = c.get(t,0)+x
    return {t:x for t,x in c.items() if x}

def mul(*args):
    c = {0:Q(1)}
    for d in args:
        if not isinstance(d,dict):
            d = {0:d}
        e = {}
        for t,x in c.items():
            for r,y in d.items():
                e[t+r] = e.get(t+r,0)+x*y
        c = {t:x for t,x in e.items() if x}
    return c

def V(j,F):
    return {t:x*((16*comb(2,j) if j<=2 else 0)+(-1)**j*(j+1)*(Q(1,4)-t*t))
            for t,x in F.items()}
def X(F):
    return V(0,F)
def Y(F):
    return V(1,F)
def Z(F):
    return V(3,F)

def symmetric_defect(m,N,H,A):
    # H[d] coefficient of v^d, F[i,j] coefficient of u^i v^j.
    powers = [{0:{0:Q(1)}}]
    for i in range(N//min(H)):
        p = {}
        for k,f in powers[-1].items():
            for l,h in H.items():
                if k+l<=N:
                    p[k+l] = plus(p.get(k+l,{}),mul(f,h))
        powers.append(p)
    F = {}
    for n in range(m,N+1):
        terms = []
        for i in range(1,len(powers)):
            for d,h in powers[i].items():
                if d<=n:
                    terms.append(mul(h,F.get((i,n-d),{})))
        htrace = plus(*terms)
        # A particular homogeneous solution. Its u^0 and u^1 terms are zero.
        f = [{},{}]
        for i in range(0,n-1):
            j = n-2-i
            rhs = [mul((j+2)*(j+1),f[i])]
            for l in range(0,max(i,j)+1):
                rhs.append(V(l,plus(F.get((i-l,j),{}),F.get((i,j-l),{}))))
            f.append(mul(Q(-1,(i+2)*(i+1)),plus(*rhs)))
        # Symmetrize before using the remaining one-dimensional harmonic freedom.
        g = [mul(Q(1,2),plus(f[i],f[n-i])) for i in range(n+1)]
        r = plus(g[0],htrace)
        if n==N:
            assert n%4==2
            return r
        if n%4==2:
            assert not r, (m,n,r)
            # Exercise arbitrary free data at *all* intermediate resonances.
            data = A if n==m else {2:Q(8),-2:Q(8),0:Q(n)}
            h = [Q(((-1)**(i//2))*comb(n,i),n) if i%2 else 0 for i in range(n+1)]
        else:
            data = mul(-1,r)
            # Exact Re((1-i)^n i^j), with common powers of two removed.
            def cosine(k):
                return [1,1,0,-1,-1,-1,0,1][k%8]
            h = [Q(comb(n,i)*cosine(2*i-n),cosine(n)) for i in range(n+1)]
        for i in range(n+1):
            F[i,n-i] = plus(g[i],mul(h[i],data))
        assert all(F[i,n-i]==F[n-i,i] for i in range(n+1))

def projected(m,N,P,L,R,H,A,quartic):
    # Quartic with P,L,R,H occupying relative offsets -5,-3,-2,0.
    # Quadratic with P empty and L,R,H at -3,-2,0.
    a,c = m+1,N-1
    items = [mul(H,A),mul(Q(-1,2*a),R,X(A)),mul(Q(1,2*c),X(mul(R,A))),
             mul(Q(-1,4*a),L,Y(A)),mul(Q(1,4*c),Y(mul(L,A)))]
    if P:
        assert quartic
        items += [
            mul(Q(1,8*a*(a+2)),P,plus(X(Y(A)),mul(-(a+1),Z(A)))),
            mul(Q(1,8*c*(c-2)),plus(X(Y(mul(P,A))),mul(c-1,Z(mul(P,A))))),
            mul(Q(-1,8*a*c),plus(Y(mul(P,X(A))),X(mul(P,Y(A)))))]
        if N==m+8:
            items += [mul(2,P,L,A),mul(Q(-m-5,2*a),P,P,X(A)),
                      mul(1,P,X(mul(P,A))),mul(Q(-m-3,2*c),X(mul(P,P,A)))]
    if N==m+4:
        items += [mul(-2,L,E,A),mul(-3,L,L,R,A),mul(2,L,L,L,L,A),
                  mul(Q(m+3,2*a),L,L,X(A)),mul(-1,L,X(mul(L,A))),
                  mul(Q(m+1,2*c),X(mul(L,L,A)))]
    return plus(*items)

P = {0:Q(2),1:Q(3),-1:Q(3)}
L = {2:Q(1),-2:Q(1),0:Q(3)}
R = {3:Q(2),-3:Q(2)}
E = {0:Q(1,5),4:Q(9,5),-4:Q(9,5)}
H = {2:Q(-3,7),-2:Q(-3,7)}
A = {0:Q(13),2:Q(1),-2:Q(1)}
if __name__=="__main__":
    count=0
    for m in (2,6,10,14,18):
        for j in (1,2,3,5):
            n = 4*j
            G = {n-2:L,n-1:R,n:E,n+1:H}
            g = symmetric_defect(m,m+n,G,A)
            assert g==projected(m,m+n,{},L,R,H,A,False),("second",m,j,g)
            n += 4
            G = {n-4:P,n-2:L,n-1:R,n:E,n+1:H}
            g = symmetric_defect(m,m+n,G,A)
            assert g==projected(m,m+n,P,L,R,H,A,True),("fourth",m,j,g)
            count+=2
        print("Passed m=",m)
    print("Laurent-polynomial cases =", count)
    U = Q(-2,945)*(256+Q(33,4)-Q(1,16))
    good = []
    for m in (2,6,10,14,18):
        for n in range(7):
            A = {n:Q(1)}
            G = {4:{0:Q(1)},7:{0:Q(-4)},8:E,9:{0:U}}
            r = symmetric_defect(m,m+8,G,A)
            t = Q(1,4)-n*n
            expected = U+Q(2,(m+1)*(m+3)*(m+5)*(m+7))*(256-t*t+(m*m+8*m+13)*t)
            assert r==mul(expected,A)
            if not r:
                good.append((m,n))
    print("Low coefficients =",good,"h9 =",U)
