"""Private independent rational attack on the signed-source reindexing/bounds.
No native module is imported, no physical or interval solver is executed.
"""
from fractions import Fraction as F
from math import factorial,comb
from pathlib import Path
import json,hashlib
def trim(p):
 while len(p)>1 and not p[-1]:p.pop()
 return p
def add(a,b):
 c=[F(0)]*max(len(a),len(b))
 for j,v in enumerate(a):c[j]+=v
 for j,v in enumerate(b):c[j]+=v
 return trim(c)
def sc(a,b):return trim([b*v for v in a])
def mul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for j,v in enumerate(a):
  for k,w in enumerate(b):c[j+k]+=v*w
 return trim(c)
def der(p,d=1):
 for _ in range(d):p=[F(0)] if len(p)==1 else [j*p[j] for j in range(1,len(p))]
 return trim(p)
def at(p,j):return p[j] if 0<=j<len(p) else F(0)
def basis(n):
 p=[[F(1)],[F(0),F(1)]]
 for l in range(1,n):p.append(sc(add(sc([F(0)]+p[l],2*l+1),sc(p[l-1],-l)),F(1,l+1)))
 return p
def combine(v,ps,d=0):
 out=[F(0)]
 for l,z in enumerate(v):out=add(out,sc(der(ps[l],d),z))
 return out
def diagonal(p,ss,qs):
 p=list(p);out=[F(0)];derivatives=[der(z) for z in ss]
 for n in range(len(p)-1,-1,-1):
  c=p[n]/derivatives[n+1][n]
  for k,z in enumerate(derivatives[n+1]):p[k]-=c*z
  out=add(out,sc(derivatives[n+1],c*qs[n+1]))
 assert not any(p);return out
def dd(n,j,qs):
 ns=list(range(n+1,n+2*j+2,2));xs=[l*(l+1) for l in ns];v=F(0)
 for h,l in enumerate(ns):
  d=1
  for k,x in enumerate(xs):
   if k!=h:d*=xs[h]-x
  v+=qs[l]/d
 return v
