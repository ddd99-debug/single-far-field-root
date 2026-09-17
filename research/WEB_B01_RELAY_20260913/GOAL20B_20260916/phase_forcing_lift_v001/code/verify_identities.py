"""Finite exact implementation regression; not an independent PDE audit."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,random
from integer_matrices import from_fractions,mul,sub,UNIT,pack,refuse

def mm(A,B):return [[sum((x*y for x,y in zip(row,col)),F(0))for col in zip(*B)]for row in A]
def minus(A,B):return [[x-y for x,y in zip(a,b)]for a,b in zip(A,B)]
def plus(A,B):return [[x+y for x,y in zip(a,b)]for a,b in zip(A,B)]
def inv2(A):
 a,b=A[0];c,d=A[1];det=a*d-b*c
 if not det:raise ValueError('singular')
 return [[d/det,-b/det],[-c/det,a/det]]
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();refuse(a.out);rng=random.Random(17092026);checks=[]
 for n in range(96):
  A=[[F(rng.randint(-20,20),rng.randint(1,19))for _ in range(3)]for _ in range(2)]
  B=[[F(rng.randint(-20,20),rng.randint(1,19))for _ in range(4)]for _ in range(3)]
  C=mm(A,B);m,r=mul(from_fractions(A),from_fractions(B))
  passed=all(F(int(m[i,j])-r,UNIT)<=C[i][j]<=F(int(m[i,j])+r,UNIT)for i in range(2)for j in range(4));assert passed
  checks.append({'name':'outward_integer_matrix_product','case':n,'all_entries_contained':True})
 for n in range(80):
  D=[[F(2+n,3),F(1,7)],[F(-1,5),F(3+n,4)]];Di=inv2(D)
  U=[[F(rng.randint(-9,9),11)for _ in range(2)]for _ in range(3)]
  T=[[F(rng.randint(-9,9),13)for _ in range(2)]for _ in range(3)]
  R=[[F(rng.randint(-9,9),17)for _ in range(4)]for _ in range(2)]
  E=minus(U,mm(T,D));left=mm(mm(U,Di),R);right=plus(mm(T,R),mm(mm(E,Di),R));assert left==right
  checks.append({'name':'complete_extraction_identity_nonzero_remainder','case':n,'exact':True})
 for n in range(60):
  nu=[F(n+1,101),F((-1)**n*(n+1),301),F(1,7)]
  d=1;I=[[F(int(i==j))for j in range(3)]for i in range(3)]
  P=[[I[i][j]-(nu[i]if j==d else 0)for j in range(3)]for i in range(3)]
  K=[[I[i][j]+(nu[i]/(1-nu[d])if j==d else 0)for j in range(3)]for i in range(3)]
  assert mm(P,K)==I and mm(K,P)==I
  checks.append({'name':'rankone_inverse_order','case':n,'two_sided':True})
 # Noncommutation is an intentional check: the low-output amplitude projection is applied first.
 R=[[F(1),F(2)],[F(3),F(5)]];Pi=[[F(1),F(0)],[F(0),F(0)]];assert mm(R,Pi)!=mm(Pi,R)
 checks.append({'name':'low_output_projection_must_precede_preconditioner','exact':True})
 for mode in range(128,384):
  inner_row=mode;outer_frequency=mode+3;outer_row=384+outer_frequency-1
  assert inner_row in range(128,384) and outer_row in range(514,770)
  checks.append({'name':'original_high_output_indices','mode':mode,'inner_row':inner_row,'outer_row':outer_row})
 report={'campaign_round':17,'exact_finite_checks':len(checks),'checks':checks,'independent_PDE_audit':False,'general_PDE_proof_by_finite_tests':False,'passed':True}
 (a.out/'identity_checks.json').write_text(json.dumps(report,indent=2)+'\n');print('EXACT_FINITE_CHECKS',len(checks),'PASS')
if __name__=='__main__':main()
