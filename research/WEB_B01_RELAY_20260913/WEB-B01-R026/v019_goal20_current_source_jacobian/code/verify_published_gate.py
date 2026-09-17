#!/usr/bin/env python3
"""Recheck exact finite acceptance inequalities from preserved integer endpoints.
This is NOT the field certificate or a substitute for full array/PDE replay.
"""
from fractions import Fraction as F
from pathlib import Path
import json,argparse
class I:
 def __init__(self,a,b=None): self.a,self.b=F(a),F(a if b is None else b)
 def __add__(x,y):
  if not isinstance(y,I):y=I(y)
  return I(x.a+y.a,x.b+y.b)
 __radd__=__add__
 def __neg__(x):return I(-x.b,-x.a)
 def __sub__(x,y):return x+-I.co(y)
 def __rsub__(x,y):return I.co(y)+-x
 @staticmethod
 def co(x):return x if isinstance(x,I) else I(x)
 def __mul__(x,y):
  y=I.co(y);a=[x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b];return I(min(a),max(a))
 __rmul__=__mul__
 def __truediv__(x,y):
  y=I.co(y);assert not y.a<=0<=y.b
  return x*I(1/y.b,1/y.a)
 def ab(x):return I(0 if x.a<=0<=x.b else min(abs(x.a),abs(x.b)),max(abs(x.a),abs(x.b)))
def det(a):return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
def inverse(a):
 d=det(a);assert d.a>0
 out=[]
 for i in range(3):
  row=[]
  for j in range(3):
   rr=[k for k in range(3) if k!=j];cc=[k for k in range(3) if k!=i]
   row.append((-1)**(i+j)*(a[rr[0]][cc[0]]*a[rr[1]][cc[1]]-a[rr[0]][cc[1]]*a[rr[1]][cc[0]])/d)
  out.append(row)
 return out
def norm(a):
 rows=[sum((x.ab() for x in row),I(0)) for row in a]
 return I(max(x.a for x in rows),max(x.b for x in rows))
def main():
 p=argparse.ArgumentParser();p.add_argument('--endpoints',type=Path,default=Path(__file__).resolve().parents[1]/'CORE_ENDPOINTS.json');a=p.parse_args();d=json.loads(a.endpoints.read_text());scale=1<<d['binary_scale'];iv=lambda v:I(F(int(v[0]),scale),F(int(v[1]),scale));B=[[iv(x) for x in row] for row in d['matrix']];old=[[iv(x) for x in row] for row in d['old_inverse']]
 dd=det(B);inv=inverse(B);error=[[I(int(i==j))-sum((old[i][k]*B[k][j] for k in range(3)),I(0)) for j in range(3)] for i in range(3)]
 assert F('500637.965712')<dd.a<=dd.b<F('500637.965715')
 assert norm(inv).b<F('388.833')
 assert F('1.13943')<norm(error).a<=norm(error).b<F('1.13945')
 step=list(map(iv,d['source_scaled_increment']))
 assert step[0].ab().b<F('6.921666e-20') and step[1].ab().b<F('4.906890e-20') and step[2].ab().b<F('3.055552e-15')
 assert iv(d['geometry_bounds']['weighted_X_rho_upper']).b<F('8.465782e-11')
 assert iv(d['nonlinear']['complete_phase_Taylor_remainder_A_H']).b<F('3.997e-26')
 assert iv(d['nonlinear']['complete_normalized_high_remainder_X_rho']).b<F('5.233e-25')
 print(json.dumps({'finite_endpoint_gate':'PASS','PDE_or_entire_arrays_replayed':False,'independent_audit':'NOT_RUN','full_DF_inverse':False,'new_F_zero':False},sort_keys=True))
if __name__=='__main__':main()
