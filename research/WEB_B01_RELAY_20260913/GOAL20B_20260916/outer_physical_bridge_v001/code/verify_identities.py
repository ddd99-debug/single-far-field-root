"""Finite exact regressions only; not an independent PDE audit."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import argparse,json,hashlib
from certify_outer_bridge import sqrtup,sqrtlo,expup,Pabs

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);args=p.parse_args()
 if args.out.exists()and any(args.out.iterdir()):raise FileExistsError('nonempty output')
 counts={};records=[]
 def ck(group,b,record=None):
  if not b:raise AssertionError(group)
  counts[group]=counts.get(group,0)+1
  if record is not None:records.append({'group':group,'data':record})
 # Complete outgoing real/Schwarz-imaginary source algebra, with nonzero moving term.
 for ui,di,bi,hr,qr,qi,xx,yy in product(range(-2,3),[1,2],[1,3],[-2,1],[-1,2],[-3,1],[0,2],[-1,1]):
  u=F(ui,3);v=F(1,10);alpha=F(-2,7);d=F(di,2);betaI=F(bi,11);H=F(hr,13);move=F(1,17)
  psiR=F(qr,5);psiI=F(qi,9);x=F(xx);y=F(yy)
  VR=x*psiR+y*(u*psiR-v*psiI);VI=x*psiI+y*(v*psiR+u*psiI)
  PV=(VR-u*VI/v)/alpha;IV=VI/v
  J=(H*betaI+move)/(alpha*d)
  direct=H*IV-alpha*J*PV
  expanded=y*(H*psiR+(u*H/v+(u*u+v*v)*J/v)*psiI)+x*(-J*psiR+(H/v+u*J/v)*psiI)
  ck('complete_two_channel_source_and_moving_algebra',direct==expanded)
 # Exact product difference, before taking any norms.
 for f0,df,r0,dr,t in product([F(-2),F(3,7)],[F(1,5),F(-1,8)],[F(2),F(-3)],[F(1,11),F(0)],[F(1,13),F(-2,3)]):
  fa=f0+df;ra=r0+dr
  ck('complete_J_difference',fa*(ra+t)-f0*r0==df*r0+fa*(dr+t))
 # Entire sum used in the low-output coefficient estimate, with explicit remaining tail.
 for z,N,M in product([F(1,16),F(1,9),F(2,5)],[1,2,128],[1,3,12]):
  def tail(n):return z**n*((F(n)+F(1,2))/(1-z)+z/(1-z)**2)
  partial=sum((F(n)+F(1,2))*z**n for n in range(N,N+M))
  ck('all_mode_linear_weight_geometric_sum',tail(N)==partial+tail(N+M))
 # Matched radial/angular powers: the cancellation is exact, not an asymptotic limit.
 for a,A,r,zeta,n in product([F(2,3),F(7,10)],[F(10003,10000)],[F(7),F(7001,1000)],[F(1,4),F(1,2)],[0,1,7,128]):
  w=A*zeta*r/a
  ck('matched_phase_critical_power',a**(n+1)*w**n/(A**n*r**(n+1))==(a/r)*zeta**n)
 # P3 Laurent identity, including negative powers and odd terms.
 for w in [F(3,2),F(2),F(7,3),F(10)]:
  mu=(w+1/w)/2
  ck('complete_P3_Laurent',Pabs(w)==(5*mu**3-3*mu)/2)
 for rho in [F(1,100),F(1,1000),F(1,10**10)]:
  ck('entire_positive_and_negative_power_drift',(1+rho)**3-1<=(1-rho)**-3-1)
 # Directed elementary operations, checked by rational inequalities only.
 for q in [F(0),F(1,3),F(2),F(123,77),F(1,10**150)]:
  lo,hi=sqrtlo(q),sqrtup(q)
  ck('directed_square_root',lo*lo<=q<=hi*hi)
 for q in [F(0),F(1,10),F(1),F(7)]:
  term=F(1);s=term
  for j in range(1,100):term*=q/j;s+=term
  ck('positive_exponential_majorant_contains_partial_series',expup(q)>=s)
 # Rank-one inverse must act AFTER the phase functional. Check complete matrices.
 for n in [2,3,5]:
  d=n-1;nu=[F(i+1,4*n)for i in range(n)]
  P=[[F(i==j)-nu[i]*F(j==d)for j in range(n)]for i in range(n)]
  Pinv=[[F(i==j)+nu[i]*F(j==d)/(1-nu[d])for j in range(n)]for i in range(n)]
  for i,j in product(range(n),repeat=2):
   ck('rankone_inverse_both_orders',sum(P[i][k]*Pinv[k][j]for k in range(n))==F(i==j) and sum(Pinv[i][k]*P[k][j]for k in range(n))==F(i==j))
 # Frequency splitting is an exact partition of the ORIGINAL finite outer test.
 for cut in [1,3,20]:
  p=[F((-1)**k*(k+1),k+2)for k in range(40)];v=[F(k-7,k+3)for k in range(40)]
  ck('frequency_split_keeps_all_entries',sum(x*y for x,y in zip(p,v))==sum(p[k]*v[k]for k in range(cut))+sum(p[k]*v[k]for k in range(cut,40)))
 report={'campaign_round':19,'scope':'Finite implementation identities only. General analytic and infinite-dimensional conclusions are proved in RESULT under the recorded parent assumptions.','checks_by_group':counts,'total_checks':sum(counts.values()),'all_pass':True,'independent_audit':'NOT_RUN','local_RH_action':'NONE','source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest()for p in Path(__file__).parent.glob('*.py')}}
 args.out.mkdir(parents=True,exist_ok=True);(args.out/'identity_checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print('EXACT_FINITE_CHECKS',report['total_checks'],'PASS')
if __name__=='__main__':main()
