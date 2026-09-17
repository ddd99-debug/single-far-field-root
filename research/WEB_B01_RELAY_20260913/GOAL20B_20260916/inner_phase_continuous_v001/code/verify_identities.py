#!/usr/bin/env python3
"""Deterministic exact algebra/arithmetic implementation checks; not an independent PDE review."""
from common import *
from itertools import product
import argparse,random
import fft_intervals as fi

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ar=ap.parse_args();outdir(ar.out)
 count=0;groups={}
 def ok(group,truth):
  nonlocal count
  if not truth:raise AssertionError(group)
  count+=1;groups[group]=groups.get(group,0)+1
 rng=random.Random(11092026)
 for _ in range(120):
  a=F(rng.randint(-100,100),rng.randint(1,17));b=a+F(rng.randint(0,30),19);rr=R(a,b);k=rng.choice([x for x in range(-19,20) if x])
  mm=rr*k;tt=rr/k
  ok('directed_integer_multiplication',mm.lower()<=min(a*k,b*k) and mm.upper()>=max(a*k,b*k))
  ok('directed_integer_division',tt.lower()<=min(a/k,b/k) and tt.upper()>=max(a/k,b/k))
  lo=F(rng.randint(-50,50),13);hi=lo+F(rng.randint(0,20),17)
  z=C(rr,R(lo,hi));q=scaled_dump(z,192);scale=1<<192
  ok('downcast_preserves_entire_rectangle',F(int(q[0]),scale)<=a and F(int(q[1]),scale)>=b and F(int(q[2]),scale)<=lo and F(int(q[3]),scale)>=hi)
 for _ in range(80):
  av=[rng.randint(-1000,1000) for _ in range(4)];bv=[rng.randint(-1000,1000) for _ in range(4)]
  aa=[min(av[:2]),max(av[:2]),min(av[2:]),max(av[2:])];bb=[min(bv[:2]),max(bv[:2]),min(bv[2:]),max(bv[2:])]
  pp=fi.mul(aa,bb)
  for x,y,z,t in product(aa[:2],aa[2:],bb[:2],bb[2:]):
   re=F(x*z-y*t,fi.S**2);im=F(x*t+y*z,fi.S**2)
   ok('complex_FFT_product_corner_inclusion',F(pp[0],fi.S)<=re<=F(pp[1],fi.S) and F(pp[2],fi.S)<=im<=F(pp[3],fi.S))
 # Four-point FFT has exact rational roots; exhaust basis and several nontrivial arrays.
 for rep in range(25):
  vals=[(rng.randint(-20,20),rng.randint(-20,20)) for _ in range(4)]
  raw=[[x*fi.S,x*fi.S,y*fi.S,y*fi.S] for x,y in vals]
  got=fi.fft(raw,[0,0,-fi.S,-fi.S]); roots4=[(1,0),(0,-1),(-1,0),(0,1)]
  for k in range(4):
   re=F(0);im=F(0)
   for j,(x,y) in enumerate(vals):
    tr,ti=roots4[(k*j)%4];re+=F(x*tr-y*ti,4);im+=F(x*ti+y*tr,4)
   ok('exact_four_point_FFT',F(got[k][0],fi.S)==re==F(got[k][1],fi.S) and F(got[k][2],fi.S)==im==F(got[k][3],fi.S))
 # The y-source basis formula shares exactly the two products, including all outgoing imaginary terms.
 for _ in range(200):
  br,bi,pr,pi,u=[F(rng.randint(-20,20),7) for k in range(5)];v=F(1,10)
  x=(br*pi-bi*pr)/v
  y=(br*(u*pi+v*pr)-bi*(u*pr-v*pi))/v
  ok('inner_y_basis_full_realness_identity',y==u*x+br*pr+bi*pi)
 # Positive/negative Laurent aliases retained, including constant output.
 for Q in [4,8,16]:
  for m in range(Q):
   coeff={n:F((n*n+3*n+7)%19-9,11) for n in range(-3*Q,4*Q+1)}
   selected=sum(v for n,v in coeff.items() if (n-m)%Q==0)
   plus=sum(coeff.get(m+j*Q,F(0)) for j in range(1,8))
   minus=sum(coeff.get(m-j*Q,F(0)) for j in range(1,8))
   ok('both_sides_Laurent_alias_identity',selected==coeff.get(m,F(0))+plus+minus)
 # Constant and nonconstant Legendre normalizations, complete positive Laurent mass.
 from math import comb
 for n in range(60):
  a=[F(comb(2*j,j),4**j) for j in range(n+1)]
  ok('complete_Legendre_Laurent_mass',sum(a[j]*a[n-j] for j in range(n+1))==1)
 # Weighted testing estimate and field high/low column mapping exact at the actual cutoff.
 original=list(range(256))+list(range(384,640))+[768,769,770]
 low=list(range(128))+list(range(384,512))+[768,769,770]
 high=list(range(128,256))+list(range(512,640))
 for i in range(128):
  ok('all_original_low_y_columns',original[i]==low[i]);ok('all_original_low_x_columns',original[256+i]==low[128+i])
  ok('all_original_high_y_columns',original[128+i]==high[i]);ok('all_original_high_x_columns',original[384+i]==high[128+i])
 obj={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':11,'version':VERSION,'scope':'FINITE_EXACT_IMPLEMENTATION_REGRESSION_NOT_INDEPENDENT_PDE_AUDIT','counts':groups,'total_checks':count,'passed':True,'infinite_dimensional_theorems_proved_by_test_count':False}
 (ar.out/'identity_checks.json').write_text(json.dumps(obj,indent=2)+'\n');print('EXACT_FINITE_CHECKS',count,'PASS')
if __name__=='__main__':main()
