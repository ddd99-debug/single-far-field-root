#!/usr/bin/env python3
"""Re-solve the actual outer root on the joint shape/source path.
Transfer the complete Euler-field Taylor remainder to the complete reduced phase.
No finite positive-mode test is used as a zero criterion.
"""
from pathlib import Path
import argparse,json,importlib.util,math
ap=argparse.ArgumentParser();ap.add_argument('--r6',type=Path,required=True);ap.add_argument('--material',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
D=args.r6;R=D/'dependencies/WEB-B01-R026';base=R/'v018_goal20_flux_bordered_step'
def mod(name,p):
 s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ar=mod('ar',base/'inputs/interval_helpers_original.py');w=mod('w',R/'v017_goal20_paired_complex_correction/weighted_trace.py');w.setup(ar,'9.95');I,C,P,CP=ar.I,ar.C,w.P,w.CP
iv=lambda x:I(int(x['lo_integer']),int(x['hi_integer']),raw=True);ub=lambda x:I(x).upper();Z=I(0)
mat=json.loads(args.material.read_text());co=json.loads((base/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants'];can=json.loads((base/'inputs/candidate_M256_original.json').read_text());jc=json.loads((D/'run1/jac_H/current_source_jacobian_certificate.json').read_text())
al,be,q=[iv(co[x]) for x in ('alpha','beta','q')];u=I(can['unknowns'][64]);uc=I('1.545345');v=I('.1');du,dx,dy=[iv(x) for x in mat['joint_source_du_dx_dy']];du,dx,dy=du.ab(),dx.ab(),dy.ab();dz=dx+dy;H=iv(mat['H']);rad=iv(mat['output_radial_disk']);rad0=I('.01');Lu=(1+u.ab()/v)/(-al);Lunew=Lu+du/((-al)*v)
arr={};major={}
for name in ('current','b_inc','plane'):
 d=json.loads((D/f'run1/jac_H/{name}_assembled.json').read_text());arr[name]=[CP(P(list(map(int,x['r']['a'])),int(x['r']['e'])),P(list(map(int,x['i']['a'])),int(x['i']['e']))) for x in d['arrays']];major[name]=iv(d['major'])
J=len(arr['current'])-1;oldcorr=iv(jc['refined_same_root']['current_base_field_correction_A_H'])
def tail(M,rr,m):
 x=rr/rad0
 if m==0:return M*x**(J+1)/(1-x)
 if m==1:return M/rad0*x**J*((J+1)-J*x)/(1-x)**2
 return M/rad0**2*x**(J-1)*((J+1)*J/(1-x)+2*(J+1)*x/(1-x)**2+2*x*x/(1-x)**3)
def pn_bound(xs,M,rr,m):return ub(sum((xs[j].norm()*(math.factorial(j)//math.factorial(j-m))*rr**(j-m) for j in range(m,J+1)),Z)+tail(M,rr,m))
def small_radial(M,rr,m):return M*math.factorial(m)/rad**m/(1-rr/rad)**(m+1)
def oldcorr_bound(rr,m):return oldcorr*math.factorial(m)/rad0**m/(1-rr/rad0)**(m+1)
U=arr['current'];B=arr['b_inc'];Q=arr['plane'];PuU=[(x.r-x.i.scale(u/v)).scale(1/al) for x in U]
Q1u=[(B[j].r-B[j].i.scale(u/v)-U[j].i.scale(1/v)).scale(1/al) for j in range(J+1)];Q1x=[(x.r-x.i.scale(u/v)).scale(1/al) for x in Q];Q1y=[(-x.i-x.r.scale(u/v)).scale(1/al) for x in Q]
Mqu=(major['b_inc']*(1+u.ab()/v)+major['current']/v)/(-al);Mqz=Lu*major['plane']
hr=jc['refined_same_root'];hc=hr['candidate_center'];h0=ub(I(sum(abs(int(x)) for x in hc['midpoint_integers'])+int(hc['global_weighted_l1_error_integer']),raw=True)+iv(hr['candidate_error'])+iv(hr['actual_shift_upper']))
nu=iv(jc['true_radial_projection_minus_one_upper']);inv0=ub(1/(1-nu));E0=iv(mat['unit_parameter_family']['complete_Dirichlet_map']);EM=iv(mat['full_parameter_family']['complete_Dirichlet_map']);T=iv(mat['full_parameter_family']['parameter_radius']);r0=iv(mat['old_r0_bound']);e1=iv(mat['e1_bound']);Vg=iv(mat['Vfirst_external_bound']);Vcorr=ub(E0*e1+EM*r0/T);Rem=iv(mat['complete_joint_Euler_Taylor_remainder'])
# V1=A1-E0e1-E0prime*r0 is the whole true Euler derivative of the joint path.
def v1_bound(rr,m,part=None):
 geom=small_radial(Vg+Vcorr,rr,m)
 if part=='i':
  out=du*pn_bound([x.i for x in B],major['b_inc'],rr,m)+dx*pn_bound([x.i for x in Q],major['plane'],rr,m)+dy*pn_bound([x.r for x in Q],major['plane'],rr,m)
 else:
  out=du*(pn_bound([x.r for x in B],major['b_inc'],rr,m)+pn_bound([x.i for x in B],major['b_inc'],rr,m))+dz*(pn_bound([x.r for x in Q],major['plane'],rr,m)+pn_bound([x.i for x in Q],major['plane'],rr,m))
 return ub(geom+out)
def q1_bound(rr,m):return ub(Lu*small_radial(Vg+Vcorr,rr,m)+du*pn_bound(Q1u,Mqu,rr,m)+dx*pn_bound(Q1x,Mqz,rr,m)+dy*pn_bound(Q1y,Mqz,rr,m)+du/((-al)*v)*oldcorr_bound(rr,m))
def q2_bound(rr,m):return ub(Lunew*small_radial(Rem,rr,m)+du/((-al)*v)*v1_bound(rr,m,'i'))
def n0ss(rr):return ub(pn_bound(PuU,Lu*major['current'],rr,2)+Lu*oldcorr_bound(rr,2))
rootball=I('1e-7');rr=h0+rootball;assert rr.hi<rad.lo
q10=q1_bound(h0,0);q20=q2_bound(h0,0);lip=ub(inv0*(n0ss(rr)*rootball+q1_bound(rr,1)+q2_bound(rr,1)));selfmap=ub(inv0*(q10+q20)+lip*rootball);assert lip.hi<I('0.1').lo and selfmap.hi<rootball.lo
# Uniform roots for all real |t|<=1; complexification is the real two-component one.
location=ub(inv0*(q10+q20)/(1-lip));rr=h0+location
rootrem=ub(inv0*(n0ss(rr)*location*location/2+q1_bound(rr,1)*location+q2_bound(rr,0)))
Ui1=ub(pn_bound([x.i for x in U],major['current'],h0,1)+oldcorr_bound(h0,1));Ui1max=ub(pn_bound([x.i for x in U],major['current'],rr,1)+oldcorr_bound(rr,1));Ui2=ub(pn_bound([x.i for x in U],major['current'],rr,2)+oldcorr_bound(rr,2));Qi=ub(small_radial(Rem,rr,0));Ei=v1_bound(rr,0,'i');Eir=v1_bound(rr,1,'i')
mrem=ub((Ui1*rootrem+Ui2*location*location/2+Eir*location+Qi)/v);mchange=ub((Ui1max*location+Ei+Qi)/v)
p3=3*H/8+5*H**3/8;hc_norm=ub((-al)*v+be*v*(u-uc).ab()*p3);dh_norm=ub(be*v*du*p3);phase=ub(hc_norm*mrem+dh_norm*mchange)
rho_out=I('1.0003');t=rho_out/(q*H);assert t.hi<I(1).lo;nf=ub((2/(1-t)+7)/(q*H**3));high=ub(nf*phase)
res={'scope':'Complete joint shape/source outer-root Taylor remainder on the entire rank-one step; no zero accepted','arithmetic':'512-bit outward dyadic','outer_H':H.dump(),'inner_normalized_weight':rho_out.dump(),'current_root_norm':h0.dump(),'Euler_derivative_representation_error':Vcorr.dump(),'whole_Euler_remainder':Rem.dump(),'root_ball':rootball.dump(),'root_map_lipschitz':lip.dump(),'real_radial_projection_derivative_lower':((1-nu)*(1-lip)).dump(),'root_map_self_image':selfmap.dump(),'actual_root_location_bound':location.dump(),'root_linearization_remainder_bound':rootrem.dump(),'m_full_Taylor_remainder':mrem.dump(),'m_full_change':mchange.dump(),'Hc_norm':hc_norm.dump(),'delta_Hc_norm':dh_norm.dump(),'complete_joint_phase_Taylor_remainder_A_H':phase.dump(),'complete_normalized_high_Taylor_remainder':high.dump(),'all_mixed_terms_retained':True,'current_complete_DF_inverse_certified':False,'all_c_fin_zero':False,'new_F_zero':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
args.out.mkdir(parents=True,exist_ok=True);(args.out/'joint_outer_root_certificate.json').write_text(json.dumps(res,indent=2));print('ROOT_LOCATION',location.approx(),'LIP',lip.approx(),'ROOT_REMAINDER',rootrem.approx(),flush=True);print('COMPLETE_PHASE_REMAINDER',phase.approx(),'NORMALIZED_HIGH',high.approx(),flush=True)
