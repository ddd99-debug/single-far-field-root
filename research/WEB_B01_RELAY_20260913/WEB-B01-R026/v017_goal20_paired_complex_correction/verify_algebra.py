#!/usr/bin/env python3
"""Same-author exact checks of the NEW algebra, not an independent PDE audit."""
from pathlib import Path
from fractions import Fraction as Q
import argparse,json,hashlib
import certify_paired_complex as cp
import weighted_trace as wt
ar=cp.ar;I=ar.I;S=ar.SCALE

def elem(n,H):
 x=H**n;m=(x.lo+x.hi)//2;a=[0]*(n+1);a[n]=m
 return wt.P(a,max(m-x.lo,x.hi-m))
def check():
 H=I('9.95');wt.setup(ar,H);N=0
 for n in range(13):
  for m in range(13):
   p=elem(n,H)*elem(m,H)
   for j in range(n+m+1):
    exact=(H**j)*Q(int(j==n+m)+int(j==abs(n-m)),2)
    mid=p.a[j] if j<len(p.a) else 0
    assert mid-p.e<=exact.lo and exact.hi<=mid+p.e
   N+=1
 identities=[]
 for rx,ry,dot,w in [(Q(7,10),Q(71,100),Q(2,3),Q(1,20)),(Q(3,4),Q(7,10),Q(-1),Q(0)),(Q(7,10),Q(7,10),Q(999,1000),Q(1,10000))]:
  l2=rx*rx+ry*ry-2*rx*ry*dot
  left=2*(ry*ry-rx*ry*dot+rx*w)-l2
  delta=rx-ry;right=delta*w-(rx+ry)*(delta-w)
  assert left==right
  identities.append({'rx':str(rx),'ry':str(ry),'identity_difference':str(left-right)})
 # Exact source phase identity, all low ranks/source constraints retained.
 phase=[]
 for u0,u1,p in [(Q(1545345,1000000),Q(1545396,1000000),Q(2)),(Q(-3),Q(2),Q(-5)),(Q(0),Q(0),Q(0))]:
  v=Q(1,10);al=Q(-2,10);be=Q(8)
  # Im[(alpha+beta(u0-iv)P3)(u1+iv)]
  imag=(al+be*u0*p)*v-be*v*p*u1
  exact=al*v+be*v*(u0-u1)*p
  assert imag==exact;phase.append(str(imag))
 return {'weighted_Chebyshev_products':N,'secant_cancellation_cases':identities,'source_phase_values':phase,'general_complex_rotation_theorem_checked_by_finite_examples':False,'old_solver_executed':False,'independent_audit':'NOT_RUN','status':'PASS'}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
 data=(json.dumps(check(),ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();(a.out/'algebra_checks.json').write_bytes(data)
 print('New exact weighted algebra: PASS; independent audit NOT_RUN')
 print('raw_sha256='+hashlib.sha256(data).hexdigest())
