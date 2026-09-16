#!/usr/bin/env python3
"""Whole-domain certificate for the new joint material/root path, |t|<=1.
This is not a two-wall derivative inverse or a zero certificate.
"""
from pathlib import Path
import argparse,json,importlib.util
ap=argparse.ArgumentParser();ap.add_argument('--r6',type=Path,required=True);ap.add_argument('--material',type=Path,required=True);ap.add_argument('--root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
base=args.r6/'dependencies/WEB-B01-R026/v018_goal20_flux_bordered_step/inputs';sp=importlib.util.spec_from_file_location('ar',base/'interval_helpers_original.py');ar=importlib.util.module_from_spec(sp);sp.loader.exec_module(ar);I=ar.I;iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True);ub=lambda x:I(x).upper()
co=json.loads((base/'auxiliary_constants_certificate_original.json').read_text())['constants'];a,b,q,al,be=[iv(co[x]) for x in ['a','b','q','alpha','beta']];cand=json.loads((base/'candidate_M256_original.json').read_text());ma=json.loads(args.material.read_text());ro=json.loads(args.root.read_text());H=iv(ma['H']);s=iv(ma['s']);K=I('1.0003')/a;caux=I('.9999')*a;d0,d1,d2=[iv(x) for x in ma['unit_parameter_family']['family_d0_d1_d2']];h=iv(ro['current_root_norm'])+iv(ro['actual_root_location_bound'])
wminus=I('1.0003');wmrad=I('.00005');wmlo=wminus-wmrad;wmhi=wminus+wmrad;wplus=K*b;wprad=I('.000001');wplo=wplus-wprad;wphi=wplus+wprad
assert wmlo.lo>I(1).hi and wmhi.hi<s.lo and wphi.hi<H.lo
inner_self=ub(K*d0);inner_lip=ub(K*d1/wmlo);outer_self=ub(K*h)
# Cauchy derivative in the w annulus, retaining inverse Laurent powers.
def wder(M,R,r):
 t=R/H;v=1/(r*H)
 return M*(1/(R*(1-t))+v/(r*(1-v)**2))/2
outer_lip=ub(K*wder(h,wphi,wplo))
assert inner_self.hi<wmrad.lo and outer_self.hi<wprad.lo
assert inner_lip.hi<I(1).lo and outer_lip.hi<I(1).lo
Rmin=a-d0;assert caux.hi<Rmin.lo and (caux*K).lo>I(1).hi
# Normal square units: maxima of holomorphic derivatives follow from boundary circles.
muM=(s+1/s)/2;inner_mu_der=(d1+d2)/(2*s)
Jmin_inner=(a-d0)**2-(1+muM*muM)*inner_mu_der**2
muP=(wphi+1/wphi)/2;outer_mu_der=2*wder(h,wphi,wphi)/(1-(1/wphi)**2)
Jmin_outer=(b-h)**2-(1+muP*muP)*outer_mu_der**2
assert Jmin_inner.lo>I(0).hi and Jmin_outer.lo>I(0).hi
real_gap=b-h-(a+d0);assert real_gap.lo>I(0).hi
zR=I(cand['unknowns'][65])/I('1e17')+iv(ma['joint_source_du_dx_dy'][1]);assert zR.lo>I(0).hi
uu=I(cand['unknowns'][64]);duc=iv(ma['joint_source_du_dx_dy'][0]).ab();hc_lower=(-al)*I('.1')-be*I('.1')*((uu-I('1.545345')).ab()+duc);assert hc_lower.lo>0
res={'scope':'Joint rank-one step, all real |t|<=1: complete R025 geometric phase-domain inputs instantiated; no symbol or shape inverse claim','arithmetic':'512-bit outward dyadic','common_phase_level':K.dump(),'auxiliary_ball_radius':caux.dump(),'exp_auxiliary_width':(caux*K).dump(),'inner_w_center':wminus.dump(),'outer_w_center':wplus.dump(),'inner_w_disk_radius':wmrad.dump(),'outer_w_disk_radius':wprad.dump(),'inner_fixed_point_displacement':inner_self.dump(),'inner_fixed_point_lipschitz':inner_lip.dump(),'outer_fixed_point_displacement':outer_self.dump(),'outer_fixed_point_lipschitz':outer_lip.dump(),'inner_radius_min':Rmin.dump(),'real_wall_gap_lower':real_gap.dump(),'inner_normal_square_modulus_lower':Jmin_inner.dump(),'outer_normal_square_modulus_lower':Jmin_outer.dump(),'updated_Re_z_lower':zR.dump(),'negative_Hc_real_modulus_lower':hc_lower.dump(),'all_outer_phase_rows_zero':False,'full_current_DF_inverse_certified':False,'new_F_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
args.out.mkdir(parents=True,exist_ok=True);(args.out/'joint_phase_domain_certificate.json').write_text(json.dumps(res,indent=2));print('COMPLETE_PHASE_DOMAINS',inner_lip.approx(),outer_lip.approx(),'EXP_TAU',(caux*K).approx(),flush=True)
