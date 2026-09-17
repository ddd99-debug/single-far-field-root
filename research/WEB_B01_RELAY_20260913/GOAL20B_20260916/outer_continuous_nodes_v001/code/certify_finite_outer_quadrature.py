#!/usr/bin/env python3
"""A wider domain for the OLD finite background root only, and finite-trial quadrature.
Does not enlarge the unknown physical endpoint's domain or an infinite-input node operator.
"""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,sys
from dyadic import R,C,I,from_record,rat,expc
from certify_outer_nodes import cmat,show,sha,upper,phi_coeff
sys.set_int_max_str_digits(0)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--row-certificate',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();base=Path(__file__).resolve().parents[1]
 if a.out.exists() and any(a.out.iterdir()):raise ValueError('out must be empty')
 a.out.mkdir(parents=True,exist_ok=True);paths={};hs={}
 for fn in ['INPUT_FILES.json','ROW_INPUT_FILES.json']:
  for rec in json.loads((base/fn).read_text())['files']:
   pp=a.web_root/rec['web_relative_path']
   if sha(pp)!=rec['sha256'] or pp.stat().st_size!=rec['bytes']:raise ValueError('changed dependency')
   paths[rec['alias']]=pp;hs[rec['web_relative_path']]=rec['sha256']
 rows=json.loads(a.row_certificate.read_text());hs['GENERATED/node_data_channel.json']=sha(a.row_certificate)
 p5=json.loads(paths['b5raw'].read_text());src=p5['source_intervals'];aa,b,al,be=[from_record(src[k]) for k in ['a','b','alpha','beta']]
 centre=p5['exact_projected_background_root']['source_centre'];u=R(rat(centre['u']));z=C(rat(centre['z_real']),rat(centre['z_imag']));v=R('.1');c=C(u,v);ca=(u*u+v*v).sqrt();cp=(1+u/v)/(-al)
 sc=cmat(paths['source192']);tc=[q[0]+c*q[1]+z*q[2] for q in sc]
 H=R('10.7');Rball=F('2e-7');disk=F('0.01');A=R('1.0003');K=A/aa;B=K*b;N=256;Q=1024
 pa=[C(1),C(1)-I*aa];pb=[C(1),C(1)-I*b]
 for n in range(1,N):
  pa.append(pa[n]-aa*aa/F((2*n-1)*(2*n+1))*pa[n-1]);pb.append(pb[n]-b*b/F((2*n-1)*(2*n+1))*pb[n-1])
 jweighted=[];pref=R(1)
 for n in range(N+1):
  term=pref;total=term
  for k in range(128):
   term=-term*b*b/F(2*(k+1)*(2*n+2*k+3));total=total+term
  nextabs=(R(term.upperabs())*b*b/F(2*129*(2*n+259))).upper()
  ratio=(b*b/F(2*130*(2*n+261))).upper()
  total=total.widen(nextabs/(1-ratio));jweighted.append(total)
  pref=pref*b*H/(2*n+3)
 f0=f1=i0=R(0);coefs=[]
 for n in range(N):
  pn=(I**n)*z*(2*n+1);a0=pn*jweighted[n];a1=pn*(R(n)/b*jweighted[n]-jweighted[n+1]/H)
  if n<192:
   pr=R(F(2*n+1,2)).sqrt()*(aa/b)*(aa*H/(A*b))**n
   q=pb[n]/pa[n]
   qr=(b/F(2*n-1)*pb[n-1]/pa[n]) if n else I
   a0=a0+tc[n]*pr*q;a1=a1+tc[n]*pr*(qr-(n+1)/b*q)
  pp0=(a0.r-u/v*a0.i)/al;pp1=(a1.r-u/v*a1.i)/al
  f0=f0+R(pp0.upperabs());f1=f1+R(pp1.upperabs());i0=i0+R(a0.i.upperabs())/v
  coefs.append({'mode':n,'H_weighted_P_at_b':pp0.dump(),'H_weighted_P_radial_correction_at_b':pp1.dump(),'H_weighted_I_at_b':(a0.i/v).dump()})
 # Entire n>=N plane tail: geometric bounds on positive complete spherical-Bessel series.
 pn=R(1)
 for n in range(N):pn=pn*b*H/(2*n+3)
 t=(b*H/(2*N+3)).upper();ex=1/(1-(b*b/(2*(2*N+3))).upper())
 s0=F(1)/(1-t);s1=t/(1-t)**2;s2=t*(1+t)/(1-t)**3
 tail0=upper(cp.upper()*z.upperabs()*pn.upper()*ex*((2*N+1)*s0+2*s1))
 d0=F(N)/b.lower()+b.upper()/F(2*N+3);d1=1/b.lower()
 tail1=upper(cp.upper()*z.upperabs()*pn.upper()*ex*((2*N+1)*d0*s0+(2*d0+(2*N+1)*d1)*s1+2*d1*s2))
 tailI=upper(z.upperabs()/F(1,10)*pn.upper()*ex*((2*N+1)*s0+2*s1))
 f0=f0+tail0;f1=f1+tail1;i0=i0+tailI
 # Complete radial Cauchy bounds on A_H. Only the explicit background is extended.
 mb=R(0)
 for n,tt in enumerate(tc):
  pr=R(F(2*n+1,2)).sqrt()*(aa/(b-disk))*(aa*H/(A*(b-disk)))**n
  mb=mb+R(tt.upperabs())*pr*expc(C(b+2*disk)).r
 rho=R(11);plane=expc(C(b*(rho-1/rho)/2)).r*(1+2*H/(rho-H))*expc(C(disk*H)).r
 P3H=F(5,8)*H**3+F(3,8)*H;aux0=b/(b-disk)*disk*expc(C(disk)).r
 den=1-2*disk/(b-disk)-disk**2*(1+12/(b-disk)**2)
 Mp=aux0+cp*(mb+R(z.upperabs())*plane)
 Mi=be*disk/den*P3H+(mb+R(z.upperabs())*plane)/v
 qroot=f1+2*Mp/(disk-Rball)**2*Rball
 selfb=f0+qroot*Rball
 rminus=F(1,2);rplus=F(107,100);phaseball=F('0.001');cw=F('.04')
 wlo=(B*rminus-phaseball).lower();whi=(B*rplus+phaseball).upper()
 lip=(K*rplus*Rball/cw).upper();phaseimage=(K*rplus*Rball).upper()
 mnorm=i0+Mi*Rball/(disk-Rball);ib=Mi/(disk-Rball)
 hc=(-al)*v+be*v*R(abs(F('1.545345')-rat(centre['u'])))*P3H
 gnorm=hc*mnorm
 hmu=2*R(Rball)/(cw*(1-R(wlo)**-2))
 chiden=b-Rball-(R(whi)+1/R(wlo))/2*hmu
 chi=(R(whi)+1/R(wlo))/2/chiden
 gp=2*gnorm/(cw*(1-R(wlo)**-2))
 dmin=1-qroot
 Kmax=(hc*ib+chi*gp)/dmin
 Cmax=(Kmax/(-al)+be*v*P3H)*mnorm
 Vsum=R(0);Vxf=R(0)
 xf_tokens=paths['xf'].read_text().split();xf_values=[F(q) for q in xf_tokens[2:]]
 if tuple(map(int,xf_tokens[:2]))!=(256,1):raise ValueError('xf shape')
 for rec in rows['full_256_trial_mode_bounds']:
  n=rec['mode'];pr=R(F(2*n+1,2)).sqrt()*(aa/(b-Rball))*(aa*R(whi)/(A*(b-Rball)))**n
  cc=rat(rec['weighted_absolute_x_coefficients'])+ca*rat(rec['weighted_absolute_y_coefficients'])
  Vsum=Vsum+pr*expc(C(b+2*Rball)).r*cc
  if n>=128:Vxf=Vxf+pr*expc(C(b+2*Rball)).r*(abs(xf_values[n])+ca*abs(xf_values[n-128]))
 den3=1-2*Rball/(b-Rball)-Rball**2*(1+12/(b-Rball)**2)
 planet=expc(C(b*(H-1/H)/2+Rball*(H+1/H)/2)).r
 Vsum=Vsum+10**6*be*Rball/den3*P3H+R(F(110,10**17))*planet
 Gsum=(hc/v+Kmax*cp)*Vsum+Cmax*10**6
 umax=max(rat(r['exact_exterior_test_l1']) for r in rows['all259_rows'])
 tp=rplus**(-Q);tm=rminus**Q;alias=tp/(1-tp)+rminus**(-258)*tm/(1-tm)
 eq=upper(umax*Gsum.upper()*alias)
 combined=upper(eq+rat(rows['sampled_combined_channel_upper']))
 # The RHS's phase component uses g; the xf-node action already remains separated.
 qg=upper(umax*gnorm.upper()*alias)
 rhsquad=upper(umax*(gnorm+(hc/v+Kmax*cp)*Vxf).upper()*alias)
 rhstotal=upper(rhsquad+rat(rows['sampled_stationary_rhs_channel_upper']))
 gates={
 'new_finite_background_root_self_maps':selfb.upper()<Rball,
 'new_finite_background_root_contraction':qroot.upper()<F('.1'),
 'w_annulus_above_unit':wlo>1,
 'outer_Cauchy_disks_in_A_10_7':whi+cw<H.lower(),
 'inner_Cauchy_disks_in_A_10_7':wlo-cw>1/H.lower(),
 'whole_phase_annulus_maps_to_ball':phaseimage<phaseball,
 'whole_phase_annulus_contraction':lip<F('.01'),
 'moving_output_denominator':chiden.lower()>0,
 'projected_radial_denominator':dmin.lower()>0,
 'continuous_finite_trial_quadrature_allocation_1e_minus4':eq<F('1e-4'),
 'combined_outer_evaluation_allocation_0_01':combined<F('.01')}
 o={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':6,'scope':'CONTINUOUS_OUTER_PHASE_OF_FIXED_FINITE_TRIALS_AT_OLD192_PROJECTED_ROOT_ONLY','input_sha256':hs,'H_extension':show(H.upper()),'extension_is_only_for_explicit_finite_background_root':True,'all256_weighted_coefficients_at_b':coefs,'complete_plane_tail_P':show(tail0),'complete_plane_tail_P_radial':show(tail1),'whole_projected_value_at_b_upper':show(f0.upper()),'whole_projected_derivative_defect_at_b_upper':show(f1.upper()),'root_radius':show(Rball),'projected_radial_Cauchy_bound':show(Mp.upper()),'imag_radial_Cauchy_bound':show(Mi.upper()),'root_contraction':show(qroot.upper()),'root_self_map_bound':show(selfb.upper()),'phase_inner_radius':show(rminus),'phase_outer_radius':show(rplus),'w_min':show(wlo),'w_max':show(whi),'phase_lipschitz':show(lip),'m_bound':show(mnorm.upper()),'Hc_bound':show(hc.upper()),'g_bound':show(gnorm.upper()),'K_bound':show(Kmax.upper()),'source_coefficient_bound':show(Cmax.upper()),'weighted_finite_trial_value_bound':show(Vsum.upper()),'weighted_whole_outer_row_bound':show(Gsum.upper()),'max_preconditioned_test_l1':show(umax),'whole_two_sided_alias_factor':show(alias),'quadrature_nodes':Q,'finite_outgoing_trial_support':256,'whole_continuous_outer_finite_trial_quadrature_error':show(eq),'root_and_table_and_quadrature_channel_upper':show(combined),'phase_rhs_quadrature_only':show(qg),'complete_stationary_outer_rhs_quadrature':show(rhsquad),'complete_stationary_outer_rhs_node_and_quadrature_channel':show(rhstotal),'xf_outer_value_bound':show(Vxf.upper()),'strict_gates':gates,'all_listed_gates_pass':all(gates.values()),'current_physical_root_extended':False,'infinite_input_sampling_used':False,'old_trial_floating_arithmetic_included':False,'true_endpoint_to_background_root_transfer_included':False,'full_physical_Schur_certified':False,'new_physical_zero':False,'publish_status':'PUBLISH_PENDING','local_RH_action':'NONE','independent_audit':'NOT_RUN'}
 (a.out/'finite_outer_quadrature.json').write_text(json.dumps(o,indent=2)+'\n')
 for k in ['whole_projected_value_at_b_upper','whole_projected_derivative_defect_at_b_upper','root_contraction','root_self_map_bound','whole_continuous_outer_finite_trial_quadrature_error','root_and_table_and_quadrature_channel_upper']:print(k,o[k]['decimal_display'])
 print('gates',gates)
if __name__=='__main__':main()
