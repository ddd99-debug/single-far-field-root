"""Exact symbolic-n local jet audit of the real angular recurrence.

Concrete question: what denominators and large-n degrees occur in the full
second raw row with generic small rational longitudinal jets, after retaining
the forced z and W5?  This is evidence, not a proof for all geometries.
"""
import json, time
from pathlib import Path
from sympy import QQ, factor
from sympy.polys.fields import field

RF, n = field('n', QQ)
ORDER=8

def rf(x):
    return RF(x)

class Jet:
    def __init__(self, a=0):
        if isinstance(a, Jet): self.a=a.a[:]
        elif isinstance(a, (list,tuple)): self.a=[rf(x) for x in a[:ORDER+1]]+[rf(0)]*max(0,ORDER+1-len(a))
        else: self.a=[rf(a)]+[rf(0)]*ORDER
    def __add__(self,b):
        b=Jet(b); return Jet([a+c for a,c in zip(self.a,b.a)])
    __radd__=__add__
    def __neg__(self): return Jet([-x for x in self.a])
    def __sub__(self,b): return self+-Jet(b)
    def __rsub__(self,b): return Jet(b)+-self
    def __mul__(self,b):
        b=Jet(b); return Jet([sum((self.a[i]*b.a[j-i] for i in range(j+1)),rf(0)) for j in range(ORDER+1)])
    __rmul__=__mul__
    def inv(self):
        out=[1/self.a[0]]
        for j in range(1,ORDER+1): out.append(-sum((self.a[i]*out[j-i] for i in range(1,j+1)),rf(0))/self.a[0])
        return Jet(out)
    def __truediv__(self,b): return self*Jet(b).inv()
    def __rtruediv__(self,b): return Jet(b)*self.inv()
    def __pow__(self,e):
        if e<0:return self.inv()**(-e)
        out=Jet(1)
        for _ in range(e):out=out*self
        return out
    def der(self): return Jet([(j+1)*self.a[j+1] for j in range(ORDER)])

def pairzero():return (Jet(),Jet())
def add(A,B):
    out={q:(Jet(c),Jet(s)) for q,(c,s) in A.items()}
    for q,(c,s) in B.items():
        a,b=out.get(q,pairzero());out[q]=(a+c,b+s)
    return out
def sc(A,v):return {q:(c*v,s*v) for q,(c,s) in A.items()}
def mul(A,u,v):
    out={}
    for q,(c,s) in A.items():
        out=add(out,{q+1:((u*c-v*s)/2,(v*c+u*s)/2),q-1:((u*c+v*s)/2,(-v*c+u*s)/2)})
    return out
def mpow(A,u,v,p):
    for _ in range(p):A=mul(A,u,v)
    return A

# Sparse rational jets keep the audit within the default compute tier.
tau=Jet([2,1,-1,1]); x=Jet([1,2,1]); y=Jet([-1,1,-2])
walls={1:{2:Jet([1,1]),3:Jet([2,-1]),4:Jet([-1,2]),5:Jet([1,1]),6:Jet([2,-1]),7:Jet([3,1])},
       2:{2:Jet([-1,2]),3:Jet([1,1]),4:Jet([2,-1]),5:Jet([-2,1]),6:Jet([1,2]),7:Jet([-1,1])}}
delta=walls[1][3]+walls[2][3]; u=delta/tau
ell=-tau.der()/(2*tau)-u*(n+1)
xi1=x.der()-tau*y;xi2=y.der()+tau*x
eta1=xi1.der()-tau*xi2;eta2=xi2.der()+tau*xi1
Kc=x*x+y*y;k2=rf(5)
def T(A):
    return {q:(c.der()+ell*c-tau*s*(n+q),s.der()+ell*s+tau*c*(n+q)) for q,(c,s) in A.items()}
def Q(A,a):
    out=sc(mpow(T(T(A)),x,y,a),a+1)
    if a>=1:
        out=add(out,sc(mpow(mul(T(A),xi1,xi2),x,y,a-1),a*(a+1)))
        out=add(out,sc(mpow(mul(A,eta1,eta2),x,y,a-1),rf(a*(a+1))/4))
    out=add(out,sc(mpow(A,x,y,a),Kc*rf(a+1)/4))
    if a>=2:out=add(out,sc(mpow(mul(mul(A,xi1,xi2),xi1,xi2),x,y,a-2),rf(5*a*(a-1)*(a+1))/24))
    if a==0:out=add(out,sc(A,k2))
    return out
