#!/usr/bin/env python3
"""Exact unit checks for the new enclosure algebra, not an independent PDE audit."""
from __future__ import annotations
import argparse, importlib.util, json, hashlib
from pathlib import Path
from fractions import Fraction as F
from math import factorial
BASE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('new_enclosure',BASE/'certify_full_trace.py')
v=importlib.util.module_from_spec(sp);sp.loader.exec_module(v)

def mul(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for j,x in enumerate(a):
  for k,y in enumerate(b):
   c[j+k]+=x*y/2;c[abs(j-k)]+=x*y/2
 return c

def check(poly,exact):
 n=max(len(poly.a),len(exact))
 e=sum((abs((exact[j] if j<len(exact) else F(0))-F(poly.a[j] if j<len(poly.a) else 0,v.S)) for j in range(n)),F(0))
 assert e<=F(poly.e,v.S)
 return str(e)

def from_exact(a):
 p=v.P()
 for j,x in enumerate(a):
  basis=v.P([0]*j+[v.S]);p=p+basis.scale(v.I(x))
 return p

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);args=p.parse_args()
 args.out.mkdir(parents=True,exist_ok=False)
 tests=[]
 for n in range(1,10):
  a=[F((-1)**j*(j+1),2*j+3) for j in range(n)]
  b=[F((-1)**(j+n)*(j+2),3*j+5) for j in range(n+1)]
  pa,pb=from_exact(a),from_exact(b)
  err=check(pa*pb,mul(a,b))
  r=F(-n,2*n+1);check(pa.scale(v.I(r)),[r*x for x in a])
  # Full norm errors are also tested with signed one-mode perturbations.
  aa=v.P(pa.a,pa.e+17);bb=v.P(pb.a,pb.e+31)
  for s in [-1,1]:
   for t in [-1,1]:
    ax=list(a);bx=list(b);ax[-1]+=F(17*s,v.S);bx[0]+=F(31*t,v.S)
    check(aa*bb,mul(ax,bx))
  tests.append({'degrees':[n-1,n],'exact_l1_rounding_error':err,'all_perturbation_sign_pairs_contained':True})
 # Compare Legendre-to-Chebyshev with the independent exact three-term recurrence.
 ps=[[F(1)],[F(0),F(1)]]
 for n in range(1,30):
  raised=mul([F(0),F(1)],ps[n]);c=[x*F(2*n+1,n+1) for x in raised]
  for j,x in enumerate(ps[n-1]):c[j]-=x*F(n,n+1)
  ps.append(c)
 leg=[]
 for n,a in enumerate(ps):
  assert sum(a)==1
  assert all(x>=0 for x in a)
  leg.append({'n':n,'l1_error':check(v.legendre(n),a)})
 # l=0 outgoing normalized radial wave e^(i(r-1))/r: exact Taylor coefficients.
 rad=v.radial(0,v.I(1),v.C(1),v.C(-1,1),18)
 expected=[]
 powers=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
 for j,c in enumerate(rad):
  re=sum((F((-1)**(j-m),factorial(m))*powers[m%4][0] for m in range(j+1)),F(0))
  im=sum((F((-1)**(j-m),factorial(m))*powers[m%4][1] for m in range(j+1)),F(0))
  assert F(c.r.lo,v.S)<=re<=F(c.r.hi,v.S)
  assert F(c.i.lo,v.S)<=im<=F(c.i.hi,v.S)
  expected.append({'j':j,'real':str(re),'imag':str(im)})
 sec=[]
 for n in range(1,13):
  rx,ry=F(n+5,n+3),F(n+4,n+2);co=F(n-2,n+5);dot=F(2-n,n+7)
  distance2=rx*rx+ry*ry-2*rx*ry*co
  numerator=ry*ry-rx*ry*co+rx*dot
  delta=rx-ry
  lhs=numerator-distance2/2
  rhs=(delta*dot-(rx+ry)*(delta-dot))/2
  assert lhs==rhs
  sec.append({'case':n,'normal_secant_identity_residual':'0'})
 result={'polynomial_ball_tests':tests,'positive_full_Legendre_conversion':leg,
         'outgoing_radial_Taylor':expected,'normal_secant_identity':sec,
         'new_PDE_solved_numerically':False,'independent_audit':'NOT_RUN',
         'purpose':'Check exact implementation identities; general norm estimates and physical identification are proved in RESULT.md.'}
 data=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
 (args.out/'enclosure_algebra_checks.json').write_bytes(data)
 print('PASS: Chebyshev full-ball products, positive complete Legendre conversion, radial Taylor and secant identities')
 print('raw_sha256 = '+hashlib.sha256(data).hexdigest())
if __name__=='__main__':main()