def wall(N,offset,ps,ss,A):
 seq=[[F((l+offset)**p-2*l,1+(l+offset)%7) for l in range(N+1)] for p in (1,2,3,4)]
 seq[0][:2]=seq[1][:2]=[F(0),F(0)]
 U,V,D,T=seq;Er=[F(0)];Ei=[F(0)];Br=[F(0)];Bi=[F(0)]
 phases=[(1,0),(0,-1),(-1,0),(0,1)]
 for l in range(N+1):
  pr,pi=phases[l%4];xr=pr*U[l]-pi*V[l];xi=pr*V[l]+pi*U[l]
  br=pr*D[l]-pi*T[l];bi=pr*T[l]+pi*D[l]
  Er=add(Er,sc(der(ps[l],2),xr));Ei=add(Ei,sc(der(ps[l],2),xi))
  Br=add(Br,sc(ps[l],br));Bi=add(Bi,sc(ps[l],bi))
 # Direct original-variable Im(conj(E) B), then rotate t=iw and evenize.
 original=sc(add(mul(Er,Bi),sc(mul(Ei,Br),-1)),F(2)/A)
 direct=[((-1)**(j//2))*v if j%2==0 else F(0) for j,v in enumerate(original)]
 angular=[combine(z,ss) for z in seq]
 return trim(direct),angular
def J(w,m,q):
 u,v,d,t=w
 return m*(m-1)*at(v,m)*at(d,q)-(q+2)*(q+1)*at(u,q+2)*at(t,m-2)
identity_rows=[];dd_bounds=0;nonzero_overflow=0
for N in (4,8,12):
 ps=basis(2*N+4);ss=[[abs(v) for v in p] for p in ps];Aa=F(-2,3);Ab=F(5,7)
 ca,wa=wall(N,3,ps,ss,Aa);cb,wb=wall(N,8,ps,ss,Ab)
 for alpha in (F(1,3),F(2,3),F(4,5)):
  qs={l:F((l%5)-2,7)*alpha**(l+1) for l in range(1,len(ps))};M=F(2,7)
  actual=add(cb,sc(diagonal(ca,ss,qs),-1))
  maxk=max(len(ca),len(cb))-1
  for n in range(0,maxk+1,2):
   central=overflow=F(0)
   for m in range(2,N+3):
    amp=J(wb,m,n+2-m)/Ab if m<=n+2 else F(0)
    # Determine admissible radial indices by the original q>=0 condition.
    for j in range((maxk-n)//2+1):
     q=n+2*j+2-m
     if q<0:continue
     delta=dd(n,j,qs)
     amp-=F(factorial(n+2*j),factorial(n))*delta*J(wa,m,q)/Aa
     assert abs(delta)<=M*alpha**(n+2)*(1+alpha**2)**j/F((4*n+10)**j*factorial(j));dd_bounds+=1
    if m<=n+2:central+=2*((-1)**m)*amp
    else:overflow+=2*((-1)**m)*amp
   assert central+overflow==at(actual,n)
   nonzero_overflow+=int(overflow!=0)
   identity_rows.append({'N':N,'alpha':str(alpha),'degree':n,'central':str(central),'overflow':str(overflow),'direct':str(at(actual,n))})
# Exact factorial-shift ratio in (28), not merely a fitted asymptotic bound.
shift_checks=0
for k in range(101):
 for m in range(2,k+3):
  q=k+2-m;den=F(comb(k+2,m),factorial(m)**2)
  first=F(factorial(k)*m*(m-1),factorial(m)**3*factorial(q))
  second=F(factorial(k)*(q+2)*(q+1),factorial(q+2)*factorial(m-2)**3)
  exact=(first+second)/den;z=m*(m-1)
  assert exact==F(z+z**3,(k+1)*(k+2))
  assert exact<=1+((k+1)*(k+2))**2<=5*9**k;shift_checks+=1
radial_ratios=0
for n in (4,6,8,16,32,64,128):
 for m in range(2,n//2+1):
  q=n+2-m
  for j in (0,1,2,3,5,10,20,50,100):
   z=F(factorial(n+2*j)*factorial(q),factorial(n)*factorial(q+2*j))
   assert z<=F(n,q)**(2*j)<=4**j;radial_ratios+=1
# Rational expansion at x=1/m, q=infinity, from (30)-(32).
series_checks=[]
for a,b,Aa,Ab in ((F(4),F(7),F(-1,3),F(1,5)),(F(9,2),F(31,4),F(-2,9),F(4,31))):
 c=a*a/(b*b);beta=b*b/a;den=[F(4),F(-8),F(3)]
 numa=[F(0),-8*beta*beta/a,16*beta*beta/a]
 numb=add(sc(den,-2*b*(1-c)/c),add(sc([F(4),F(-12),F(9)],2*b*(1-c)/c),[F(0),-8*b]))
 assert numa[0]==numb[0]==0
 ca1=numa[1]/den[0];cb1=numb[1]/den[0]
 assert ca1==-2*beta*beta/a and cb1==-2*b/c
 full=c*cb1/Ab-ca1/Aa;Lam=2*(b/Ab-b**4/(a**3*Aa));assert full==-Lam
 series_checks.append({'a':str(a),'b':str(b),'A_a':str(Aa),'A_b':str(Ab),'inner_1_over_m':str(ca1),'outer_1_over_m':str(cb1),'combined_1_over_m':str(full),'minus_Lambda':str(-Lam),'scope':'Formal algebraic radius parameters, not physical roots.'})
out={'status':'EXACT_PRIVATE_SIGNED_ROOT_DIAGNOSTIC_PASS_NOT_NATIVE_VERIFICATION',
 'complete_original_product_plus_spectral_diagonalization_comparisons':len(identity_rows),'nonzero_overflow_cases':nonzero_overflow,
 'refined_radial_divided_difference_bounds':dd_bounds,'exact_factorial_shift_bounds':shift_checks,'uniform_radial_factorial_ratio_checks':radial_ratios,
 'reindexing_rows':identity_rows,'formal_matched_coefficient_checks':series_checks,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'scope':'Finite algebra/bound bookkeeping only. Infinite proofs and inherited premise limits are in AUDIT.md. No native code/solver/model/verifier was executed.'}
print(json.dumps(out,indent=2))