def sn(j):return (0,1,0,-1)[j%4]
def cs(j):return (1,0,-1,0)[j%4]
def binom(a,h):
    out=rf(1)
    for t in range(h):out=out*(a-t)/(t+1)
    return out
def djqh(j,q,h):
    return sum(((-1)**(h-v)*binom(n+rf(j+q)/2,v)*binom(rf(j-q)/2,h-v) for v in range(h+1)),rf(0))
def wall_power(i,m,h):
    if h==0:return Jet(int(m==0))
    if m<h:return Jet()
    return sum((walls[i][a+1]*wall_power(i,m-a,h-1) for a in range(1,m-h+2)),Jet())
WC={(i,m,h):wall_power(i,m,h) for i in (1,2) for m in range(1,7) for h in range(1,m+1)}
def U(V,k,i,omit5=False):
    out=Jet()
    for j in range(k):
        if omit5 and j==5:continue
        for q,(c,s) in V[j].items():
            for h in range(1,k-j+1):
                angle=h if i==1 else q+h
                out=out+WC[i,k-j,h]*djqh(j,q,h)*(cs(angle)*c+sn(angle)*s)
    return out
def source(V,j):
    out={}
    for a in range(j-1):out=add(out,sc(Q(V[j-2-a],a),-1))
    return out
def extend(V,j,z=None):
    G=source(V,j) if j>=2 else {}
    P={q:(c/((j-q)*(2*n+j+q)),s/((j-q)*(2*n+j+q))) for q,(c,s) in G.items()}
    c=-U(V,j,1)-sum((v[0] for v in P.values()),Jet())
    s= -sn(j)*(U(V,j,2)+sum((sn(q)*v[1] for q,v in P.items()),Jet())) if j%2 else (z or Jet())
    P[j]=(c,s);return P
def proj(G,k):
    # projection divided by n+k, for even k=4 or 6
    out=Jet()
    for q,(c,s) in G.items():
        if ((k-q)//2)%2:
            out=out+c*rf(2)/((k-q)*(2*n+k+q))
    return out

def run_local_probe():
    started=time.time(); V=[{0:(Jet(),Jet(1))}]
    for j in (1,2,3):V.append(extend(V,j))
    F=(U(V,4,1)-U(V,4,2)+proj(source(V,4),4))/n
    print('first row computed',time.time()-started,flush=True)
    # Independent rational initial primitive data (local probe, no periodic claim).
    z0= -n*(n+3)/(n+2)*rf(2)-n*n*(n+3)/(n+2)*rf(3)-2*n/((n+1)*(n+2))*rf(-1)-n/(n+2)*rf(4)
    z=[z0];force=-F/tau*(n*(n+3)/(n+2))
    for j in range(ORDER):z.append((force.a[j]-2*sum((u.a[i]*z[j-i] for i in range(j+1)),rf(0)))/(j+1))
    V=V[:2];V.append(extend(V,2,Jet(z)));V.append(extend(V,3));V.append(extend(V,4))
    compat=U(V,4,2)+sum((cs(q)*c for q,(c,s) in V[4].items()),Jet())
    print('forced compatibility constants',str(compat.a[0]),str(compat.a[1]),flush=True)
    G5=source(V,5); U15=U(V,5,1);U25=U(V,5,2)
    get=lambda q,i:G5.get(q,pairzero())[i]
    der1=-(n+5)*U25-get(-3,1)/(2*(n+1))+get(-1,1)/6-get(1,1)/(2*(n+3))+get(3,1)/2
    der2=(n+5)*U15+get(-3,0)/(2*(n+1))+get(-1,0)/6+get(1,0)/(2*(n+3))+get(3,0)/2
    E=U(V,6,1,True)+U(V,6,2,True)+walls[1][2]*der1+walls[2][2]*der2+proj(source(V,6),6)
    r=E.a[0]/n
    out={'scope':'Exact symbolic-n rational local jet evidence only; not periodic geometry, not a proof',
         'seconds':time.time()-started,'first_forced_compatibility':[str(compat.a[0]),str(compat.a[1])],
         'normalized_row_numerator_degree':r.numer.degree(),'normalized_row_denominator_degree':r.denom.degree(),
         'normalized_row_denominator':str(factor(r.denom.as_expr())),
         'normalized_row':str(r.as_expr()),
         'first_row_denominator':str(factor(F.a[0].denom.as_expr()))}
    path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2),flush=True)

if __name__=='__main__':run_local_probe()
