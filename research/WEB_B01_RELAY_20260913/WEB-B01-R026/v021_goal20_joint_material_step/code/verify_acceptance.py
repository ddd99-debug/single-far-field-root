#!/usr/bin/env python3
"""Strict scalar gates, applied AFTER complete parent/array computations."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,hashlib
ap=argparse.ArgumentParser();ap.add_argument('--run',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
files={'step':'reconstruction/joint_step_reconstruction.json','material':'joint_material/joint_material_certificate.json','root':'joint_root/joint_outer_root_certificate.json','domains':'phase_domains/joint_phase_domain_certificate.json'};d={k:json.loads((args.run/v).read_text()) for k,v in files.items()};checks=[]
def bound(x):return F(int(x['lo_integer']),2**x['binary_scale']),F(int(x['hi_integer']),2**x['binary_scale'])
def upper(name,x,c):
 lo,hi=bound(x);assert hi<F(c);checks.append({'gate':name,'relation':'<','limit':c,'pass':True})
def lower(name,x,c):
 lo,hi=bound(x);assert lo>F(c);checks.append({'gate':name,'relation':'>','limit':c,'pass':True})
upper('whole_geometry_tail',d['step']['geometry_entire_error_Xrho'],'1.748e-23')
for j,c in enumerate(['7.313e-10','5.397e-8','4.072e-6']):upper('real_geometry_derivative_'+str(j),d['step']['rotation_bounds']['1'][j],c)
upper('material_full_operator_contraction',d['material']['full_parameter_family']['boundary_contraction'],'.867167')
upper('material_complete_map',d['material']['full_parameter_family']['complete_Dirichlet_map'],'8706000')
for k,c in [('e1_bound','3.478e-17'),('e2_bound','6.814e-24'),('third_material_trace_remainder_r3','8.800e-25'),('complete_joint_Euler_Taylor_remainder','2.961e-13')]:upper(k,d['material'][k],c)
for k,c in [('actual_root_location_bound','4.954e-8'),('root_map_lipschitz','.000497'),('root_linearization_remainder_bound','4.855e-11'),('complete_joint_phase_Taylor_remainder_A_H','5.596e-8'),('complete_normalized_high_Taylor_remainder','5.047e-6')]:upper(k,d['root'][k],c)
lower('real_root_monotonicity',d['root']['real_radial_projection_derivative_lower'],'0')
upper('inner_phase_lipschitz',d['domains']['inner_fixed_point_lipschitz'],'.000820');upper('outer_phase_lipschitz',d['domains']['outer_fixed_point_lipschitz'],'.000016')
for k,c in [('exp_auxiliary_width','1'),('real_wall_gap_lower','0'),('inner_normal_square_modulus_lower','0'),('outer_normal_square_modulus_lower','0'),('negative_Hc_real_modulus_lower','0'),('updated_Re_z_lower','0')]:lower(k,d['domains'][k],c)
res={'campaign_id':'WEB-B01-GOAL20-20260915','campaign_round':8,'status':'PARTIAL_RESULT_GATES_PASS','files':{v:hashlib.sha256((args.run/v).read_bytes()).hexdigest() for v in files.values()},'checks':checks,'all_c_fin_zero':False,'full_current_DF_inverse_certified':False,'new_F_zero':False,'nonlinear_contraction_certified':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'};args.out.parent.mkdir(parents=True,exist_ok=True);args.out.write_text(json.dumps(res,indent=2));print('COMPLETE_PARTIAL_RESULT_GATES',len(checks),'PASS; NO F=0 CLAIM')
