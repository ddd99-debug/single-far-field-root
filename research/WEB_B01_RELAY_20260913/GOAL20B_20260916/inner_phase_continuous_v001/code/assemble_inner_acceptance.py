#!/usr/bin/env python3
"""Complete fixed-trial inner-phase continuous-to-original-array inclusion.
The full high-feedback residual is a different object and is not certified here.
"""
from common import *
import argparse

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--bounds',type=Path,required=True);ap.add_argument('--nodes-root',type=Path,required=True);ap.add_argument('--fourier-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ar=ap.parse_args();outdir(ar.out)
 p,hs=inputs(ar.web_root,['matrix','inner_nodes','X','xf','Y','Rhat','L','B','C','Ahigh','finite','b1','b9','b10'])
 bd=load(ar.bounds);b1=load(p['b1']);b9=load(p['b9']);b10=load(p['b10']);finite=load(p['finite']);bind={}
 for alias in ['X','xf','Y','Rhat','L','B','C','Ahigh']:
  expected=finite['input_sha256'][p[alias].name]
  if sha(p[alias])!=expected:raise ValueError('finite parent byte binding')
  bind['finite_'+alias]=True
 for alias in ['X','Y','Rhat']:
  relative='research/WEB_B01_RELAY_20260913/'+str(p[alias].relative_to(ar.web_root))
  if b1['input_sha256'][relative]!=sha(p[alias]):raise ValueError('preconditioned test energy input mismatch')
  bind['continuous_test_energy_'+alias]=True
 # Bind the already accumulated budget to the very same rank-one and trial data.
 for alias in ['b9','X','xf','Rhat','matrix']:
  rel=str(p[alias].relative_to(ar.web_root));hp=b10['input_sha256'].get(rel,b10['input_sha256'].get('research/WEB_B01_RELAY_20260913/'+rel))
  if hp!=sha(p[alias]):raise ValueError('round10 common-object binding '+alias)
  bind['round10_'+alias]=True
 # Exact original machine entries in every inner sub-block, not merely file names.
 mat=[]
 with p['matrix'].open() as f:
  if tuple(map(int,next(f).split()))!=(771,771):raise ValueError('matrix shape')
  for k in range(256):
   row=list(map(F,next(f).split()))
   if len(row)!=771:raise ValueError('matrix row')
   mat.append(row)
 lowcols=list(range(128))+list(range(384,512))+[768,769,770]
 highcols=list(range(128,256))+list(range(512,640))
 count=0
 for alias,rows,cols in [('L',range(128),lowcols),('B',range(128),highcols),('C',range(128,256),lowcols),('Ahigh',range(128,256),highcols)]:
  block=rmat(p[alias])
  for kk,k in enumerate(rows):
   for j,c in enumerate(cols):
    if mat[k][c]!=block[kk][j]:raise ValueError('original physical finite block identification '+alias)
    count+=1
  bind['exact_inner_entries_'+alias]=True
 # Complete first-half coverage and exact coefficient-Schwarz reflection for the other labels.
 nh={};recs={};node_data={}
 for f in sorted(ar.nodes_root.glob('nodes_*/inner_nodes.json')):
  ob=load(f)
  if ob['version']!=VERSION or ob['bounds_sha256']!=sha(ar.bounds):raise ValueError('node binding')
  nh[str(f.relative_to(ar.nodes_root))]=sha(f)
  for rec in ob['all_records']:
   k=rec['label']
   if k in recs:raise ValueError('duplicate direct node')
   recs[k]=rec
 if set(recs)!=set(range(513)):raise ValueError('incomplete direct node set')
 er=max(rat(x['true_radial_node_error']) for x in recs.values());em=max(rat(x['true_angle_node_error']) for x in recs.values());ew=max(rat(x['true_phase_root_w_error']) for x in recs.values())
 reps=p['inner_nodes'];stored=cmat(reps);original_label_records=[];original_max_w=F(0);original_max_r=F(0)
 for k in range(1024):
  j=k if k<=512 else 1024-k
  dxr=F(0);dxw=F(0)
  if k>512:
   dxr=(C(*stored[k][0])-C(*stored[j][0]).conj()).upperabs();dxw=(C(*stored[k][1])-C(*stored[j][1]).conj()).upperabs()
  ewo=rat(recs[j]['true_phase_root_w_error'])+dxw;ero=rat(recs[j]['true_radial_node_error'])+dxr
  original_max_w=max(original_max_w,ewo);original_max_r=max(original_max_r,ero)
  original_label_records.append({'label':k,'direct_source_label':j,'original_saved_reflection_w_defect':show(dxw),'original_saved_reflection_r_defect':show(dxr),'original_saved_w_error_to_exact_root_upper':show(ewo),'original_saved_r_error_to_exact_root_upper':show(ero)})
 # Read every retained Fourier basis result exactly once.
 sums=[F(0)]*256;sumsf=[F(0)]*256;seen=set();fh={};primitive=F(0)
 for f in sorted(ar.fourier_root.glob('fourier_*/inner_fourier.json')):
  ob=load(f)
  if ob['version']!=VERSION or ob['bounds_sha256']!=sha(ar.bounds) or ob['node_block_sha256']!=nh:raise ValueError('Fourier evidence binding')
  lo,hi=ob['basis_range']
  for j in range(lo,hi):
   if j in seen:raise ValueError('duplicate Fourier basis')
   seen.add(j)
  for k in range(256):
   sums[k]+=rat(ob['all256_weighted_trial_coefficient_difference_partial_sums'][k]);sumsf[k]+=rat(ob['all256_xf_coefficient_difference_partial_sums'][k])
  primitive=max(primitive,rat(ob['max_retained_primitive_real_entry_error']));fh[str(f.relative_to(ar.fourier_root))]=sha(f)
 if seen!=set(range(515)):raise ValueError('incomplete retained basis set')
 data_l2=R(sum(x*x for x in sums)).sqrt().upper();data_l2f=R(sum(x*x for x in sumsf)).sqrt().upper()
 tr=bd['weighted_trial_bounds'];xf=bd['xf_bounds']
 pos=R(er*rat(tr['inner_function_radial'])+em*rat(tr['inner_function_angle'])).upper()
 posf=R(er*rat(xf['inner_function_radial'])+em*rat(xf['inner_function_angle'])).upper()
 nu=[rat(x['nu_upper']) for x in b9['all259_rankone_intervals_and_error_rows']];den=1-nu[256]
 if den<=0:raise ArithmeticError('rank-one denominator not previously certified')
 before=[];beforef=[];components=[]
 for i in range(259):
  rr=bd['all259_preconditioned_quadrature_rows'][i];Pi=rat(rr['inner_test_l2_upper']);quad=rat(rr['full_two_sided_quadrature_upper']);quadf=rat(rr['xf_two_sided_quadrature_upper'])
  dat=Pi*data_l2;node=16*Pi*pos;total=quad+dat+node
  tf=quadf+Pi*data_l2f+16*Pi*posf
  before.append(total);beforef.append(tf);components.append((quad,dat,node))
 after=[];afterf=[];known=[];rows=[]
 for i in range(259):
  new=R(before[i]+nu[i]*before[256]/den).upper();newf=R(beforef[i]+nu[i]*beforef[256]/den).upper()
  old=rat(b10['all259_preconditioned_channel_rows'][i]['known_connected_channels_after_inverse_including_new_amplitude']);cum=R(old+new).upper()
  after.append(new);afterf.append(newf);known.append(cum)
  rows.append({'row':i,'complete_quadrature_before_rankone':show(components[i][0]),'complete_function_FFT_to_machine_before_rankone':show(components[i][1]),'node_geometry_before_rankone':show(components[i][2]),
   'new_inner_continuous_channel_before_rankone':show(before[i]),'new_inner_continuous_channel_after_rankone':show(new),'inherited_known_after_rankone':show(old),'known_connected_after_rankone_including_inner_phase':show(cum),
   'new_inner_rhs_before_rankone':show(beforef[i]),'new_inner_rhs_after_rankone':show(newf)})
 gates=[]
 def lt(name,x,y):
  ok=F(x)<F(y);gates.append({'name':name,'lhs':show(x),'rhs':show(y),'passed':ok})
  if not ok:raise ArithmeticError(name)
 lt('complete_inner_phase_channel_all259_after_rankone',max(after),F(1,10**8))
 lt('known_connected_not_total_below_point46',max(known),F(46,100))
 lt('all_original_saved_inner_w_labels_recovered',original_max_w,F(1,10**29))
 lt('all_original_saved_inner_r_labels_recovered',original_max_r,F(1,10**29))
 lt('old_rankone_denominator_remains_positive',0,den)
 obj={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':11,'version':VERSION,
 'scope':'ALL_ORIGINAL259_STATIONARY_TRIALS_AND_XF_INNER_PHASE_CONTINUOUS_TO_ORIGINAL_MACHINE_ROW; NOT_FULL_HIGH_FEEDBACK',
 'input_sha256':hs,'bounds_sha256':sha(ar.bounds),'node_block_sha256':nh,'fourier_block_sha256':fh,'exact_binding_checks':bind,'exact_machine_subblock_entries_checked':count,
 'direct_complete_labels':513,'Schwarz_completed_labels':511,'full_original_stored_label_root_errors':original_label_records,
 'maximum_symmetric_representative_w_error':show(ew),'maximum_symmetric_representative_r_error':show(er),'maximum_symmetric_representative_mu_error':show(em),
 'maximum_original_saved_w_error':show(original_max_w),'maximum_original_saved_r_error':show(original_max_r),
 'all256_weighted_trial_machine_coefficient_error_sums':[show(x) for x in sums],'all256_xf_machine_coefficient_error_sums':[show(x) for x in sumsf],
 'weighted_continuous_function_to_machine_coefficient_l2':show(data_l2),'xf_continuous_function_to_machine_coefficient_l2':show(data_l2f),
 'maximum_primitive_retained_machine_entry_error':show(primitive),'weighted_node_geometry_function_error':show(pos),'xf_node_geometry_function_error':show(posf),
 'all259_center_and_RHS_rows':rows,'new_inner_phase_channel_before_rankone':show(max(before)),'new_inner_phase_channel_after_rankone':show(max(after)),
 'known_connected_channels_after_rankone':show(max(known)),'new_stationary_inner_rhs_after_rankone':show(max(afterf)),
 'new_channel_maximizing_row':after.index(max(after)),'known_channel_maximizing_row':known.index(max(known)),
 'strict_gates':gates,'all_listed_gates_pass':True,'inner_finite_trial_continuous_machine_interface_certified':True,
 'inner_arbitrary_high_input_feedback_certified':False,'outer_remaining_machine_evaluation_certified':False,'full_continuous_feedback_certified':False,'full_Schur_inverse_certified':False,
 'nonlinear_zero_certified':False,'new_F_zero':False,'all_c_fin_zero':False,'physical_point_updated':False,'original_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE','publish_status':'PUBLISH_PENDING'}
 (ar.out/'inner_phase_continuous_certificate.json').write_text(json.dumps(obj,indent=2)+'\n')
 for k in ['new_inner_phase_channel_before_rankone','new_inner_phase_channel_after_rankone','known_connected_channels_after_rankone','new_stationary_inner_rhs_after_rankone','maximum_original_saved_w_error','maximum_original_saved_r_error','maximum_primitive_retained_machine_entry_error']:
  print(k,show(rat(obj[k]))['decimal_display'])
 print('EXACT_ORIGINAL_ARRAY_ENTRY_IDENTITIES',count);print('STRICT_GATES',len(gates))
if __name__=='__main__':main()
