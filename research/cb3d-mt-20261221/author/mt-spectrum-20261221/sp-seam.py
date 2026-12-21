import sympy as S
y,z,w,U,V,W,d,e,s=S.symbols("y z w U V W d e s")
# h=(U rho/R +V(rho/R)^2 +W x rho /R^2)
class P(list):
 def __init__(self,t):super().__init__((list(t)+[0]*6)[:6] if isinstance(t,list) else [S.sympify(t),0,0,0,0,0])
 def __add__(self,b):b=P(b);return P([x+y for x,y in zip(self,b)])
 def __neg__(self):return P([-x for x in self])
 def __sub__(self,b):return self+-P(b)
 def __mul__(self,b):b=P(b);return P([sum(self[j]*b[i-j] for j in range(i+1)) for i in range(6)])
 def __pow__(self,k):return P(1) if k==0 else self*self**(k-1)
 __rmul__=__mul__
 __radd__=__add__
D=P([0,*S.symbols("a b c d")])
T=P([0,1])
C=P(1)-D**2*S.Rational(1,2)+D**4*S.Rational(1,24)
L=D-D**3*S.Rational(1,6)
rho=1+T*(C-L)
x=T*(C+L)
R2=2*T*(C-L)+2*T**2
ri=sum(R2**j*S.binomial(-S.Rational(1,2),j) for j in range(6))
logr=sum(R2**j*S.Rational((-1)**(j-1),2*j) for j in range(1,6))
h=U*rho*ri+V*(rho*ri)**2+W*rho*x*ri**2
F=logr-x*ri-h*(x*ri)**2
coeff={}
for j in range(2,6):
 p=S.expand(F[j]).subs(coeff)
 coeff[D[j-1]]=S.factor(p.subs(D[j-1],0)/2)
a,b,c,d=coeff.values()
H=S.factor(-4*a**2+4*a-2*b-1)
K=S.factor(-a**2-b/2)
at=S.diff(a,U)*z/8+S.diff(a,V)*(z**2-y**2)/8
asub={U:(y+z)/8,V:y*z/8,W:y/8}
J0=S.factor(-a**4/6+a*c+d/2)
J=S.expand(J0.subs(asub)-at**2/2)
H=H.subs(asub)
K=K.subs(asub)
Hs=S.diff(H,y)*z-S.diff(H,z)*y
delta=S.expand(16*J*H-Hs**2)

def check():
 from math import comb
 u=S.Symbol("u")
 for m in (2,6):
  D=-(H**2+256*H*K+(m+1)*(m+3)*delta)
  for p in [H-S.Rational(1,100),-K,D]:
   for sign in [1,-1]:
    P=S.Poly(S.cancel(p.subs({y:2*u/(1+u*u),z:sign*(1-u*u)/(1+u*u)})).as_numer_denom()[0],u)
    assert P.eval(0)*p.subs({y:0,z:sign})>0
    n=P.degree()
    for j in range(-16,16):
     C=P.compose(S.Poly((u+j)/16,u))
     B=[sum(C.nth(k)*comb(i,k)/comb(n,k) for k in range(i+1)) for i in range(n+1)]
     assert min(B)>0,(m,sign,j,min(B))
    print("certified",m,n,sign)
if __name__=="__main__":check()
