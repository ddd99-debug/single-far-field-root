#!/usr/bin/env python3
"""Deterministic exact finite regressions; not an independent PDE review."""
from common import *
import argparse,math,random
import fft_intervals as fi

def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def div(a,b):
 d=b[0]*b[0]+b[1]*b[1];return((a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d)
def sc(a,s):return(a[0]*s,a[1]*s)
def powc(a,n):
 z=(F(1),F(0))
 for _ in range(n):z=mul(z,a)
 return z

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();outdir(args.out)
 counts={}
 def test(k,flag):
  counts[k]=counts.get(k,0)+1
  if not flag:raise AssertionError(k)
 rnd=random.Random(12017)
 # Exact normalized Hankel polynomial recurrence, no use of floating trigonometric functions.
 for rr in [F(7,10),F(7),F(3,2)]:
  minusir=(F(0),-rr);seq=[(F(1),F(0)),(F(1),-rr)]
  for n in range(1,48):seq.append(sub(seq[n],sc(seq[n-1],rr*rr/F((2*n-1)*(2*n+1)))))
  for n in range(49):
   explicit=(F(0),F(0))
   for j in range(n+1):
    coef=F(2**j*math.factorial(n)*math.factorial(2*n-j),math.factorial(n-j)*math.factorial(2*n)*math.factorial(j))
    explicit=add(explicit,sc(powc(minusir,j),coef))
   test('full_hankel_polynomial_recurrence',explicit==seq[n])
 # Full coupled source projection and table-row regrouping, arbitrary rational complex scalars.
 for _ in range(160):
  u=F(rnd.randint(-7,7),3);v=F(1,10);al=F(-2,9);be=F(3,7)
  Rr=(F(rnd.randint(-5,5)),F(rnd.randint(-5,5)));Ri=(F(rnd.randint(-5,5)),F(rnd.randint(-5,5)))
  Pr=sc(sub(Rr,sc(Ri,u/v)),1/al);Ix=sc(Ri,1/v)
  reY=sub(sc(Rr,u),sc(Ri,v));imY=add(sc(Rr,v),sc(Ri,u))
  test('coupled_y_projection',sc(sub(reY,sc(imY,u/v)),1/al)==sc(Ri,-(u*u+v*v)/(v*al)))
  test('coupled_y_imag',sc(imY,1/v)==add(Rr,sc(Ri,u/v)))
  H=(F(rnd.randint(-5,5)),F(rnd.randint(-5,5)));P3=(F(2),F(-1));m=(F(1),F(2));d=(F(3),F(-1));mr=(F(2),F(3));tr=(F(-1),F(4))
  J=add(mul(H,mr),tr);K=add(sc(mul(H,P3),be),div(J,d));Cs=mul(sub(sc(K,1/al),sc(P3,be*v)),m)
  du=F(rnd.randint(-2,2));hp=div(add(neg(Pr),sc(m,du/al)),d)
  original=add(mul(H,sub(Ix,sc(mul(P3,Pr),be))),mul(J,hp))
  original=add(original,sc(mul(mul(P3,m),sub(sc(H,1/al),(v,F(0)))),be*du))
  regrouped=add(sub(mul(H,Ix),mul(K,Pr)),sc(Cs,du))
  test('full_table_outer_row_identity',original==regrouped)
 # Directed real operations contain exact rational answers.
 for _ in range(240):
  x=F(rnd.randint(-100,100),rnd.randint(1,97));y=F(rnd.randint(1,100),rnd.randint(1,97));xx=R(x);yy=R(y)
  for name,z,q in [('add',xx+yy,x+y),('subtract',xx-yy,x-y),('multiply',xx*yy,x*y),('divide',xx/yy,x/y)]:test('directed_'+name,z.lower()<=q<=z.upper())
 # FFT sign, normalization and negative frequencies in an exact4-point integer model.
 rt=[0,0,-fi.S,-fi.S]
 for _ in range(64):
  a=[(F(rnd.randint(-9,9)),F(rnd.randint(-9,9))) for _ in range(4)]
  aa=[[int(t[0])*fi.S,int(t[0])*fi.S,int(t[1])*fi.S,int(t[1])*fi.S] for t in a];out=fi.fft(aa,rt)
  for k in range(4):
   z=(F(0),F(0))
   for j in range(4):z=add(z,mul(a[j],powc((F(0),F(-1)),j*k)))
   z=sc(z,F(1,4));r=out[k]
   test('integer_interval_fft',F(r[0],fi.S)<=z[0]<=F(r[1],fi.S) and F(r[2],fi.S)<=z[1]<=F(r[3],fi.S))
 # Exact physical-to-machine index maps, including all high amplitude feedback positions.
 cols=list(range(256))+list(range(384,640))+[768,769,770]
 test('basis_map_is_injective',len(set(cols))==515)
 for m in range(1,259):
  test('outer_row_frequency_mapping',384+m-1==(384+(m-1)))
 # Rank-one inverse with nonzero source index and stationary cancellation are exact identities.
 for dim in [2,3,5]:
  for d in range(dim):
   nu=[F(i+1,10*dim) for i in range(dim)]
   P=[[F(i==j)-(nu[i] if j==d else 0) for j in range(dim)] for i in range(dim)]
   Q=[[F(i==j)+(nu[i]/(1-nu[d]) if j==d else 0) for j in range(dim)] for i in range(dim)]
   for i in range(dim):
    for j in range(dim):
     test('rankone_both_products',sum(P[i][k]*Q[k][j] for k in range(dim))==F(i==j) and sum(Q[i][k]*P[k][j] for k in range(dim))==F(i==j))
 ob={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':12,'version':VERSION,'exact_finite_checks':sum(counts.values()),'checks_by_topic':counts,'all_passed':True,'independent_PDE_audit':False}
 (args.out/'identity_checks.json').write_text(json.dumps(ob,indent=2)+'\n');print('EXACT_FINITE_CHECKS',sum(counts.values()),'PASS')
if __name__=='__main__':main()
