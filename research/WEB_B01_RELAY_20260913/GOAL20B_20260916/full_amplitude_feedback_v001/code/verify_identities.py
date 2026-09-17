#!/usr/bin/env python3
"""Finite exact regression for this increment; not an independent PDE audit."""
from __future__ import annotations
import argparse,hashlib,json,math
from fractions import Fraction as F
from pathlib import Path
import certify_high_amplitude as c

def add(a,b):
 n=max(len(a),len(b));return [(a[i] if i<len(a) else F(0))+(b[i] if i<len(b) else F(0)) for i in range(n)]
def sc(a,x):return [x*v for v in a]
def mul(a,b):
 z=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):z[i+j]+=x*y
 return z
def integ(a):return sum(2*x/F(i+1) for i,x in enumerate(a) if i%2==0)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mm(a,b):return [[dot(row,col) for col in zip(*b)] for row in a]
def ma(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def ms(a,b):return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def mat(seed,n,m):return [[F(((seed+3*i+5*j+7*i*j)%19)-9,seed+11) for j in range(m)] for i in range(n)]

def run():
 checks=[]
 def ck(name,truth):
  if not truth:raise AssertionError(name)
  checks.append(name)
 P=[[F(1)],[F(0),F(1)]]
 for n in range(1,32):P.append(sc(add(sc([F(0)]+P[n],F(2*n+1)),sc(P[n-1],F(-n))),F(1,n+1)))
 for n in range(1,33):
  for j in range(n):ck(f'legendre_orthogonality_{n}_{j}',integ([F(0)]*j+P[n])==0)
  ck(f'legendre_norm_{n}',integ(mul(P[n],P[n]))==F(2,2*n+1))
  # The normalization cancellation used in the coefficient estimate.
  ck(f'normalization_cancellation_squared_{n}',F(2*n+1,2)*F(4,2*n+1)==2)
 for z in [F(1,7),F(3,8),F(9,10),F(999,1000)]:
  for n in [1,2,7,128,256]:
   a=c.geometric_moments(z,n);b=c.geometric_moments(z,n+1)
   for j in range(4):ck(f'infinite_moment_recurrence_{z}_{n}_{j}',a[j]-b[j]==n**j*z**n)
 for n in range(128,160):
  ck(f'odd_double_factorial_ratio_{n}',
     (math.prod(range(1,2*n+2,2))*math.prod(range(1,2*n+4,2)))==
     (math.prod(range(1,2*n,2))*math.prod(range(1,2*n+2,2)))*(2*n+1)*(2*n+3))
  ck(f'odd_sqrt_ratio_monotonic_{n}',F(2*n+5,2*n+3)<F(2*n+3,2*n+1))
 for v in [F(0),F(1,17),F(2),F(999,1000),F(1,10**500),F(10**100)]:
  l,h=c.sqrt_bounds(v);ck(f'sqrt_enclosure_{v}',l*l<=v<=h*h)
 for x in [F(-4,3),F(0),F(2,7),F(10**30,9)]:ck(f'ceiling_{x}',c.up(x)>=x and c.up(x)-x<=F(1,1<<c.BITS))
 for u in [F(-3,2),F(0),F(7,5)]:
  v=F(1,10)
  for pr,pi,x,y in [(F(2,3),F(1,7),F(-2),F(3)),(F(-7,5),F(2,9),F(1),F(-4))]:
   vr=pr*x+(u*pr-v*pi)*y;vi=pi*x+(u*pi+v*pr)*y
   ck(f'projected_high_source_{u}_{pr}',vr-u*vi/v==(pr-u*pi/v)*x-(u*u+v*v)*pi*y/v)
 # Arbitrary finite algebra checks of the EXACT amplitude/phase decomposition.
 for seed in range(1,13):
  L=mat(seed,3,3);B=mat(seed+1,3,4);D=mat(seed+2,4,4);Y=mat(seed+3,3,4)
  R=mat(seed+4,3,3);C=mat(seed+5,4,3);X=mat(seed+6,4,3)
  s=ms(B,mm(Y,D));r=ms(C,mm(D,X))
  sa=s[2];sp=[s[0],s[1],[F(0)]*4]
  uamp=[[row[2]] for row in R]
  part=mm(uamp,[sa]);whole=mm(R,s)
  ck(f'full_dual_row_split_{seed}',whole==ma(mm(R,sp),part))
  T=mat(seed+7,4,4) # arbitrary operator substituted for D^-1 solely to check composition order
  ck(f'feedback_split_{seed}',mm(mm(whole,T),r)==ma(mm(mm(mm(R,sp),T),r),mm(mm(part,T),r)))
  nu=[[F(1,10)],[F(-2,9)],[F(1,12)]];e=[[F(0),F(0),F(1)]]
  Pn=ms(eye(3),mm(nu,e));inv=ma(eye(3),sc_matrix(mm(nu,e),1/(1-nu[2][0])))
  ck(f'rankone_left_{seed}',mm(inv,Pn)==eye(3));ck(f'rankone_right_{seed}',mm(Pn,inv)==eye(3))
 return checks

def sc_matrix(a,v):return [[v*x for x in row] for row in a]
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 if a.out.exists() and any(a.out.iterdir()):raise FileExistsError('Nonempty output')
 checks=run();a.out.mkdir(parents=True,exist_ok=True)
 data=dict(campaign_id=c.CAMPAIGN,campaign_round=13,version=c.VERSION,exact_finite_checks=len(checks),
     check_names=checks,all_passed=True,scope='Finite algebra/arithmetic regression only; general and inherited PDE arguments are not independently audited',
     independent_audit='NOT_RUN',local_RH_action='NONE',code_sha256=hashlib.sha256(Path(c.__file__).read_bytes()).hexdigest())
 (a.out/'identity_checks.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print('EXACT_FINITE_CHECKS',len(checks),'PASS')
 print('INDEPENDENT_PDE_AUDIT NOT_RUN')
if __name__=='__main__':main()
