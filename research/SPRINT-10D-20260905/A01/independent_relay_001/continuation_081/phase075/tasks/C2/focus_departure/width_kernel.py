"""Exact integer outward intervals; certifies origin-ray E+ width at beta2.
Only Python stdlib. No floating point enters any certificate assertion.
"""
from fractions import Fraction
from math import isqrt
from pathlib import Path
import json,time
S=1<<100
def rat(x):
 q=Fraction(x);p=q.numerator*S;d=q.denominator;return (p//d,-((-p)//d))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 p=[x*y for x in a for y in b];return min(p)//S,-((-max(p))//S)
def div(a,b):
 assert b[0]>0
 p=[Fraction(x*S,y) for x in a for y in b]
 return min(p).numerator//min(p).denominator,-((-max(p).numerator)//max(p).denominator)
def sqrt(a):
 assert a[0]>=0
 lo=isqrt(a[0]*S);hi=isqrt(a[1]*S)
 if hi*hi<a[1]*S:hi+=1
 return lo,hi
ONE=rat(1);TWO=rat(2);FOUR=rat(4);SIX=rat(6)
bp_s=['-0.03787222063511271','0.8769244502230195','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2','-0.2']
bm_s=['-0.2','0.6123484839476737','-0.2','-0.2','-0.2','-0.2','-0.2','1.6397690588037537','1.8']
bp=list(map(rat,bp_s));bm=list(map(rat,bm_s))
def F(s,mu,c,b):
 q=sqrt(sub(add(mul(s,s),FOUR),mul(mul(rat(2*c),s),mu)))
 local=div(sub(mul(s,mu),rat(c)),q);t=div(add(local,ONE),TWO)
 # This geometric local cosine is known analytically in [-1,1].
 t=(max(0,t[0]),min(S,t[1]));omt=sub(ONE,t);p=b[:]
 for j in range(8):p=[add(mul(omt,p[k]),mul(t,p[k+1])) for k in range(len(p)-1)]
 return sub(q,add(SIX,p[0]))
def root(mu,c,b):
 lo=3*S;hi=10*S
 assert F((lo,lo),mu,c,b)[1]<0
 assert F((hi,hi),mu,c,b)[0]>0
 for _ in range(38):
  mid=(lo+hi)//2;v=F((mid,mid),mu,c,b)
  if v[1]<0:lo=mid
  elif v[0]>0:hi=mid
  else:raise RuntimeError('Indeterminate interval sign: increase precision, never guess.')
 return lo,hi

