# Rational check of the two highest angular orders in RI2

This optional check uses the recurrence of [flow-integer.md](flow-integer.md), equations (RI.2)–(RI.4). Set $Y=D=b^2$ in the code. Complex values are pairs of rational numbers. A dictionary in an angular calculation represents the coefficients of $e^{in\phi}$ for signed frequencies $n$. In the angle shift calculation the same multiplication convolves ordinary radial polynomial coefficients. Only the indicated side entries through shift four are needed for the two highest powers of $x$ as proved in RI2.

The integral of $J=F_8\sin(2\phi)$ equals $\alpha c_0+c_1$, with $\alpha=3\pi/2$, using $e^{in\alpha}=(-i)^n$. Thus the normalized log coefficient is $c_0+(c_1-4T_8)/\alpha$. The recurrence through shift eight has total polynomial degree at most four in $x,Y$, since each factor of either variable costs at least two shifts. Five values of $Y$ suffice. At each value use the fourth finite difference in $x$, then the third after the degree-four coefficients have been checked to be zero. Python 3 with its standard library suffices.

```python
from fractions import Fraction as F
from math import factorial,comb
def C(z):
 if type(z)==tuple:return z
 return (F(z),F(0))
def plus(*p):
 return tuple(sum(C(z)[i] for z in p) for i in range(2))
def times(*p):
 a,b=F(1),F(0)
 for z in p:
  s,t=C(z)
  a,b=a*s-b*t,a*t+b*s
 return (a,b)
I=(0,1)
def addtr(*aa):
 out={}
 for a in aa:
  for n,z in a.items():out[n]=plus(out.get(n,0),z)
 return {n:z for n,z in out.items() if z!=C(0)}
def mul(*aa):
 out={0:C(1)}
 for a in aa:
  if not isinstance(a,dict):a={0:C(a)}
  out=addtr(*[{n+m:times(z,w)} for n,z in out.items() for m,w in a.items()])
 return out
def sn(n):return addtr({n:(F(0),F(-1,2))},{-n:(F(0),F(1,2))})
def cs(n):return addtr({n:F(1,2)},{-n:F(1,2)})
def val(a,k=0):
 v=plus(*[times(z,*([times(n,I)]*k)) for n,z in a.items()])
 assert not v[1],v
 return v[0]
def evalp(Y,x,j4=F(-1,48),p=-6):
 gamma=addtr(sn(1),mul(-1,cs(1)))
 ell=lambda j:2*(Y+x) if j==0 else 2*(-1)**j*(j+1)*x
 ds={2:-F(1,2),3:j4,4:-Y/F(30)}
 P={0:mul(F(1,p),sn(p)),1:{}}
 def source(k):
  return addtr(*[mul(-ell(j),*([gamma]*j),P[k-2-j]) for j in range(k-1)])
 def target(k):
  return -sum(val(P[k-h],d)*mul(*([ds]*d)).get(h,C(0))[0]/factorial(d) for h in range(2,k+1) for d in range(1,1+h//2))
 for k in range(2,7):
  l=abs(p+k)
  ff=source(k)
  assert all(n*n!=l*l for n in ff),(l,ff)
  u={n:times(q,F(1,l*l-n*n)) for n,q in ff.items()}
  t=target(k)-val(u)
  if l%4==2:assert not t,t
  else:u=addtr(u,mul(t,addtr(cs(l),mul({0:0,1:-1,3:1}[l%4],sn(l)))))
  P[k]=u
 J=mul(source(8),sn(2))
 c0=J.get(0,C(0))[0]
 c1=plus(*[times(q,plus(times(*([times(-1,I)]*(n%4))),-1),I,F(-1,n)) for n,q in J.items() if n])[0]
 return c0,c1-4*target(8)

# Each scalar output is polynomial in x and Y=b^2, of total degree at most four.
for Y in range(5):
 tab=[evalp(Y,x) for x in range(5)]
 for k,want in [(4,(0,0)),(3,(F(-1,48),0))]:
  got=tuple(sum((-1)**(k-i)*comb(k,i)*tab[i][j]
            for i in range(k+1))/factorial(k) for j in range(2))
  assert got==want,(Y,k,got)
print("RI angular coefficient verified")
```
