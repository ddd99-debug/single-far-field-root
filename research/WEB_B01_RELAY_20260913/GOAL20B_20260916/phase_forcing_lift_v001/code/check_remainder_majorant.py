"""Compute a valid but potentially very coarse FULL physical remainder bound.
A failed allocation is preserved and does not invalidate the separate extracted component.
"""
from pathlib import Path
import argparse,json
from integer_matrices import *

def main():
 p=argparse.ArgumentParser();p.add_argument('--run',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();refuse(a.out)
 v=Path(__file__).resolve().parents[1];inp=v/'inputs'
 R=load_interval(a.run/'blocks/R_phase.interval.txt');Y=load_interval(a.run/'blocks/Y_extended.interval.txt');T=read_exact_dyadic(inp/'phase_response_T384.dyadic.txt')
 U=mul(R,Y);U=U[0]+T[0],U[1]
 inside=np.concatenate((R[0][:,:128],-U[0][:,:256]),axis=1)
 outside=np.concatenate((R[0][:,128:],-U[0][:,256:]),axis=1)
 radius=max(R[1],U[1]);save_interval(a.out/'corrected_inner_tests.interval.txt',(inside,radius));save_interval(a.out/'corrected_outer_tests.interval.txt',(outside,radius))
 amp=json.loads((inp/'amplitude_feedback_parent.json').read_text());nu=json.loads((inp/'rankone_parent.json').read_text());parent=json.loads((inp/'modal_response_parent.json').read_text());accept=json.loads((a.run/'acceptance/phase_forcing_lift_certificate.json').read_text())
 Mi=rational(amp['full_amplitude_adjoint_residual']['inherited_actual_inner_phase_operator_upper']);Mo=rational(amp['full_amplitude_adjoint_residual']['inherited_actual_outer_phase_operator_upper'])
 n=[rational(x['nu_upper'])for x in nu['all259_rankone_intervals_and_error_rows']];den=1-n[256]
 rowdata=[];before=[]
 for i in range(259):
  li=sqrt_up(Fraction(sum((abs(int(x))+radius)**2 for x in inside[i]),UNIT**2));lo=sqrt_up(Fraction(sum((abs(int(x))+radius)**2 for x in outside[i]),UNIT**2))
  e=li*Mi+lo*Mo;before.append(e);rowdata.append({'row':i,'inner_test_l2_upper':pack(li),'outer_test_l2_upper':pack(lo),'pre_rankone_full_dual_upper':pack(e)})
 after=[]
 for i,d in enumerate(rowdata):
  e=before[i]+n[i]*before[256]/den;after.append(e);d['after_rankone_full_dual_upper']=pack(e)
 qnorm=rational(parent['physical_high_correction_and_feedback']['full_actual_high_correction_operator']['norm8_upper']);qnF=rational(parent['physical_high_correction_and_feedback']['full_actual_high_rhs_correction']['norm8_upper']);remaining=rational(accept['remaining_complete_phase_remainder_budget']);bound=max(after);fee=bound*qnorm
 report={'campaign_round':17,'scope':'Full physical phase remainder bound via existing raw phase operator norms and exact corrected finite test functions. This bound deliberately does not claim the finite-array residual extends to all modes.',
 'definition':'E_phi = Wfin^-1 Rhat Pi (B-YD) - T P_M D; postconditioned remainder Pnu^-1 E_phi',
 'inner_output_test_frequencies':[0,383],'outer_output_test_frequencies':[1,386],
 'inherited_full_inner_phase_operator_norm_upper':pack(Mi),'inherited_full_outer_phase_operator_norm_upper':pack(Mo),
 'corrected_test_common_entry_radius_units':radius,'all259_rows':rowdata,
 'coarse_full_physical_dual_remainder_norm_upper':pack(bound),'coarse_complete_feedback_remainder_upper':pack(fee),'coarse_complete_rhs_remainder_upper':pack(bound*qnF),
 'remaining_budget':pack(remaining),'coarse_product_allocation_pass':fee<remaining,
 'large_majorant_is_an_actual_error_lower_bound':False,'physical_noninvertibility_claimed':False,
 'sharp_frequency_correlated_remainder_computed':False,
 'corrected_test_files':{'corrected_inner_tests.interval.txt':sha(a.out/'corrected_inner_tests.interval.txt'),'corrected_outer_tests.interval.txt':sha(a.out/'corrected_outer_tests.interval.txt')},
 'input_sha256':{p.name:sha(p)for p in inp.iterdir()if p.is_file()},'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 (a.out/'full_remainder_majorant.json').write_text(json.dumps(report,indent=2)+'\n')
 print('FULL_DUAL_REMAINDER_COARSE_BOUND',pack(bound)['decimal_display']);print('FULL_FEEDBACK_COARSE_BOUND',pack(fee)['decimal_display']);print('COARSE_PRODUCT_ALLOCATION_PASS',fee<remaining)
if __name__=='__main__':main()
