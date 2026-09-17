#!/usr/bin/env python3
"""Replace ONLY the source columns in the complete infinite frozen-geometry border.
Current columns include exact inner corrections and moving-root differentiation.
The resulting hybrid is NOT the entire current geometric Jacobian.
"""
from pathlib import Path
import importlib.util,json,argparse
from fractions import Fraction as F
R=Path('/mnt/data/round06_work/WEB_B01_RELAY_20260913/WEB-B01-R026');base=R/'v018_goal20_flux_bordered_step'
s=importlib.util.spec_from_file_location('ar',base/'inputs/interval_helpers_original.py');ar=importlib.util.module_from_spec(s);s.loader.exec_module(ar)
I,S=ar.I,ar.SCALE;iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True);ub=lambda x:I(x).upper()
Z=I(0)
def mn(a,b):return I(min(a.lo,b.lo),min(a.hi,b.hi),raw=True)
def add_err(x,e):return I(x.lo-e.hi,x.hi+e.hi,raw=True)
def det(a):return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
def inv3(a):
 d=det(a);assert d.lo>0 or d.hi<0
 out=[]
 for i in range(3):
  row=[]
  for j in range(3):
   rr=[k for k in range(3) if k!=j];cc=[k for k in range(3) if k!=i]
   row.append((-1)**(i+j)*(a[rr[0]][cc[0]]*a[rr[1]][cc[1]]-a[rr[0]][cc[1]]*a[rr[1]][cc[0]])/d)
  out.append(row)
 return out

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--analytic',type=Path,required=True);ap.add_argument('--real',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);aa=ap.parse_args();aa.out.mkdir(exist_ok=True,parents=True)
 hi=json.loads(aa.analytic.read_text());re=json.loads(aa.real.read_text());co=json.loads((base/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];old=json.loads((base/'run1/flux_border_certificate.json').read_text());aprx=json.loads((base/'data/border_approximants.json').read_text());old4=json.loads((base/'inputs/round04_certificate_original.json').read_text())
 q=iv(co['q']);rho=I('1.002');H=I('9.95');sigma=I('1e17');t=rho/(q*H);D=512;N=220;names=['Re_z','Im_z','u','forcing']
 hp=[I(1)];tp=[I(1)]
 for n in range(D+1):hp.append(hp[-1]/H);tp.append(tp[-1]*t)
 arrays={};err0={};errH={};ll={};yy={}
 for name in names:
  a=hi['current_true_phase'] if name=='forcing' else hi['current_full_source_columns'][name];b=re['current_true_phase'] if name=='forcing' else re['current_full_source_columns'][name];ma=list(map(int,a['midpoint_integers']));mb=list(map(int,b['midpoint_integers']));L=max(len(ma),len(mb));ma+=[0]*(L-len(ma));mb+=[0]*(L-len(mb))
  errH[name]=I(int(a['global_weighted_l1_error_integer'])+sum(map(abs,ma[D:])),raw=True)
  # Full real error about the ANALYTIC polynomial center, not a different polynomial.
  e=I(int(b['global_weighted_l1_error_integer']),raw=True)
  for n in range(L):e+=(I(ma[n],raw=True)*hp[n]-I(mb[n],raw=True)).ab()
  err0[name]=ub(e);arrays[name]=ma[:D];ll[name]=[I(0),I(0),I(0)];yy[name]=[I(0)]*(D-3)
 rows=[[F(1)],[F(0),F(1)]]
 for m in range(D):
  if m>=2:
   cur=[F(0)]*(m+1)
   for n,c in enumerate(rows[-1]):
    cur[n+1]+=2*c*F(n+1,2*n+1)
    if n:cur[n-1]+=2*c*F(n,2*n+1)
   for n,c in enumerate(rows[-2]):cur[n]-=c
   rows.append(cur)
  for name in names:
   gm=I(arrays[name][m] if m<len(arrays[name]) else 0,raw=True)
   if gm.lo==gm.hi==0:continue
   for l in range(1,min(2,m)+1):
    if rows[m][l]:ll[name][l]+=gm*I(rows[m][l])*hp[m]*q**(2-l)
   for l in range(3,m+1):
    if rows[m][l]:yy[name][l-3]+=gm*I(rows[m][l])*tp[l-3]*hp[m-l]/(q*H**3)
  if m%128==0:print('CONVERSION',m,flush=True)
 inverseG=iv(old4['full_high_pre_correction']['full_frozen_high_inverse_norm']);Cnorm=(2/(1-t)+7)/(q*H**3)
 adj=[[I(v) for v in row] for row in aprx['adjoints']];adje=[iv(v) for v in old['adjoint_functional_error_bounds']]
 B=[[I(0)]*3 for _ in range(3)];report={'scope':'Frozen complete geometry block, CURRENT exact source columns, exact amplitude row','current_geometric_DF_used':False,'whole_current_DF_invertibility':False,'column_real_errors':{},'column_analytic_errors':{},'complete_column_high_norms':{},'complete_projected_moments':{}}
 for k,name in enumerate(names):
  whole=ub(ar.maximum(*[x.ab() for x in yy[name]])+Cnorm*errH[name]);report['complete_column_high_norms'][name]=whole.dump();mom=[]
  for j in range(3):
   value=sum((adj[n][j]*yy[name][n]/rho**n for n in range(N)),Z)
   error=adje[j]*whole
   for n in range(N):
    l=n+3;ce=(2*l+1)*mn(err0[name]*(1/q)**(l-2),errH[name]/(q*H**3)*(1/(q*H))**n)
    error+=adj[n][j].ab()*ce
   moment=add_err(value,ub(error));mom.append(moment)
  if name=='forcing':
   rhs=[]
   for i,l in enumerate([1,2]):
    lowerr=(2*l+1)*q**(2-l)*mn(err0[name],errH[name]/H**l)
    rhs.append(sigma*(mom[i]-add_err(ll[name][l],ub(lowerr))))
   rhs.append(-mom[2])
   report['complete_actual_rhs']=[x.dump() for x in rhs]
   report['complete_actual_phase_high_norm']=whole.dump()
   report['complete_actual_phase_normalized_weighted_polynomial']=[x.dump() for x in yy[name]]
   report['complete_actual_phase_analytic_remainder']=errH[name].dump()
   print('COMPLETE_TRUE_RHS',[x.approx() for x in rhs],flush=True)
   continue
  for i,l in enumerate([1,2]):
   lowerr=(2*l+1)*q**(2-l)*mn(err0[name],errH[name]/H**l)
   residual=add_err(ll[name][l],ub(lowerr))-mom[i]
   B[i][k]=residual if k<2 else sigma*residual
  B[2][k]=mom[2]/sigma if k<2 else mom[2]
  report['column_real_errors'][name]=err0[name].dump();report['column_analytic_errors'][name]=errH[name].dump();report['complete_projected_moments'][name]=[x.dump() for x in mom]
  print('ERROR_PAIR',name,err0[name].approx(),errH[name].approx(),flush=True)
 print('HYBRID_MATRIX',[[x.approx() for x in row] for row in B],flush=True)
 dd=det(B);report['matrix']=[[x.dump() for x in row] for row in B];report['determinant']=dd.dump()
 print('HYBRID_DETERMINANT',dd.approx(),flush=True)
 oldinv=[[iv(x) for x in row] for row in old['border_inverse_enclosure']]
 ee=[[I(int(i==j))-sum((oldinv[i][k]*B[k][j] for k in range(3)),Z) for j in range(3)] for i in range(3)]
 en=ar.maximum(*[sum((x.ab() for x in row),Z) for row in ee])
 assert en.lo>I('1.1394').hi
 report['old_preconditioner_current_source_error_matrix']=[[x.dump() for x in row] for row in ee]
 report['old_preconditioner_current_source_error_norm']=en.dump()
 print('OLD_PRECONDITIONER_SOURCE_ERROR',en.approx(),flush=True)
 if dd.lo>0 or dd.hi<0:
  ib=inv3(B);nn=ub(ar.maximum(*[sum((x.ab() for x in row),Z) for row in ib]));report['inverse']=[[x.dump() for x in row] for row in ib];report['inverse_sup_norm']=nn.dump();report['certified_invertible']=True
  delta=[sum((ib[i][j]*rhs[j] for j in range(3)),Z) for i in range(3)]
  report['hybrid_complete_step_source_scaled_and_u']=[x.dump() for x in delta]
  print('INVERSE',nn.approx(),'DELTA',[x.approx() for x in delta],flush=True)
  oldpref=old4['full_high_pre_correction']['normalized_high_forcing_weighted_prefix']
  yd=ub(ar.maximum(*[(yy['forcing'][n]-(iv(oldpref[n]) if n<len(oldpref) else Z)).ab() for n in range(len(yy['forcing']))])+Cnorm*errH['forcing'])
  ev=ub(iv(old['complete_four_column_error_bounds'][3])+inverseG*yd)
  dphys=[delta[0].ab()/sigma,delta[1].ab()/sigma,delta[2].ab()]
  srcerr=ub(inverseG*sum((iv(report['complete_column_high_norms'][names[j]])*dphys[j] for j in range(3)),Z))
  er=ub(ev+srcerr)
  yapprox=[I(row[3]) for row in aprx['solutions']]
  known=ub(ar.maximum(*[x.ab()*rho**n for n,x in enumerate(yapprox)]))
  q0=1/(1-1/rho);q1=(1/rho)/(1-1/rho)**2;q2=(1/rho)*(1+1/rho)/(1-1/rho)**3
  cks=[ub(sum((x.ab()*(n**j if j else 1) for n,x in enumerate(yapprox)),Z)+er*ww) for j,ww in enumerate([q0,q1,q2])]
  report['complete_hybrid_inner_increment']={'weighted_X_rho_upper':ub(known+er).dump(),'error_from_original_finite_Y_approximant':er.dump(),'real_C0_C1_C2_bounds':[x.dump() for x in cks],'amplitude_increment_index_36':'EXACT_ZERO_BY_COMPLETE_BORDER_EQUATION'}
  print('COMPLETE_GEOMETRY_INCREMENT',(known+er).approx(),[x.approx() for x in cks],flush=True)
 else:report['certified_invertible']=False
 report['new_F_zero']=False;report['independent_audit']='NOT_RUN';report['local_RH_action']='NONE'
 (aa.out/'current_source_border_certificate.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
