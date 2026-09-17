#!/usr/bin/env python3
"""Join all exact-table basis tests to original blocks, then close the STATIONARY centre.
Full Schur feedback and nonlinear zero remain distinct, unaccepted mathematical objects.
"""
from common import *
import argparse

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--nodes-root',type=Path,required=True);ap.add_argument('--fourier-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ar=ap.parse_args();outdir(ar.out)
 p,hs=inputs(ar.web_root,['matrix','rhs','X','xf','Y','Rhat','L','B','C','Ahigh','finite','b5','b9','b11','b11_domain','b6rows','old_data','generator','fL','fH','Shat'])
 fin=load(p['finite']);bd=load(p['b11_domain']);parent=load(p['b11']);b6=load(p['b6rows']);b9=load(p['b9']);bind={}
 for k in ('X','xf','Y','Rhat','L','B','C','Ahigh','fL','fH','Shat'):
  if sha(p[k])!=fin['input_sha256'][p[k].name]:raise ValueError('original finite identity '+k)
  bind['finite_'+k]=True
 for k in ('X','xf','Y','Rhat','matrix','finite','b9'):
  rel=str(p[k].relative_to(ar.web_root))
  if parent['input_sha256'].get(rel)!=sha(p[k]):raise ValueError('round11 common-object binding '+k)
  bind['round11_'+k]=True
 for k in ('Rhat','X','Y','xf','old_data'):
  rel=str(p[k].relative_to(ar.web_root))
  if b6['input_sha256'].get(rel)!=sha(p[k]):raise ValueError('round06 table/test identity '+k)
  bind['round06_'+k]=True
 if parent['bounds_sha256']!=sha(p['b11_domain']):raise ValueError('round11 trial coefficients')
 # Check absolute trial column sums against the actual original X/xf, without rerunning a solve.
 X=rmat(p['X']);xf=[v[0] for v in rmat(p['xf'])];Rh=rmat(p['Rhat']);weights=[F(8)]*128+[F(1)]*128+[F(10**6),F(100),F(10)]
 if len(X)!=256 or any(len(v)!=259 for v in X) or len(xf)!=256:raise ValueError('trial shape')
 q=[F(0)]*515;qf=[F(0)]*515
 for n in range(128):q[n]=8;q[256+n]=1
 for n in range(128):
  q[128+n]=sum(weights[j]*abs(X[n][j]) for j in range(259));q[384+n]=sum(weights[j]*abs(X[128+n][j]) for j in range(259))
  qf[128+n]=abs(xf[n]);qf[384+n]=abs(xf[128+n])
 q[512:]=weights[256:]
 for j in range(515):
  if rat(bd['all515_weighted_absolute_trial_coefficients'][j])<q[j] or rat(bd['all515_xf_absolute_coefficients'][j])<qf[j]:raise ValueError('trial coefficient bound '+str(j))
 bind['all515_trial_majorants_validated']=True
 # Exact original machine/block identification, OUTER rows only.
 mat=[]
 with p['matrix'].open() as f:
  if tuple(map(int,next(f).split()))!=(771,771):raise ValueError('machine shape')
  for k in range(642):
   line=next(f)
   if k>=384:
    row=list(map(F,line.split()))
    if len(row)!=771:raise ValueError('machine row')
    mat.append(row)
 lowcols=list(range(128))+list(range(384,512))+[768,769,770];highcols=list(range(128,256))+list(range(512,640));count=0
 for alias,rr,cc in [('L',range(130),lowcols),('B',range(130),highcols),('C',range(130,258),lowcols),('Ahigh',range(130,258),highcols)]:
  block=rmat(p[alias])
  for kk,k in enumerate(rr):
   for j,c in enumerate(cc):
    if block[128+kk][j]!=mat[k][c]:raise ValueError('exact outer block identity '+alias)
    count+=1
  bind['exact_outer_entries_'+alias]=True
 # Bind the original full RHS to the exact finite feedback RHS selections.
 allrhs=[t[0] for t in rmat(p['rhs'])];fl=[t[0] for t in rmat(p['fL'])];fh0=[t[0] for t in rmat(p['fH'])]
 lowrows=list(range(128))+list(range(384,514))+[770];highrows=list(range(128,256))+list(range(514,642))
 if fl!=[allrhs[k] for k in lowrows] or fh0!=[allrhs[k] for k in highrows]:raise ValueError('exact original RHS low/high identification')
 bind['all515_finite_rhs_entries_identified']=True
 nh={};seen_labels=set();min_den=F(100);max_tail=F(0)
 for f in sorted(ar.nodes_root.glob('nodes_*/table_nodes.json')):
  ob=load(f);lo,hi=ob['label_range'];nh[str(f.relative_to(ar.nodes_root))]=sha(f)
  if ob['version']!=VERSION or len(ob['all_records'])!=hi-lo:raise ValueError('node binding')
  if seen_labels.intersection(range(lo,hi)):raise ValueError('duplicate label')
  seen_labels.update(range(lo,hi));min_den=min(min_den,rat(ob['minimum_saved_denominator']));max_tail=max(max_tail,rat(ob['maximum_phi3_tail']))
 if seen_labels!=set(range(1024)):raise ValueError('missing table labels')
 sums=[F(0)]*258;sumsf=[F(0)]*258;rhse=[F(0)]*258;seen=set();fh={};maxerr=F(0);maxrhs=F(0)
 for f in sorted(ar.fourier_root.glob('fourier_*/outer_table_fourier.json')):
  ob=load(f);lo,hi=ob['basis_range']
  if ob['version']!=VERSION or ob['node_block_sha256']!=nh:raise ValueError('Fourier binding')
  for j in range(lo,hi):
   if j in seen:raise ValueError('duplicate Fourier basis')
   seen.add(j)
  for k in range(258):
   sums[k]+=rat(ob['all258_weighted_trial_error_partial_sums'][k]);sumsf[k]+=rat(ob['all258_xf_operator_error_partial_sums'][k]);rhse[k]+=rat(ob['all258_recorded_RHS_error_sums'][k])
  maxerr=max(maxerr,rat(ob['maximum_primitive_operator_entry_error']));maxrhs=max(maxrhs,rat(ob['maximum_primitive_recorded_RHS_error']));fh[str(f.relative_to(ar.fourier_root))]=sha(f)
 if seen!=set(range(516)):raise ValueError('need515 operator bases and one recorded RHS')
 n=[rat(o['nu_upper']) for o in b9['all259_rankone_intervals_and_error_rows']];den=1-n[256]
 if den<=0:raise ArithmeticError('rankone denominator')
 invnu=rat(b9['exact_rankone_inverse_norm_upper']);Um=[rat(o['exact_exterior_test_l1']) for o in b6['all259_rows']]
 before=[U*max(sums) for U in Um];beforef=[U*max(rhse[k]+sumsf[k] for k in range(258)) for U in Um]
 # Separate finite arithmetic gate is inherited FOR ARRAYS ONLY and now joined to the physical centre.
 rnorm=max(sum(abs(x) for x in row) for row in Rh)
 array_error=rat(fin['saved_S_inverse_left_defect'])+rnorm*rat(fin['stationary_center_to_saved_S_inf'])
 scale=max(weights)/min(weights)
 array_weighted=scale*array_error
 array_after=invnu*array_weighted
 rows=[];after=[];afterf=[];known=[];total=[]
 for i in range(259):
  x=R(before[i]+n[i]*before[256]/den).upper();xf0=R(beforef[i]+n[i]*beforef[256]/den).upper()
  old=rat(parent['all259_center_and_RHS_rows'][i]['known_connected_after_rankone_including_inner_phase'])
  kk=R(old+x).upper();tt=R(kk+array_after).upper();after.append(x);afterf.append(xf0);known.append(kk);total.append(tt)
  rows.append({'row':i,'exact_exterior_test_l1':show(Um[i]),'new_table_machine_before_rankone':show(before[i]),'new_table_machine_after_rankone':show(x),'inherited_known_after_rankone':show(old),'known_connected_after_rankone_including_outer_machine':show(kk),'full_stationary_centre_defect_including_finite_arithmetic':show(tt),'new_table_RHS_after_rankone':show(xf0)})
 etac=max(total);margin=1-etac
 gates=[]
 def lt(name,x,y):
  ok=F(x)<F(y);gates.append({'name':name,'lhs':show(x),'rhs':show(y),'passed':ok})
  if not ok:raise ArithmeticError(name+': '+show(x)['decimal_display'])
 lt('new_outer_table_machine_channel_after_rankone',max(after),F(1,10**8))
 lt('complete_stationary_centre_defect_not_full_Schur',etac,F(458,1000))
 lt('positive_remaining_feedback_allocation',F(542,1000),margin)
 lt('all_saved_table_denominators',F(9,10),min_den)
 invstat=R(invnu/margin).upper(); lt('scaled_stationary_centre_inverse_norm',invstat,F(352,100))
 obj={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':12,'version':VERSION,
 'scope':'COMPLETE_PHYSICAL_STATIONARY259_CENTRE_ON_FIXED_TRIALS; NOT_SCHUR_OR_FULL_DF',
 'input_sha256':hs,'node_block_sha256':nh,'fourier_block_sha256':fh,'binding_checks':bind,'exact_outer_machine_block_entries_checked':count,
 'direct_table_labels':1024,'background_or_root_recomputed':False,'all258_weighted_operator_errors':[show(x) for x in sums],'all258_xf_operator_errors':[show(x) for x in sumsf],
 'all258_recorded_RHS_errors':[show(x) for x in rhse],'maximum_primitive_machine_operator_error':show(maxerr),'maximum_primitive_machine_RHS_error':show(maxrhs),
 'maximum_phi3_tail':show(max_tail),'minimum_table_denominator':show(min_den),
 'array_gate':{'Rhat_infinity_norm':show(rnorm),'saved_S_inverse_defect':fin['saved_S_inverse_left_defect'],'stationary_array_to_saved_S':fin['stationary_center_to_saved_S_inf'],
 'array_stationary_unweighted_defect':show(array_error),'finite_weight_condition_number':show(scale),'array_stationary_weighted_defect':show(array_weighted),'after_exact_rankone_upper':show(array_after)},
 'all259_center_and_RHS_rows':rows,'new_outer_machine_after_rankone':show(max(after)),'known_connected_after_rankone':show(max(known)),
 'complete_stationary_centre_defect':show(etac),'remaining_full_feedback_allocation':show(margin),'sufficient_complete_primal_dual_norm_product_budget':show(margin/F('22.318')),'scaled_stationary_centre_inverse_norm':show(invstat),
 'rankone_preconditioned_stationary_inverse_norm':show(R(1/margin).upper()),'new_stationary_table_RHS_after_rankone':show(max(afterf)),
 'maximum_row':total.index(etac),'strict_gates':gates,'all_listed_gates_pass':True,
 'actual_stationary_centre_invertible':True,'full_Schur_feedback_certified':False,'full_Schur_inverse_certified':False,'full_DF_inverse_certified':False,
 'new_F_zero':False,'all_c_fin_zero':False,'physical_point_updated':False,'nonlinear_zero_certified':False,'original_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE','publish_status':'PUBLISH_PENDING'}
 (ar.out/'outer_table_machine_certificate.json').write_text(json.dumps(obj,indent=2)+'\n')
 for key in ['new_outer_machine_after_rankone','complete_stationary_centre_defect','remaining_full_feedback_allocation','scaled_stationary_centre_inverse_norm','new_stationary_table_RHS_after_rankone','maximum_primitive_machine_operator_error']:
  print(key,obj[key]['decimal_display'])
 print('EXACT_OUTER_ARRAY_IDENTITIES',count);print('STRICT_GATES',len(gates));print('STATIONARY_CENTRE_ONLY_FULL_SCHUR_NONLINEAR_ZERO_NOT_CERTIFIED')
if __name__=='__main__':main()
