import sympy as sp
I=sp.I
h=sp.symbols('A B C D E F G H J',real=True)
x=sp.symbols("y",real=True)
def tprod(a,b,n):
 return {m:sum((a.get(j,0)*b.get(m-j,0) for j in a if m-j in b),sp.Integer(0)).expand() for m in range(1,n+1)}
def val(a,n):
 if n<3:return 0
 u=tprod(a,a,n)
 r=0
 for j in range(3,n+1):
  u=tprod(u,a,n)
  r+=h[j-3]*u[n]
 return sp.expand(r)
print("sympy",sp.__version__)
for sig in (1,-1):
 # u-H(s) = i sig (a-s)
 u={1:I}
 s={1:-sig}
 for n in range(2,11):
  z=sp.expand(val(s,n)+I*sig*val(u,n))
  u[n]=sp.simplify(sp.re(z))
  s[n]=sp.simplify(sig*sp.im(z))
  print(sig,n,u[n],s[n])
 assert all(sp.expand(u[j]-sp.I*sig*(val(u,j)-s[j])-val(s,j))==0 for j in range(2,11))
 print("rechecked through order 10 at sign",sig)
