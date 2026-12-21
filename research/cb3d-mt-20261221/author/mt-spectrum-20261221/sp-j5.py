"""Rigorous two-sphere trial. Python 3, python-flint 0.7.1 arb/acb."""
from flint import arb as A, acb as C, acb_mat as Mat, ctx
from math import comb, factorial as fac
ctx.prec=1100
c=A(21)
I=C(0,1)
N,M=66,106
def sh(t,n):
 f=[(I*t).exp()/(I*t)]
 if n>1:f.append((1/t-I)*f[0])
 for j in range(1,n-1):f.append((2*j+1)/t*f[j]-f[j-1])
 return f
def radius():
 lo=A(9355)/1000
 hi=A(9356)/1000
 assert sh(lo,6)[5].real>0 and sh(hi,6)[5].real<0
 for k in range(850):
  mid=(lo+hi)/2
  v=sh(mid,6)[5].real
  if v>0:lo=mid
  else:
   assert v<0
   hi=mid
 return lo.union(hi)
a=radius()
print("radius",a.str(24))
def norm(l,m):return A((2*l+1)*fac(l-m))/fac(l+m)
def derivative(l,m):
 # unnormalized d^m P_l polynomial, entries powers 0 through l-m
 return [A(0) if (l-m-j)%2 else A((-1)**((l-m-j)//2)*fac(l+m+j))/(2**l*fac((l-m-j)//2)*fac((l+m+j)//2)*fac(j)) for j in range(l-m+1)]
def moment(B,limit):
 h=sh(c,limit)
 for j in range(limit):
  # int t^j P_q(t) dt/2
  t=1/(A(j+1) if j%2==0 else A(j+2))
  v=C(0)
  for q in range(j%2,j+1,2):
   v+=(2*q+1)*[1,-I,-1,I][q%4]*h[q]*t
   t*=A(j-q)/(j+q+3)
  B.append(v)
def HScol(n):
 r0=c-a;r1=c+a
 num=(r1/r0).log()
 den=A(1)/a**2
 t=A(1)
 for j in range(1,n+1):
  t*=A((2*j-1)*(n*(n+1)-j*(j-1)))/(2*j)
  num+=t*(1/r0**(2*j)-1/r1**(2*j))/(2*j)
  den+=t/a**(2*j+2)
 return (2*n+1)*num/(2*a*c*den)
def tail(a,r,n):
 w=(a/r)**2
 return (2*r*r/n).exp()*w**(n+1)*((2*n+1)/(1-w)+2*w/(1-w)**2)
def run():
 H=sh(a,M)
 J=[u.real for u in H]
 pl2=1-sum((2*l+1)*y*y for l,y in enumerate(J[:N]))
 hs2=sum(HScol(n) for n in range(N))
 hm2=hn2=hs2
 res2=norm2=A(0)

 B=[]
 moment(B,N+M-1)
 ans=[]
 for m in range(N):
  count=2 if m else 1
  W=[norm(l,m).sqrt() for l in range(m,M)]
  D=Mat([derivative(l,m)+[0]*(M-1-l) for l in range(m,M)])
  F=Mat([[sum((-1)**t*comb(m,t)*B[j+k+2*t] for t in range(m+1)) for k in range(N-m)] for j in range(M-m)])
  L=Mat([derivative(l,m)+[0]*(N-1-l) for l in range(m,N)])
  T=D*F*L.transpose()
  for l in range(m,M):
   for n in range(m,N):
    T[l-m,n-m]*=(-1)**m*[1,I,-1,-I][(l+n)%4]*J[l]/H[n]*W[l-m]*W[n-m]
  U=Mat(N-m,N-m)
  for l in range(N-m):
   for n in range(N-m):U[l,n]=T[l,n]+(l==n)
  for l in range(M-m):
   z=count*sum(abs(T[l,n])**2 for n in range(N-m))
   hm2-=z
   if l<N-m:hn2-=z
  inv=U.inv()
  frob2=sum(abs(v)**2 for v in inv.entries())
  assert frob2<100
  # plane harmonic order m, no Condon-Shortley sign
  p=Mat([[[1,I,-1,-I][l%4]*J[l]*W[l-m]*derivative(l,m)[0]] for l in range(m,M)])
  f=-inv*Mat([[p[l,0]] for l in range(N-m)])
  norm2+=count*sum(abs(x)**2 for x in f.entries())
  resid=T*f+p
  for l in range(N-m):resid[l,0]+=f[l,0]
  res2+=count*sum(abs(x)**2 for x in resid.entries())
  ans.append([v for v in f.entries()])

 assert pl2<A('1e-96') and hn2<A('2e-13') and hm2<A('1.6e-23')
 assert res2<A('4e-30') and norm2<A('1.21') and tail(a,c-a,N)<A('5e-9')
 print("inverse block squared Frobenius <100 for every m")
 print("tail",tail(a,c-a,N).str(15))
 for key,val in [("pl2",pl2),("hs2",hs2),("hn2",hn2),("hm2",hm2),("res2",res2),("norm2",norm2)]:print(key,val.str(20))
 return ans
def value(ans,x,z):
 r=(x*x+z*z+(c/2)**2).sqrt()
 h0=sh(a,N)
 hr=sh(r,N)
 y=c/(2*r)
 out=(I*z).exp()
 q=A(1)
 phase=C(1)
 for m in range(N):
  if m:
   q*=A(2*m-1)/r
   phase*=z+I*x
  # v=P_l^(m)(y) / r^m, basis without phase
  v=q;prev=A(0)
  t=(1 if m==0 else 2)*phase.real
  for l in range(m,N):
   out+=2*t*norm(l,m).sqrt()*v*hr[l]/h0[l]*ans[m][l-m]
   prev,v=v,((2*l+1)*y*v-(l+m)*prev)/(l+1-m)
 return out
def check(ans):
 x=A('10.602196300321395388')
 z=A('-10.389948565790080057')
 dt=A('1e-14')
 u=value(ans,x,z)
 X=(value(ans,x+dt,z)-u)/dt
 Z=(value(ans,x,z+dt)-u)/dt
 print("u",u.str(18));print("X",X.str(14));print("Z",Z.str(14))
 print("ratio",(abs(X.real*Z.imag-X.imag*Z.real)/(abs(X)**2+abs(Z)**2).sqrt()).str(14))
 assert abs(u)<A('1e-13')
 nu=((-I*z).exp()*(Z-X)).real/A(2).sqrt()
 print("projected tangent",nu.str(16))
 assert abs(nu)>A('.02')
 zproj=(-I*z).exp()*Z
 print("projected z derivative",zproj.str(16))
 assert zproj.real<A('-.0094') and zproj.imag>A('1.404')
 assert abs(X)+abs(Z)<3
 assert abs(X.real*Z.imag-X.imag*Z.real)>A('.029')*(abs(X)**2+abs(Z)**2).sqrt()
 sq=(sum((2*j+1)*abs(w/h)**2 for j,(w,h) in enumerate(zip(sh(A(16),N),sh(a,N))))+tail(a,A(16),N))
 assert sq<36
 print('evalnorm2',sq.str(14))
 assert all(abs(v.real)>A('1e-5') for l,v in enumerate(sh(a,10)) if l!=5)
 print('j_l(a) nonzero, 0<=l<=9 except 5')

if __name__=='__main__':
 assert __debug__
 ans=run();check(ans)
