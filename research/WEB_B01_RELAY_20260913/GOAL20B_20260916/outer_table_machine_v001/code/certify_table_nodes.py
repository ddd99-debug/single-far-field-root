#!/usr/bin/env python3
"""Exact-table implementation, all fixed trial modes. No physical root/background rerun.
Each saved complex target and all saved background scalars are kept exactly.
Both analytic Schwarz partners are evaluated independently at each of1024 targets.
"""
from common import *
import argparse

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--start',type=int,required=True);ap.add_argument('--count',type=int,required=True);ar=ap.parse_args();outdir(ar.out)
 if not 0<=ar.start<ar.start+ar.count<=1024:raise ValueError('node range')
 p,hs=inputs(ar.web_root,['generator','old_data','b5'])
 gen=list(map(F,p['generator'].read_text().split()))
 if len(gen)!=519:raise ValueError('generator shape')
 par=load(p['b5']);src=par['source_intervals'];a,b,alpha,beta=[from_record(src[k]) for k in ('a','b','alpha','beta')]
 ug=gen[4];u=R(ug);v=R(F(1,10));A=R('1.0003')
 if rat(par['exact_projected_background_root']['source_centre']['u'])!=ug:raise ValueError('saved source binding')
 data=cmat(p['old_data'])
 if len(data)!=1024 or any(len(r)!=8 for r in data):raise ValueError('table shape')
 # Finite normalized Hankel polynomials at real a; their exact nonvanishing
 # follows from the inherited real sum-of-squares identity, and all computed boxes also exclude zero.
 wa=[C(1),C(1)-I*a]
 for n in range(1,255):wa.append(wa[n]-a*a*wa[n-1]/((2*n-1)*(2*n+1)))
 inva=[C(1)/z for z in wa];invam=[z.conj() for z in inva]
 norms=[R(F(2*n+1,2)).sqrt() for n in range(256)]
 # Exact auxiliary phi3 around original b, plus ALL omitted terms.
 ph=phi_coeff(3,b,25);delta=R(F(1,100));rl=b-delta
 major=delta/(1-2*delta/rl-delta*delta*(1+12/(rl*rl)))
 ph=[beta*t for t in ph]; major=R(beta.upperabs())*major
 records=[];values=[];mn_den=None;max_tail=F(0)
 for label in range(ar.start,ar.start+ar.count):
  rr,ww,m,d,hc,mr,tr,gg=[C(*t) for t in data[label]]
  dd=rr-b
  if dd.upperabs()>=F(3,10**10):raise ArithmeticError('saved radius leaves certified table tube')
  dl=d.lowerabs()
  if dl<=F(9,10):raise ArithmeticError('saved table denominator')
  mn_den=dl if mn_den is None else min(mn_den,dl)
  mu=(ww+1/ww)/2; P3=(5*mu**3-3*mu)/2
  K=hc*beta*P3+(hc*mr+tr)/d
  Cs=(K/alpha-beta*v*P3)*m
  srp=[C(1),C(1)-I*rr];srm=[C(1),C(1)+I*rr]
  lp=[C(1),(1+ww**-2)/2]; w2=ww**-2; mw=(1+w2)/2
  for n in range(1,255):
   srp.append(srp[n]-rr*rr*srp[n-1]/((2*n-1)*(2*n+1)))
   srm.append(srm[n]-rr*rr*srm[n-1]/((2*n-1)*(2*n+1)))
   lp.append(((2*n+1)*mw*lp[n]-n*w2*lp[n-1])/(n+1))
  ep=expc(I*dd);em=expc(-I*dd); fac=a/rr;step=a*ww/(A*rr)
  gy=[];gx=[]
  for n in range(256):
   common=fac*norms[n]*lp[n]
   pp=common*ep*srp[n]*inva[n];pm=common*em*srm[n]*invam[n]
   re=(pp+pm)/2;im=(pp-pm)/(2*I)
   px=(re-u*im/v)/alpha;ix=im/v
   py=-(u*u+v*v)*im/(v*alpha);iy=re+u*im/v
   gx.append(hc*ix-K*px);gy.append(hc*iy-K*py)
   fac=fac*step
  # Auxiliary real-coefficient function has Im_# identically0, even at complex targets.
  phival=C(0)
  for cc in reversed(ph):phival=phival*dd+cc
  tau=R(dd.upperabs())/delta
  tail=(major*tau**26/(1-tau)).upper();max_tail=max(max_tail,tail)
  phival=phival.widen(tail)
  gu=-K*(phival*P3/alpha)+Cs
  pe=expc(I*rr*mu)/10**17;pem=expc(-I*rr*mu)/10**17
  def G_probe(vp,vm):
   re=(vp+vm)/2;im=(vp-vm)/(2*I)
   return hc*(im/v)-K*((re-u*im/v)/alpha)
  gxi=G_probe(pe,pem);geta=G_probe(I*pe,-I*pem)
  val=gy+gx+[gu,gxi,geta,-gg] # last column is the recorded phase RHS, not a new physical residual
  values.append([scaled_dump(t,192) for t in val])
  records.append({'label':label,'saved_r':rr.dump(),'saved_w':ww.dump(),'exact_P3':P3.dump(),'table_K':K.dump(),'table_source_C':Cs.dump(),'saved_denominator_modulus_lower':show(dl),'phi3_complete_value_tail':show(tail)})
  if (label+1)%16==0:print('EXACT_TABLE_TRIAL_LABEL',label+1,flush=True)
 obj={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':12,'version':VERSION,'scope':'EXACT_TABLE_ALL_FIXED_TRIALS_ONLY','input_sha256':hs,
 'field_bits':BITS,'stored_value_bits':192,'label_range':[ar.start,ar.start+ar.count],
 'basis_order':'y0..255,x0..255,dotu,dotxi,doteta,recorded_negative_g_RHS',
 'all_records':records,'all_complete_basis_values':values,'minimum_saved_denominator':show(mn_den),'maximum_phi3_tail':show(max_tail),
 'field_modes':256,'mode_support_is_trial_definition':True,'background_table_recomputed':False,'root_nodes_recomputed':False,'physical_update':False,'independent_audit':'NOT_RUN'}
 (ar.out/'table_nodes.json').write_text(json.dumps(obj,separators=(',',':'))+'\n')
 print('COMPLETED_LABELS',ar.count);print('TABLE_DENOMINATOR_LOWER',show(mn_den)['decimal_display'])
if __name__=='__main__':main()
