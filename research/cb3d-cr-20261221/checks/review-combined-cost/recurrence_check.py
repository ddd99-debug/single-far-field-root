"""Standalone arithmetic verification of the displayed expansions, without proof input."""
import sympy as S
from math import comb
B,y,v,X=S.symbols("B y v X")
R=S.Rational
families=[S.symbols(st+"0:13") for st in ["A","L","H_6_","H_7_","H_8_","H_9_"]]
(A,L,h6,h7,h8,h9)=[j[0] for j in families]
nextvar={j[k]:j[k+1] for j in families for k in range(len(j)-1)}
def diff(f):
    f=S.sympify(f)
    return S.expand(sum(f.diff(t)*nextvar[t] for t in f.free_symbols if t in nextvar))
def D2(f): return diff(diff(f))
def sh(j):return R(1,4)*j+D2(j)
def trace(limit,graph,pivot,op=sh,B=B):
    # Propagate Taylor coefficients in the x direction by the equation.
    # Evaluate a monomial at (y+H,y-H) using H/y as expansion variable.
    co,inc={},{}
    d=graph/y
    powd=[S.Poly(1,y)]
    for _ in range(limit//2):
        p=(powd[-1]*S.Poly(d,y))
        powd.append(S.Poly.from_dict({k:w for k,w in p.terms() if k[0]<=limit},y))
    def evalmon(n,j,r):
        return sum(sum(comb(n-j,k-i)*comb(j,i)*(-1)**i for i in range(k+1))*powd[k].nth(r-n) for k in range((r-n)//2+1))
    for n in range(2,limit+1):
        co[n,0]=S.Integer(0)
        for j in range(2,n+1,2):
            expr=(n-j+2)*(n-j+1)*co[n,j-2]+B*co.get((n-2,j-2),0)
            expr+=sum((-1)**k*(k+1)*op(co.get((n-2-k,j-2),0)) for k in range(n-j+1))
            co[n,j]=S.expand(-S.sympify(expr)/(j*(j-1)))
        inc[n]=S.expand(sum(w*evalmon(m,j,n) for (m,j),w in co.items()))
        d0=sum((-1)**(j//2)*comb(n,j) for j in range(0,n+1,2))
        base=pivot[n] if n in pivot else (-inc[n]/d0 if d0 else S.Integer(0))
        for j in range(0,n+1,2):
            co[n,j]=S.expand(co[n,j]+base*(-1)**(j//2)*comb(n,j))
    return inc,co
H=y**3/2-y**4/48+B*y**5/30
if __name__=="__main__":
    t,cs=trace(10,H+h6*y**6+h7*y**7+h8*y**8+h9*y**9,{2:A,6:L})
    K=h7-2*h6
    rhs=A*(-R(143,51840)+R(2881,15120)*B-R(407,14175)*B**2+R(2,567)*B**3)
    rhs+=D2(A)*(R(1,48)-R(158,945)*B+R(4,567)*B**2)+D2(D2(A))*(R(1,405)+R(2,567)*B)
    rhs+=A*(4*h9+h6/18-(1+4*B)*h7/9)+(2*A*D2(K)+4*diff(A)*diff(K)-4*D2(A)*K)/9-R(128,105)*B*L
    assert t[2]==t[6]==S.expand(t[10]-rhs)==0
    print("T2, T6 and full variable T10 residuals:", t[2],t[6],S.expand(t[10]-rhs))
    assert S.expand(cs[4,0].subs({A:R(1,2),D2(A):0})-(R(1,4)-(B+R(1,4))/24))==0
    r2=1+2*y+2*H+2*y*y+2*H*H
    P=v+v**2+R(11,6)*v**3+R(95,24)*v**4+(B/15+R(1189,120))*v**5
    logR=S.series(S.log(r2)/2,y,0,6).removeO()
    vs=S.series((y-H)/S.sqrt(r2),y,0,6).removeO()
    assert S.expand(logR-P.subs(v,vs)).as_poly(y).rem(S.Poly(y**6,y)).is_zero
    print("Comparison center and P5 radial substitution pass")