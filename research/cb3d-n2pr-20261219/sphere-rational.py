"""Recompute the finite inequalities in sphere Lemma S3 using rational intervals."""
from fractions import Fraction as Q
from math import factorial as fac
if not __debug__: raise RuntimeError("run without -O")
class Box:
    def __init__(self,a,b=None):
        self.l=Q(a)
        self.u=Q(b) if b is not None else self.l
        assert self.l<=self.u
    def __add__(self,other):
        z=box(other)
        return Box(self.l+z.l,self.u+z.u)
    __radd__=__add__
    def __neg__(self):return Box(-self.u,-self.l)
    def __sub__(self,other):return self+(-other)
    def __rsub__(self,other):return -self+other
    def __mul__(self,other):
        z=box(other)
        p=[i*j for i in (self.l,self.u) for j in (z.l,z.u)]
        return Box(min(p),max(p))
    __rmul__=__mul__
    def inv(self):
        assert self.l*self.u>0
        return Box(1/self.u,1/self.l)
    def __truediv__(self,x):return self*box(x).inv()
    def __rtruediv__(self,x):return self.inv()*x
    def inside(self,a,b):return Q(a)<self.l and self.u<Q(b)
def box(x):return x if isinstance(x,Box) else Box(x)
def root(n,j):
    e=Q(6*5**49,fac(49))
    assert e<Q(1,10**26)
    t=Box(n,n+1)/10**15
    for x,sgn in [(t.l,1),(t.u,-1)]:
        def poly(m):return sum((-1)**(i//2)*x**i/fac(i) for i in range(m,49,2))
        assert x<5 and sgn*(poly(1)-j*x*poly(0))>Q(1,10**16)>e
    return t
def b(l):return Q(l*l,4*l*l-1)
def test(label,x,j,d1,d2,limit,v1,v2):
    J=[Box(j),(j-1)/x]
    Y=[-1/x,-1/(x*x)-j]
    A=2*x*x/(1+j*x*x)
    for l in range(1,10):
        for Z in (J,Y):Z.append((2*l+1)/x*Z[l]-Z[l-1])
    v=x*Y[9]/Y[10]
    assert v.inside(v1,v2)
    U,V,w,M=0,1,0,0
    for l in range(2*j,10):
        D=A*(J[l+1]-l*J[l]/x)*Y[l]
        W=A*J[l]*J[l]
        M=M+D*D+(b(l)+b(l+1))*W*W
        U,V,w=V,D*V-b(l)*W*w*U,W
    assert V.inside(d1,d2)
    assert M.u<limit and w.u<Q(1,100) and (A*J[10]*J[10]).u<Q(1,1000)
    d=9-2*j
    assert Q(24,d)**d < 90**2
    print(label, "PASS  det in",d1,d2,"M <",limit,"W9 < .01 W10 < .001  v10 in",v1,v2)
pi=root(3141592653589793,0)
xs=root(4493409457909064,1)
test("pi",pi,0,"-1.29","-1.27",15,".53",".54")
test("2pi",2*pi,0,".40",".42",22,"2.45","2.47")
test("x_star",xs,1,"-1.03","-1.01",12,"1.14","1.15")
print("Finite inequalities checked. See the manuscript for tail and operator arguments.")
