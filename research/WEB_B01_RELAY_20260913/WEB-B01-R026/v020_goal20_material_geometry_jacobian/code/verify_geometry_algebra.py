#!/usr/bin/env python3
"""Exact finite algebra checks; NOT an independent PDE audit."""
from pathlib import Path
from fractions import Fraction as F
import argparse,importlib.util,random,json
from exact_cheb_convolution import self_test,install_weighted
ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
s=importlib.util.spec_from_file_location('cs',a.input/'code/certify_current_source_jacobian.py');cs=importlib.util.module_from_spec(s);s.loader.exec_module(cs)
w=cs.w;slow=w.P.__mul__;r=random.Random(7018);cases=[]
for na in (1,2,7,23):
 for nb in (1,3,8,31):
  x=w.P([r.randrange(-2**515,2**515) for _ in range(na)],100);y=w.P([r.randrange(-2**515,2**515) for _ in range(nb)],50);cases.append((x,y,slow(x,y)))
install_weighted(w)
for x,y,want in cases:
 got=x*y;assert got.a==want.a and got.e==want.e

def mm(a,b):return [[sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))] for i in range(len(a))]
def add(a,b):return [[x+y for x,y in zip(aa,bb)] for aa,bb in zip(a,b)]
def neg(a):return [[-x for x in row] for row in a]
def inv(a):
 n=len(a);z=[list(row)+[F(int(i==j)) for j in range(n)] for i,row in enumerate(a)]
 for j in range(n):
  k=next(k for k in range(j,n) if z[k][j]);z[k],z[j]=z[j],z[k];d=z[j][j];z[j]=[x/d for x in z[j]]
  for k in range(n):
   if k!=j:
    d=z[k][j];z[k]=[x-d*y for x,y in zip(z[k],z[j])]
 return [row[n:] for row in z]
checks=[]
for it in range(24):
 J=[[F(8+it if i==j else r.randrange(-2,3)) for j in range(3)] for i in range(3)];Ji=inv(J);v=[[F(r.randrange(-3,4))] for _ in range(3)];ell=[[F(r.randrange(-2,3),5) for _ in range(3)]];eta=mm(Ji,v);den=1+mm(ell,eta)[0][0]
 if not den:continue
 corr=mm(eta,mm(ell,Ji));J1i=add(Ji,[[-x/den for x in row] for row in corr]);J1=add(J,mm(v,ell));eye=[[F(int(i==j)) for j in range(3)] for i in range(3)]
 assert mm(J1i,J1)==eye and mm(J1,J1i)==eye
 checks.append({'denominator':str(den),'both_inverse_identities':True})
# Full material error identity, without commutativity of E and its derivative.
B=[[F(2),F(1)],[F(0),F(3)]];Bp=[[F(1),F(2)],[F(-2),F(1)]];V=[[F(1),F(3)],[F(2),F(-1)]];Vp=[[F(4),F(1)],[F(0),F(2)]];Bi=inv(B);E=mm(V,Bi);Ep=add(mm(Vp,Bi),neg(mm(mm(mm(V,Bi),Bp),Bi)))
r0=[[F(2)],[F(-1)]];r1=[[F(1)],[F(4)]];btrace=[[F(3)],[F(5)]];vhat=mm(E,btrace)
lhs=neg(add(mm(Ep,r0),mm(E,r1)));rhs=add(add(vhat,neg(mm(E,add(btrace,r1)))),neg(mm(Ep,r0)));assert lhs==rhs
out={'unweighted_exact_integer_convolution_tests':self_test(),'weighted_exact_midpoint_and_radius_matches':len(cases),'noncommuting_material_error_identity':True,'rank_one_exact_two_sided_inverse_tests':checks,'independent_audit':'NOT_RUN'}
a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(out,indent=2));print(json.dumps({'unweighted':out['unweighted_exact_integer_convolution_tests'],'weighted':len(cases),'rank_one':len(checks),'material_identity':True}))
