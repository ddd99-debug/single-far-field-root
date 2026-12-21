"""Finite polar recursions for the degree-six input. Uses exact formal differential operators."""
import sympy as sy
from math import factorial
from functools import lru_cache
I=sy.I
B=sy.Symbol('B',real=True)
x,h5,h6,h8=sy.symbols('x h5 h6 h8',commutative=False)
J=sy.Symbol('J',commutative=False)
a={2:-sy.S.Half,3:-sy.Rational(1,48),4:-B/30,5:h5,6:h6,8:h8}
def harmonic(n,kind='s'):
 if n==0:return {0:1} if kind=='c' else {}
 return {n:sy.S.Half,-n:sy.S.Half} if kind=='c' else {n:-I/2,-n:I/2}
def add(*fs):
 h={}
 for f in fs:
  for n,c in f.items():h[n]=h.get(n,0)+c
 return {k:v for k,w in h.items() if (v:=sy.expand(w))!=0}
def left(t,f):return {n:t*c for n,c in f.items()}
def mult(f,g):return add(*({i+j:c*d for j,d in g.items()} for i,c in f.items()))
G=[{0:sy.S.One}]
for j in range(8):G.append(mult(G[-1],add(harmonic(1),left(-1,harmonic(1,'c')))))
def sinmode(f,n):return sy.expand(I*(f.get(n,0)-f.get(-n,0)))
def cosmode(f,n):return sy.expand(f.get(n,0)+f.get(-n,0))
def at(f,k=0):return sy.expand(sum(c*(I*n)**k for n,c in f.items()))
@lru_cache(None)
def power(m,k):
 if m==0:return int(k==0)
 if k<2*m:return 0
 return sy.expand(sum(c*power(m-1,k-l) for l,c in a.items()))
def angle(f,k,der=0):
 return sy.expand(sum(power(m,k)*at(f,m+der)/factorial(m) for m in range(1+k//2)))
def cone(p,more=False):
 P={0:harmonic(abs(p)),1:{}}
 for k in (2,3,4,5,6,8):
  F=add(left(-2*B,P[k-2]),*(left(-2*(-1)**j*(j+1)*x,mult(G[j],P[k-2-j])) for j in range(k-1)))
  T=sy.expand(-sum(angle(f,k-i) for i,f in P.items()))
  l=abs(p+k)
  if k==8 and p<0:return P,F,T
  V={n:c/(l*l-n*n) for n,c in F.items() if abs(n)!=l}
  assert not any(abs(n)==l for n in F), (p,k)
  R=sy.expand(T-at(V))
  if k==8:return R
  if l%4==2:assert R==0,(p,k,R)
  else:V=add(V,left(R,add(harmonic(l,'c'),left(int(sy.tan(3*sy.pi*l/4)),harmonic(l)))))
  P[k]=V
  if p==2 and k==4:
   if not more:return P
   P[4]=add(P[4],left(J,harmonic(6)))
  if p==2 and k==6: P[7]={}
def int0(f,m):
 return sy.expand(sum(c*((I**(n*m)-1)/(I*n) if n!=0 else m*sy.pi/2) for n,c in f.items()))
def ret(p):
 P,F,T=cone(p)
 G0=mult(harmonic(2),F)
 obs=sy.expand((int0(G0,1)-int0(G0,3)/3)/2-4*T/3)
 return P,obs
if __name__=='__main__':
 W,D=ret(-6)
 print("D6",D)
 Z=cone(2)
 print("C",sy.expand(sum(angle(f,4-i,1) for i,f in Z.items())/2))
 for n,p in (("W",W),("Z",Z)):
  for j in (0,2,4):
   for k in set(map(abs,p[j])):
    print(n,j,k,'s',sinmode(p[j],k),'c',cosmode(p[j],k)/(1+(k==0)))
