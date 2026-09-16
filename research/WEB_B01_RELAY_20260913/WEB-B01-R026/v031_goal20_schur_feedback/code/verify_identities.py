#!/usr/bin/env python3
"""Exact finite algebra regression; not independent or PDE verification."""
from fractions import Fraction as F
from pathlib import Path
import json,argparse,random

def mm(A,B):return [[sum((a*b for a,b in zip(row,col)),F()) for col in zip(*B)] for row in A]
def add(A,B,sgn=1):return [[x+sgn*y for x,y in zip(a,b)]for a,b in zip(A,B)]
def inv2(A):
 a,b=A[0];c,d=A[1];z=a*d-b*c
 if not z:raise ZeroDivisionError
 return [[d/z,-b/z],[-c/z,a/z]]
def cm(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def ca(a,b):return(a[0]+b[0],a[1]+b[1])
def run(out):
 rng=random.Random(1831);counts={'amplitude_rows':0,'source_particular':0,'stationary_Schur':0,'stationary_rhs':0,'dual_weight':0}
 for j in range(48):
  alpha=F(-(j+1),j+3);u=F(j-17,11);v=F(1,10);br=F(j+2,7);bi=F(j-4,13);fr=F(2*j+1,17);fi=F(5-j,19)
  d=(br-u*bi/v)/alpha
  if not d:continue
  normb=br*br+bi*bi; I=(br*fi-bi*fr)/v
  hR=-(br*fr+bi*fi)/normb;hP=-(fr-u*fi/v)/(alpha*d)
  assert hP-hR==(u*br+v*bi)*I/(alpha*d*normb)
  assert fr+br*hP==u*I/(alpha*d) and fi+bi*hP==v*I/(alpha*d);counts['amplitude_rows']+=1
  ja=F(j+1,9);ya=F(j-5,12);jr=F(j+8,21);yr=F(j-7,16)
  rhs=ca(cm((0,-1),cm((ja,ya),(jr,0))),cm((0,ja),(jr,yr)))
  assert rhs==(jr*ya-yr*ja,0);counts['source_particular']+=1
 for j in range(48):
  gen=lambda:[[F(rng.randint(-9,9),rng.randint(1,11)) for _ in range(2)]for _ in range(2)]
  A=gen()
  try:Ai=inv2(A)
  except ZeroDivisionError:continue
  B,C,L,X,Y=gen(),gen(),gen(),gen(),gen()
  r=add(C,mm(A,X),-1);s=add(B,mm(Y,A),-1)
  S=add(L,mm(mm(B,Ai),C),-1)
  stat=add(add(L,mm(B,X),-1),mm(Y,r),-1)
  assert add(stat,mm(mm(s,Ai),r),-1)==S;counts['stationary_Schur']+=1
  f=[[F(rng.randint(-4,4))]for _ in range(2)];xf=[[F(rng.randint(-4,4))]for _ in range(2)];fl=[[F(rng.randint(-4,4))]for _ in range(2)]
  rf=add(f,mm(A,xf),-1);a=add(add(fl,mm(B,xf),-1),mm(Y,rf),-1)
  assert add(a,mm(mm(s,Ai),rf),-1)==add(fl,mm(mm(B,Ai),f),-1);counts['stationary_rhs']+=1
 for a in range(-6,7):
  for b in range(-6,7):
   # One-dimensional blocks attain the max-product dual norm exactly.
   y=8*(1 if a>=0 else -1);x=(1 if b>=0 else -1)
   assert a*y+b*x==8*abs(a)+abs(b);counts['dual_weight']+=1
 res={'counts':counts,'total':sum(counts.values()),'all_pass':True,'general_operator_proof_from_tests':False,'independent_audit':'NOT_RUN'}
 out.mkdir(parents=True,exist_ok=True);(out/'identity_checks.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,sort_keys=True))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.out)
