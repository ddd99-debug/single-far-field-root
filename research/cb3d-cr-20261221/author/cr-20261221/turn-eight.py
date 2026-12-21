from sympy import I,S,symbols,conjugate,expand,im,re,factor,cancel,together,Poly
j,A,B,c,d,e,f,h=symbols('j A B c d e f h',real=True)
z={1:S.One,2:(1-I)/4,4:(1+I)*c,6:(1-I)*d,7:I*e,8:(1+I)*f}
L=(1-I)/2
def plus(P,Q):
 Z=P.copy()
 for k,v in Q.items():Z[k]=Z.get(k,0)+v
 return Z
def mul(P,Q):
 Z={}
 for (i,jj),v in P.items():
  for (s,t),w in Q.items():
   k=(i+s,jj+t)
   if sum(k)<=6:Z[k]=Z.get(k,0)+v*w
 return {k:expand(v) for k,v in Z.items()}
w=plus({(i,0):L*v for i,v in z.items()},{(0,i):conjugate(L*v) for i,v in z.items()})
p={(0,0):1}
inv={(0,0):A+B}
for k in range(1,7):
 p=mul(p,w)
 inv=plus(inv,{q:(-1)**k*(k+1)*A*v for q,v in p.items()})
dz=mul({(i-1,0):i*v for i,v in z.items()},{(0,i-1):i*conjugate(v) for i,v in z.items()})
V=mul(dz,inv)
print('quad',V[2,0],V[0,2])
coef={(0,0):1}
for k in range(1,9):
 for t in range(1,k):
  v=0
  for (l,m),a in V.items():v+=a*coef.get((k-l-m-2,t-m-1),0)
  if v!=0:coef[k,t]=cancel(-v/(2*t*(j+k-t)))
 y=cancel(sum(im(a) for (l,t),a in coef.items() if l==k))
 print('step',k,'terms',len(str(y)),flush=True)
 if k%4:coef[k,0]=y*([0,1,0,-1][k%4]-I)
 elif k<8:assert y==0
 else:
  r=factor((y+j*h)/j)
  print(r,flush=True)
  for kk,v in Poly(cancel(r).as_numer_denom()[0],A,B).terms():print(kk,factor(v),flush=True)
