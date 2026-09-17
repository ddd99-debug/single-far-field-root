#!/usr/bin/env python3
"""Finite 1024-node, finite-trial stationary row channel, NOT continuous Schur."""
from pathlib import Path
from fractions import Fraction as F
import argparse,hashlib,importlib.util,json,sys
from dyadic import R,C,I,from_record,rat,expc
from certify_outer_nodes import show,sha,cmat,upper
from merge_reflected_nodes import loadc
sys.set_int_max_str_digits(0)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--nodes',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();base=Path(__file__).resolve().parents[1]
 if a.out.exists() and any(a.out.iterdir()):raise ValueError('out must be empty')
 a.out.mkdir(parents=True,exist_ok=True);paths={};hs={}
 for fname in ['INPUT_FILES.json','ROW_INPUT_FILES.json']:
  for row in json.loads((base/fname).read_text())['files']:
   p=a.web_root/row['web_relative_path']
   if p.stat().st_size!=row['bytes'] or sha(p)!=row['sha256']:raise ValueError('changed input')
   paths[row['alias']]=p;hs[row['web_relative_path']]=row['sha256']
 ns=json.loads(a.nodes.read_text());hs['GENERATED/all_outer_nodes.json']=sha(a.nodes)
 if len(ns['all_nodes'])!=1024 or not all(ns['strict_gates'].values()):raise ValueError('node scope')
 sp=importlib.util.spec_from_file_location('original_scalar',paths['helper']);h=importlib.util.module_from_spec(sp);sys.modules[sp.name]=h;sp.loader.exec_module(h)
 old=cmat(paths['old_data']);xy=cmat(paths['old_nodes']);b5=json.loads(paths['b5raw'].read_text());src=b5['source_intervals']
 aa,b,alpha,beta=[from_record(src[k]) for k in ['a','b','alpha','beta']];ug=rat(b5['exact_projected_background_root']['source_centre']['u']);zg=b5['exact_projected_background_root']['source_centre'];v=R(F(1,10));u=R(ug);A=R('1.0003');H=R('9.92');Cabs=(u*u+v*v).sqrt();cp=(1+u/v)/(-alpha)
 B=A*b/aa;s=(B+R('1e-8')).upper();rad=F('3e-10');rlo=b.lower()-rad
 maxH=maxK=maxC=F(0);diffs=[];Hstored=Kstored=Mstored=F(0)
 for row in ns['all_nodes']:
  n=row['node'];e={k:loadc(x) for k,x in row['exact_projected_root_data_enclosures'].items()};w=xy[n][1].widen(rat(row['root_w_error_upper']));mu=(w+1/w)/2;P3=(5*mu**3-3*mu)/2
  mm,dd,hc,mr,tr=old[n][2:7]
  trueK=e['hc']*beta*P3+(e['hc']*e['mr']+e['transport'])/e['d']
  savedK=hc*beta*P3+(hc*mr+tr)/dd
  trueC=(trueK/alpha-beta*v*P3)*e['m'];savedC=(savedK/alpha-beta*v*P3)*mm
  dh=(e['hc']-hc).upperabs();dk=(trueK-savedK).upperabs();dc=(trueC-savedC).upperabs()
  maxH=max(maxH,dh);maxK=max(maxK,dk);maxC=max(maxC,dc)
  Hstored=max(Hstored,hc.upperabs());Kstored=max(Kstored,savedK.upperabs());Mstored=max(Mstored,mm.upperabs())
  diffs.append({'node':n,'H_error_upper':show(dh),'K_error_upper':show(dk),'source_coefficient_error_upper':show(dc),'exact_outer_projected_radial_lower':show(e['d'].lowerabs()),'stored_outer_projected_radial_lower':show(dd.lowerabs())})
 Rh,X,Y,xf=[h.readmat(paths[k]) for k in ['Rhat','X','Y','xf']]
 if (Rh.m,Rh.n,X.m,X.n,Y.m,Y.n,xf.m,xf.n)!=(259,259,256,259,256,259,256,1):raise ValueError('array layout')
 finite=json.loads(paths['finite'].read_text())
 for k,name in [('Rhat','schur_inverse.txt'),('X','schur_X.txt'),('Y','schur_Y.txt'),('xf','schur_xf.txt')]:
  if sha(paths[k])!=finite['input_sha256'][name]:raise ValueError('finite original binding '+k)
 weights=[8]*128+[1]*128+[10**6,100,10]
 U=[];rows=[]
 for i in range(259):
  low=sum(abs(t) for t in Rh.a[i][128:258]);high=sum(abs(sum(rr*yy for rr,yy in zip(Rh.a[i],Y.a[k]))) for k in range(128,256))
  U.append(F(low,Rh.den*weights[i])+F(high,Rh.den*Y.den*weights[i]))
 xsum=[F(1)]*128+[F(sum(weights[j]*abs(X.a[128+n][j]) for j in range(259)),X.den) for n in range(128)]
 ysum=[F(8)]*128+[F(sum(weights[j]*abs(X.a[n][j]) for j in range(259)),X.den) for n in range(128)]
 xfs=[F(0)]*128+[F(abs(xf.a[128+n][0]),xf.den) for n in range(128)]
 yfs=[F(0)]*128+[F(abs(xf.a[n][0]),xf.den) for n in range(128)]
 pa=[C(1),C(1)-I*aa];pb=[C(1),C(1)-I*b]
 for n in range(1,255):
  pa.append(pa[n]-aa*aa/F((2*n-1)*(2*n+1))*pa[n-1]);pb.append(pb[n]-b*b/F((2*n-1)*(2*n+1))*pb[n-1])
 delta=(2*expc(C(b+2*rad)).r*rad).upper();TP=TI=TPf=TIf=R(0);DVr=DVmu=DVrf=DVmf=R(0);modes=[]
 dR=rat(ns['node_coordinate_bounds']['root_radius']);dW=rat(ns['node_coordinate_bounds']['root_w']);dmu=upper((1+R(B.lower()-F('1e-8'))**-2).upper()*dW/2)
 # All n are retained: 0..255 is the support of the actual saved trials, not a PDE cutoff.
 for n in range(256):
  q=pb[n]/pa[n];ar=upper(q.r.upperabs()+delta);ai=upper(q.i.upperabs()+delta)
  pref=R(F(2*n+1,2)).sqrt()*(aa/R(rlo))*(aa*R(s)/(A*R(rlo)))**n
  pcoef=pref*(R(ar)+u/v*ai)/(-alpha);ycoef=pref*(u*u+v*v)/v*ai/(-alpha)
  icoef=pref*R(ai)/v;iycoef=pref*(R(ar)+u/v*ai)
  TP=TP+pcoef*xsum[n]+ycoef*ysum[n];TI=TI+icoef*xsum[n]+iycoef*ysum[n]
  TPf=TPf+pcoef*xfs[n]+ycoef*yfs[n];TIf=TIf+icoef*xfs[n]+iycoef*yfs[n]
  vv=pref*expc(C(b+2*rad)).r;vr=vv*(2+R(n+1)/rlo);vm=vv*F(n*(n+1),2)
  ww=R(xsum[n])+Cabs*ysum[n];wf=R(xfs[n])+Cabs*yfs[n]
  DVr=DVr+vr*ww;DVmu=DVmu+vm*ww;DVrf=DVrf+vr*wf;DVmf=DVmf+vm*wf
  modes.append({'mode':n,'full_reference_radial_ratio':q.dump(),'projected_x_trace_upper':show(pcoef.upper()),'projected_y_trace_upper':show(ycoef.upper()),'imag_x_trace_upper':show(icoef.upper()),'imag_y_trace_upper':show(iycoef.upper()),'weighted_absolute_x_coefficients':show(xsum[n]),'weighted_absolute_y_coefficients':show(ysum[n])})
 P3up=F(5,16)*(F(s)**3+F(s)**-3)+F(3,16)*(F(s)+F(s)**-1);Xmu=(F(s)+F(s)**-1)/2;Ymu=(F(s)-F(s)**-1)/2
 den=1-2*rad/rlo-rad**2*(1+12/rlo**2);J3=beta/R(den)
 phiplane=expc(C(b*Ymu+rad*(Xmu+Ymu))).r
 TP=TP+10**6*J3*rad*P3up/(-alpha)+R(F(110,10**17))*cp*phiplane
 TI=TI+R(F(110,10**17))*phiplane/v
 DVr=DVr+10**6*J3*P3up+R(F(110,10**17))*Xmu*phiplane
 DVmu=DVmu+10**6*J3*rad*(15*Xmu**2+3)/2+R(F(110,10**17))*(b+rad)*phiplane
 evalerr=upper(maxH*TI.upper()+maxK*TP.upper()+maxC*10**6)
 pos=(R(Hstored)/v+R(Kstored)*cp)*(DVr*dR+DVmu*dmu)
 deltaP=R((15*Xmu**2+3)/2)*dmu
 # The saved-data formula ultimately uses P3 at the saved node, not at the exact root node.
 polypos=beta*deltaP*(R(Hstored)*TP+(R(Hstored)/(-alpha)+v)*Mstored*10**6)
 polypos_rhs=beta*deltaP*R(Hstored)*TPf
 rhsbase=rat(ns['background_data_error_bounds']['g'])+maxH*TIf.upper()+maxK*TPf.upper()
 rhsp=(R(Hstored)/v+R(Kstored)*cp)*(DVrf*dR+DVmf*dmu)
 for i in range(259):
  e=upper(U[i]*evalerr);p=upper(U[i]*(pos.upper()+polypos.upper()));rhs=upper(U[i]*(rhsbase+rhsp.upper()+polypos_rhs.upper()))
  rows.append({'row':i,'exact_exterior_test_l1':show(U[i]),'sampled_background_data_channel_upper':show(e),'sampled_trial_node_position_channel_upper':show(p),'explicit_P3_node_coordinate_part_upper':show(upper(U[i]*polypos.upper())),'sampled_combined_channel_upper':show(upper(e+p)),'sampled_stationary_rhs_channel_upper':show(rhs)})
 maxdata=max(rat(r['sampled_background_data_channel_upper']) for r in rows);maxpos=max(rat(r['sampled_trial_node_position_channel_upper']) for r in rows);maxall=max(rat(r['sampled_combined_channel_upper']) for r in rows);maxrhs=max(rat(r['sampled_stationary_rhs_channel_upper']) for r in rows)
 gates={'all_background_denominators_nonzero':all(rat(x['stored_outer_projected_radial_lower'])>F('.9') and rat(x['exact_outer_projected_radial_lower'])>F('.9') for x in diffs),'auxiliary_radial_majorant_denominator_positive':den>0,'all_original_trial_columns_included':len(rows)==259,'finite_node_combined_allocation_0_01_met':maxall<F('.01')}
 o={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':6,'scope':'FINITE_1024_POINT_FIXED_TRIAL_BACKGROUND_AND_NODE_CHANNEL_NOT_CONTINUOUS_OPERATOR_NORM','input_sha256':hs,'node_multiplier_differences':diffs,'full_256_trial_mode_bounds':modes,'projected_trial_weighted_sum':show(TP.upper()),'imag_trial_weighted_sum':show(TI.upper()),'max_H_data_error':show(maxH),'max_K_data_error':show(maxK),'max_source_coefficient_data_error':show(maxC),'all259_rows':rows,'sampled_background_data_channel_upper':show(maxdata),'sampled_node_position_channel_upper':show(maxpos),'sampled_combined_channel_upper':show(maxall),'sampled_stationary_rhs_channel_upper':show(maxrhs),'strict_gates':gates,'continuous_Fourier_error_included':False,'old_trial_floating_arithmetic_included':False,'true_endpoint_to_background_root_transfer_included':False,'whole_physical_Schur_certified':False,'prior_0_232_budget_changed':False,'new_physical_F_zero':False,'publish_status':'PUBLISH_PENDING','local_RH_action':'NONE','independent_audit':'NOT_RUN'}
 (a.out/'node_data_channel.json').write_text(json.dumps(o,indent=2)+'\n')
 for k in ['sampled_background_data_channel_upper','sampled_node_position_channel_upper','sampled_combined_channel_upper','sampled_stationary_rhs_channel_upper']:print(k,o[k]['decimal_display'])
 print('allocation_0_01',gates['finite_node_combined_allocation_0_01_met'])
if __name__=='__main__':main()
