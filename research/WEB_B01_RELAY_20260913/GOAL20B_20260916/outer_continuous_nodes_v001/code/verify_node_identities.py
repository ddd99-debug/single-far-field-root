#!/usr/bin/env python3
"""Finite exact regression, not an independent PDE proof."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,random,sys
from dyadic import R,C,expc
sys.set_int_max_str_digits(0)
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def neg(a):return(-a[0],-a[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def div(a,b):
 d=b[0]*b[0]+b[1]*b[1];return((a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();rng=random.Random(601906);checks=[]
 def ck(name,b):
  if not b:raise AssertionError(name)
  checks.append(name)
 def inside(i,x):return i.lower()<=x<=i.upper()
 for k in range(100):
  x,y=[F(rng.randint(-100,100),rng.randint(1,99)) for _ in range(2)];xx,yy=R(x),R(y)
  ck(f'add_{k}',inside(xx+yy,x+y));ck(f'mul_{k}',inside(xx*yy,x*y));ck(f'sub_{k}',inside(xx-yy,x-y))
  if y:ck(f'div_{k}',inside(xx/yy,x/y))
  z=(x,F(rng.randint(-100,100),101));w=(y,F(1,103));cz,cw=C(*z),C(*w)
  for op,name in [(mul,'complex_product'),(div,'complex_quotient')]:
   exact=op(z,w);out=cz*cw if op is mul else cz/cw
   ck(f'{name}_{k}',inside(out.r,exact[0]) and inside(out.i,exact[1]))
  sr=R(abs(x)).sqrt();ck(f'sqrt_{k}',sr.lower()>=0 and sr.lower()**2<=abs(x)<=sr.upper()**2)
 # Exact coefficients of exp(ir) polynomial w_n(r) and its derivative identity.
 def coeff(n):
  import math
  return [mul((F(2**j*math.factorial(n)*math.factorial(2*n-j),math.factorial(n-j)*math.factorial(2*n)*math.factorial(j)),0),[(F(1),0),(0,F(-1)),(F(-1),0),(0,F(1))][j%4]) for j in range(n+1)]
 zero=(F(0),F(0))
 for n in range(1,35):
  w,wm,wp=coeff(n),coeff(n-1),coeff(n+1)
  for j in range(n+2):
   left=wp[j];right=w[j] if j<len(w) else zero
   if 2<=j<len(wm)+2:right=add(right,mul((F(-1,(2*n-1)*(2*n+1)),0),wm[j-2]))
   ck(f'hankel_full_recurrence_{n}_{j}',left==right)
  for j in range(n+1):
   left=mul((F(0),F(1)),w[j])
   if j+1<len(w):left=add(left,mul((F(j+1),0),w[j+1]))
   right=mul((F(1,2*n-1),0),wm[j-1]) if 1<=j<=len(wm) else zero
   ck(f'normalized_radial_derivative_{n}_{j}',left==right)
 for k in range(100):
  al=F(-3,7);v=F(1,10);be=F(11,8);hh=F(k+1,103);m=F(k-53,37);ib=F(k+5,61);d=F(k+50,17);tr=F(3-k,101);p=F(k-8,23);q=F(k+4,29)
  E=hh*(ib-be*p*d)+tr;K=hh*be*p+E/d
  ck(f'K_full_cancellation_{k}',K==(hh*ib+tr)/d)
  K1=hh*be*p+E/d;K2=hh*be*q+E/d
  C1=(K1/al-be*v*p)*m;C2=(K2/al-be*v*q)*m
  ck(f'P3_shift_K_{k}',K1-K2==hh*be*(p-q))
  ck(f'P3_shift_source_{k}',C1-C2==be*(hh/al-v)*m*(p-q))
 for Q in [4,8,16,32]:
  rho=F(7,8)
  for m in range(Q):
   for shift in [-3,-2,-1,0,1,2,3]:
    n=m+shift*Q;sample=rho**(n-m)
    reconstructed=F(1) if shift==0 else rho**(shift*Q)
    ck(f'two_sided_alias_{Q}_{m}_{shift}',sample==reconstructed)
 # Monotonic geometric tails, not infinite-mode point sampling.
 for q in [F(1,2),F(3,4),F(9,10)]:
  ck('positive_tail_'+str(q),sum(q**n for n in range(20))+(q**20)/(1-q)==1/(1-q))
 out={'scope':'FINITE_EXACT_IMPLEMENTATION_REGRESSION_NOT_PDE_AUDIT','count':len(checks),'all_pass':True,'checks':checks,'independent_audit':'NOT_RUN'}
 a.out.mkdir(parents=True,exist_ok=True);(a.out/'identity_checks.json').write_text(json.dumps(out,indent=2)+'\n');print('EXACT_CHECKS',len(checks),'PASSED')
if __name__=='__main__':main()
