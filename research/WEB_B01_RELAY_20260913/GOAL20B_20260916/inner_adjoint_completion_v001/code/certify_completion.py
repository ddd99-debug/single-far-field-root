"""Verify complete infinite Hardy tails using exact sine/cosine moments and Parseval."""
import argparse
from completion_common import *
def main():
 p=argparse.ArgumentParser();p.add_argument('--polynomials',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();refuse(a.out)
 v=Path(__file__).resolve().parents[1];validate_inputs(v);src,nm,modal=read_parents(v)
 d=read_exact_dyadic(a.polynomials);inner=load_interval(v/'inputs/inner_tests_parent.interval.txt')
 R=from_fractions([[sine_cosine_integral(j,k)for k in range(N)]for j in range(N)])
 b=mul(d,R);save_interval(a.out/'all_cosine_moments.interval.txt',b)
 # p0=b0/2; pk=A^-k bk. This is a continuous integral calculation, not a sampled transform.
 pp=np.empty_like(b[0]);pr=0
 for i in range(259):
  for k in range(N):
   s=I.endpoints(int(b[0][i,k])-b[1],int(b[0][i,k])+b[1])*(Fraction(1,2)if k==0 else A**(-k))
   mid=(s.l+s.u)//2;pp[i,k]=mid;pr=max(pr,mid-s.l,s.u-mid)
 pc=(pp,pr);save_interval(a.out/'all_low_completion_coefficients.interval.txt',pc)
 delta=sub(pc,inner);save_interval(a.out/'finite_matching_defect.interval.txt',delta)
 pi=(src['b']-src['a'])/2;ri=rational(modal['updated_primal_components'][0]);rfi=rational(modal['updated_high_rhs_components'][0])
 amp=json.loads((v/'inputs/amplitude_feedback_parent.json').read_text());Mi=rational(amp['full_amplitude_adjoint_residual']['inherited_actual_inner_phase_operator_upper'])
 data=[];tail=[];match=[]
 for i in range(259):
  d2=Fraction(sum(int(x)**2 for x in d[0][i]),UNIT**2)
  low2,up2=interval_sumsquares(b,i,1)
  b0lo=Fraction(max(0,abs(int(b[0][i,0]))-b[1])**2,UNIT**2);b0hi=Fraction((abs(int(b[0][i,0]))+b[1])**2,UNIT**2)
  elo=pi.lo()**2*d2/4-up2-b0hi/2;ehi=pi.hi()**2*d2/4-low2-b0lo/2
  if ehi<0:raise ValueError('negative full tail energy')
  tb=sqrt_up(ehi)*A**(-N);tail.append(tb)
  me=row_abs_l2(delta,i);match.append(me)
  data.append({'row':i,'U_coeff_squared_sum':pack(d2),'unweighted_all_k_ge_384_tail_energy_lower':pack(max(Fraction(0),elo)),'unweighted_all_k_ge_384_tail_energy_upper':pack(ehi),'weighted_infinite_tail_norm_upper':pack(tb),'low_matching_l2_upper':pack(me)})
 den=1-nm[256];pt=[tail[i]+nm[i]*tail[256]/den for i in range(259)];pm=[match[i]+nm[i]*match[256]/den for i in range(259)]
 for i,r in enumerate(data):r.update(after_rankone_tail_norm_upper=pack(pt[i]),full_actual_forcing_fee_upper=pack(pt[i]*ri),full_actual_rhs_fee_upper=pack(pt[i]*rfi),matching_times_actual_inner_operator_upper=pack(pm[i]*Mi))
 maxnorm=max(pt);fee=maxnorm*ri;rhs=maxnorm*rfi
 parent=json.loads((v/'inputs/phase_lift_parent.json').read_text());remaining=rational(parent['remaining_complete_phase_remainder_budget'])
 gates={'all_259_complete_tail_energies_nonnegative':all(rational(r['unweighted_all_k_ge_384_tail_energy_upper'])>=0 for r in data),'max_post_rankone_tail_norm_lt_257':maxnorm<257,'additional_full_actual_forcing_fee_lt_0_000018':fee<Fraction(18,10**6),'all_low_matching_defects_lt_1e_minus35':max(match)<Fraction(1,10**35)}
 if not all(gates.values()):raise AssertionError(gates)
 report={'campaign_round':18,'scope':'Complete infinitely supported inner FORCING correction on k>=384. No physical function is replaced by a sphere.','tail_start':N,'basis':'Chebyshev second kind U_j, coefficients are exact dyadic proposal values','formula':'c_i0=b_i0/2; c_ik=A^-k b_ik; b_ik=sum_j d_ij int_0^pi sin((j+1)t)cos(kt)dt','all259_rows':data,'maximum_post_rankone_infinite_tail_norm_upper':pack(maxnorm),'maximum_actual_forcing_fee_upper':pack(fee),'maximum_actual_rhs_fee_upper':pack(rhs),'maximum_low_matching_l2_upper':pack(max(match)),'remaining_budget_after_infinite_forcing_extension':pack(remaining-fee),'strict_gates':gates,'all_required_gates_pass':True,'full_remaining_physical_bridge_certified':False,'full_phase_feedback_certified':False,'new_F_zero':False,'polynomial_sha256':sha(a.polynomials),'input_hashes':{f.name:sha(f)for f in (v/'inputs').iterdir()if f.is_file()},'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 jsonout(a.out/'inner_completion_certificate.json',report)
 print('COMPLETE_TAIL_AFTER_RANKONE',pack(maxnorm)['decimal_display']);print('FULL_ACTUAL_FORCING_FEE',pack(fee)['decimal_display']);print('FULL_ACTUAL_RHS_FEE',pack(rhs)['decimal_display']);print('FINITE_MATCHING',pack(max(match))['decimal_display']);print('GATES',len(gates),'PASS')
if __name__=='__main__':main()
