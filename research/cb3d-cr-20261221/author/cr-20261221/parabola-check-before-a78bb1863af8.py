from sympy import I,S,symbols,conjugate,expand,im,re,factor,cancel,together,Poly,binomial
j,n,N,A,B,V0,V1,V2,V3,V4=symbols('j n N A B V0 V1 V2 V3 V4',real=True)
V={}
for k,b in enumerate([V0,V1,V2,V3]):
 for p in range(k+1):V[k-p,p]=b*binomial(k,p)*(1+(-I)**(k-p)*I**p)/2**k
a,c,d,h,L=symbols('a c d h L',real=True)
coef={(0,0):1}
for k in range(1,6):
 for t in range(1,k):
  v=0
  for (l,m),val in V.items():v+=val*coef.get((k-l-m-2,t-m-1),0)
  if v!=0:coef[k,t]=cancel(-v/(4*t*(j+k-t)))
 y=cancel(sum(im(a) for (l,t),a in coef.items() if l==k))
 if k==3:y+=a*j
 if k==5:y+=(c+a*p2)*j
 if k%4:coef[k,0]=y*([0,1,0,-1][k%4]-I)
 elif k<8:assert y==0
 pk=factor(sum(re(a)*(j+k-2*t) for (l,t),a in coef.items() if l==k)/j)
 print(k,pk)
 if k==2:p2=pk
 if k==3:p3=pk
 if k==5:p5=pk
import sympy as sy
t=sy.symbols('t',integer=True)
n=N/2
d2=V0/(2*(N-1))
d3=V1/(4*(N-1))
d5=factor((V3*sy.summation(2*t*(2*t-1)*(2*t-2),(t,0,n-1))+V0*V1*n*(n-1)*(n-2))/(N*(N-1)*(N-2)*(N-3)*(N-4)))

print(d5)
z=factor(a*(p5+d2*p3+d3*p2+d5)+c*(p3+d3)+d*(p2+d2)+h)

for case in (0,1):
 # case zero means omit the trace at k=3,5 when L>=8
 p3n=p3 if case else p3.subs(a,0)
 p5n=p5 if case else p5.subs({a:0,c:0})
 z=a*(p5n+d2*p3n+d3*p2+d5)+c*(p3n+d3)+d*(p2+d2)+h
 D=(j+3)*(j+L+1)
 W=D*(D-2*L-4)
 right=(h+2*case*a*c)*W-((L+2)*(V1*c+2*V0*(d+4*case*a**2))/4+L*a*V3/8)*D+L*(L-2)*a*(V3+V0*V1)/8
 err=W*z.subs(N,j+L+4)-right
 if case:err=err.subs(L,4)
 assert cancel(err)==0
 print('CP9 verified', 'L=4' if case else 'L>=8')

