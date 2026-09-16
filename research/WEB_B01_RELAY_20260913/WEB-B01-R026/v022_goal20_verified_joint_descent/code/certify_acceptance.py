from common import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True);assert args.out.resolve()==RUN.resolve(), 'Set GOAL20_RUN_DIR to --out'
P,CP=setup('9.92')
ep=json.loads((RUN/'endpoint_candidate_root.json').read_text());tr=json.loads((RUN/'true_endpoint_certificate.json').read_text());ac=json.loads((RUN/'whole_step_action_certificate.json').read_text());energy=json.loads((RUN/'rotated_energy_moments.json').read_text())
pp=lambda d:P(list(map(int,d['midpoint_integers'])),int(d['global_weighted_l1_error_integer']))
mo=pp(ac['current_true_m_polynomial_ball']);mn=pp(ep['balanced_phase_q_at_candidate_root']);neo=iv(ep['balanced_phase_q_error'])+iv(tr['balanced_phase_full_inner_correction_error']);du=iv(ep['source_du_dx_dy'][0])
oldlo=I(sum(map(abs,mo.a))-mo.e,raw=True);oldhi=mo.norm();newlo=I(sum(map(abs,mn.a))-mn.e,raw=True)-neo;newhi=mn.norm()+neo
oldc=(u*u+v*v).sqrt();newc=((u+du)*(u+du)+v*v).sqrt();F0lo=oldc*oldlo;F0hi=oldc*oldhi;F1lo=newc*newlo;F1hi=newc*newhi;ratio=ub(F1hi/F0lo)
assert newlo.lo>0 and F0lo.lo>0 and ratio.hi<I(1).lo
checks=[]
def upper(n,x,b):
 assert x.hi<I(b).lo,(n,x.approx(),b);checks.append({'name':n,'kind':'strict_upper','value':x.dump(),'rational_bound':b})
def lower(n,x,b):
 assert x.lo>I(b).hi,(n,x.approx(),b);checks.append({'name':n,'kind':'strict_lower','value':x.dump(),'rational_bound':b})
upper('complete_complex_trace_ratio',ratio,'.54179');lower('new_complete_complex_trace_norm',F1lo,'1.4830e-7');upper('new_complete_complex_trace_norm',F1hi,'1.6866e-7')
upper('phase_ratio',iv(tr['rigorous_full_phase_norm_ratio_upper']),'.37442');lower('new_phase_norm',iv(tr['new_full_phase_norm_lower']),'1.8584e-9');upper('new_phase_norm',iv(tr['new_full_phase_norm_upper']),'2.4770e-9')
upper('new_actual_root_norm',iv(tr['endpoint_actual_root_norm']),'2.370445e-10');upper('unit_energy_operator_bound',iv(energy['families']['unit_parameter_family']['whole_Dirichlet_bound_A_H']),'5091.222');upper('whole_Euler_remainder',iv(energy['whole_joint_Euler_remainder']),'4.247184e-17')
upper('whole_joint_phase_remainder',iv(ac['whole_joint_phase_Taylor_remainder_A_H']),'5.262e-11');lower('positive_remaining_geometry_action',iv(ac['remaining_geometry_action_A_H_lower']),'1.5356e-9');upper('positive_remaining_geometry_action',iv(ac['remaining_geometry_action_A_H_upper']),'2.7682e-9')
res={'campaign_id':'WEB-B01-GOAL20-20260915','campaign_round':9,'scope':'Actual full nonlinear endpoint, true inner correction, exact outer root, same fixed matching norm; a strict descent, NOT F=0 or repeatable contraction','H':'9.92','old_complete_complex_outer_trace_norm_lower':F0lo.dump(),'old_complete_complex_outer_trace_norm_upper':F0hi.dump(),'new_complete_complex_outer_trace_norm_lower':F1lo.dump(),'new_complete_complex_outer_trace_norm_upper':F1hi.dump(),'full_complex_outer_trace_norm_ratio_upper':ratio.dump(),'phase_norm_ratio_upper':tr['rigorous_full_phase_norm_ratio_upper'],'whole_joint_phase_remainder':ac['whole_joint_phase_Taylor_remainder_A_H'],'remaining_geometry_action_lower':ac['remaining_geometry_action_A_H_lower'],'checks':checks,'nonlinear_descent_step_certified':True,'new_outer_trace_exact_zero':False,'new_outer_trace_strictly_nonzero':True,'all_c_fin_zero':False,'complete_current_DF_inverse_certified':False,'repeatable_contraction_certified':False,'original_plane_wave_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
(args.out/'ACCEPTANCE.json').write_text(json.dumps(res,indent=2));print('FULL_F0',F0lo.approx(),F0hi.approx(),flush=True);print('FULL_F1',F1lo.approx(),F1hi.approx(),'RATIO',ratio.approx(),flush=True)
