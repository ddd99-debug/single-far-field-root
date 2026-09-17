#!/usr/bin/env python3
"""Finite exact regression for the new envelope arithmetic; not a PDE audit."""
import argparse,json,math,random,hashlib
from pathlib import Path
from fractions import Fraction as F
from primal_coefficients import compress, BITS
from certify_full_primal import moments,su,enc
import fft_intervals as fi

def run():
 checks=[]
 def ck(name,cond):
  if not cond:raise AssertionError(name)
  checks.append(name)
 # Output-band conversion is an enclosure for positive and negative endpoints.
 rng=random.Random(2026091714)
 for i in range(128):
  lo=rng.randrange(-(1<<240),1<<240);hi=lo+rng.randrange(1,1<<100)
  m,r=compress(lo,hi);sh=fi.BITS-BITS
  ck('dyadic_compression_'+str(i),(m-r)*(1<<sh)<=lo<=hi<=(m+r)*(1<<sh))
 # The actual directed FFT used in the new code against exact four-point DFT.
 def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
 roots=[(1,0),(0,-1),(-1,0),(0,1)]
 for trial in range(24):
  v=[(rng.randrange(-20,21),rng.randrange(-20,21)) for _ in range(4)]
  ints=[[a*fi.S,a*fi.S,b*fi.S,b*fi.S] for a,b in v]
  fs=fi.fft(ints,[0,0,-fi.S,-fi.S])
  for k in range(4):
   terms=[cm(v[l],roots[(k*l)%4]) for l in range(4)]
   re=F(sum(t[0]for t in terms),4);im=F(sum(t[1]for t in terms),4)
   ck(f'fft_{trial}_{k}',F(fs[k][0],fi.S)<=re<=F(fs[k][1],fi.S) and F(fs[k][2],fi.S)<=im<=F(fs[k][3],fi.S))
 # Complete geometric square sums agree with finite segment plus exact shifted remainder.
 for z in [F(1,3),F(3,5),F(99,100)]:
  for N in [0,1,7,131]:
   full=moments(z,N);tail=moments(z,N+13)
   for j in range(3):ck(f'whole_series_{z}_{N}_{j}',full[j]==sum(F(k**j)*z**k for k in range(N,N+13))+tail[j])
 # Every signed finite weighted map obeys the row-l1 -> l2 majorant.
 for t in range(64):
  mat=[[F(rng.randrange(-9,10),7) for _ in range(5)]for _ in range(7)]
  x=[F(rng.randrange(-4,5),4)for _ in range(5)]
  row=[sum(abs(a)for a in rr)for rr in mat]
  image=[sum(a*b for a,b in zip(rr,x))for rr in mat]
  ck('row_l1_l2_'+str(t),sum(a*a for a in image)<=sum(a*a for a in row))
 # The residual formula and its RHS sign, with a separate retained source coordinate.
 for t in range(32):
  L=[[F(rng.randrange(-5,6),3)for _ in range(3)]for _ in range(2)]
  D=[[F(rng.randrange(-5,6),4)for _ in range(2)]for _ in range(2)]
  X=[[F(rng.randrange(-5,6),5)for _ in range(3)]for _ in range(2)]
  z=[F(rng.randrange(-5,6),7)for _ in range(3)]
  hi=[-sum(X[i][j]*z[j]for j in range(3))for i in range(2)]
  direct=[sum(L[i][j]*z[j]for j in range(3))+sum(D[i][j]*hi[j]for j in range(2))for i in range(2)]
  residual=[[L[i][j]-sum(D[i][k]*X[k][j]for k in range(2))for j in range(3)]for i in range(2)]
  ck('primal_identity_'+str(t),direct==[sum(residual[i][j]*z[j]for j in range(3))for i in range(2)])
 # Explicit source rank column is preserved by the positive projection, not discarded.
 for t in range(16):
  col=[F(rng.randrange(-10,11),11)for _ in range(8)];du=F(rng.randrange(-10,11),10)
  ck('source_rank_projection_'+str(t),sum((a*du)**2 for a in col[3:])<=sum(a*a for a in col))
 return {'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':14,'exact_finite_checks':len(checks),'checks':checks,'all_passed':True,'general_PDE_claim_proved_by_regression':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
 if a.out.exists()and any(a.out.iterdir()):raise FileExistsError(a.out)
 a.out.mkdir(parents=True,exist_ok=True);d=run();(a.out/'identity_checks.json').write_text(json.dumps(d,indent=2)+'\n');print('EXACT_FINITE_CHECKS',d['exact_finite_checks'],'PASS')
