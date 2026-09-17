"""Certify the completed-reference functional on ALL high modes.
The physical-minus-reference remainder is explicitly NOT certified by this program.
"""
import argparse
from completion_common import *
from build_reference_modes import odd_ratio_bound

def upper_dyadic(q):
 return Fraction(ceildiv(q.numerator*(1<<1024),q.denominator),1<<1024)

def p3_times_legendre(n):
 def xmul(v):
  out={}
  for m,c in v.items():
   out[m+1]=out.get(m+1,Fraction(0))+c*Fraction(m+1,2*m+1)
   if m:out[m-1]=out.get(m-1,Fraction(0))+c*Fraction(m,2*m+1)
  return out
 v=xmul({n:Fraction(1)});v3=xmul(xmul(v));r={j:Fraction(5,2)*c for j,c in v3.items()}
 for j,c in v.items():r[j]=r.get(j,Fraction(0))-Fraction(3,2)*c
 return r

def main():
 p=argparse.ArgumentParser();p.add_argument('--completion',type=Path,required=True);p.add_argument('--reference',type=Path,required=True);p.add_argument('--out',type=Path,required=True);args=p.parse_args();refuse(args.out)
 v=Path(__file__).resolve().parents[1];validate_inputs(v);src,nm,modal=read_parents(v);q=src['a']/src['b'];alpha,beta,u,vv=(src[k]for k in ['alpha','beta','u','v']);uc=I(Fraction(309069,200000))
 s0=src['s0'];pi=(src['b']-src['a'])/2
 pc=load_interval(args.completion/'all_low_completion_coefficients.interval.txt');delta=load_interval(args.completion/'finite_matching_defect.interval.txt')
 # moments <q_i,P_n>/2 of the exact frozen U-polynomial; represented by separately verified exact low functionals.
 _,ga=legendre_matrices();h=mul(pc,(ga[0].T,ga[1]));save_interval(args.out/'completed_reference_legendre_moments.interval.txt',h)
 inner_y=np.zeros((259,384),dtype=object);inner_x=np.zeros_like(inner_y);ry=rx=0
 for j,n in enumerate(range(128,512)):
  factor=s0*I(A**(-n))*I(Fraction(2*n+1,2)).sqrt()
  prod=p3_times_legendre(n) if n<387 else {}
  for i in range(259):
   hy=I.endpoints(int(h[0][i,n])-h[1],int(h[0][i,n])+h[1]) if n<384 else I(0)
   hx=I(0)
   for l,c in prod.items():
    if l<384:hx=hx+c*I.endpoints(int(h[0][i,l])-h[1],int(h[0][i,l])+h[1])
   yy=factor*hy;xx=-factor*hx
   my=(yy.l+yy.u)//2;mx=(xx.l+xx.u)//2
   inner_y[i,j]=my;inner_x[i,j]=mx;ry=max(ry,my-yy.l,yy.u-my);rx=max(rx,mx-xx.l,xx.u-mx)
 # input pO remains the full inherited interval, never a silently selected center.
 po=load_interval(v/'inputs/outer_tests_parent.interval.txt');blocks=[]
 for name in ['one','P3','P3_squared']:
  z=load_interval(args.reference/f'outer_reference_{name}.interval.txt');blocks.append(mul(po,(z[0].T,z[1])))
 out_y=add_mat(scale_mat(blocks[0],alpha*vv),scale_mat(blocks[1],beta*vv*(uc-u)))
 out_x=add_mat(scale_mat(blocks[1],-beta*vv),scale_mat(blocks[2],-beta*beta*vv*(uc-u)/alpha))
 Ey=add_mat((inner_y,ry),out_y);Ex=add_mat((inner_x,rx),out_x)
 save_interval(args.out/'full_reference_y_coefficients_128_511.interval.txt',Ey);save_interval(args.out/'full_reference_x_coefficients_128_511.interval.txt',Ex)
 # Reference inner mismatch is paid on all n, not just this finite band.
 z=A**-2;S=z**128*((Fraction(257,2))/(1-z)+z/(1-z)**2)
 ref_inner_l1_gain=s0.absup()*9*A**383*sqrt_up(S)
 # Real outgoing tails n>=512: Legendre Laurent coefficients <=1, all powers paired before rounding.
 qq=q.hi()/A;fac_geom=sqrt_up(Fraction(1025,2)/(1-qq*qq)+(qq*qq)/(1-qq*qq)**2)
 Habs=(alpha*vv).absup()+(beta*vv*(uc-u)).absup();polyY=Habs;polyX=(beta/alpha).absup()*Habs
 # Imaginary ratios n>=128 keep factorial tails. The ratio of majorants is bounded by rho.
 odd=odd_ratio_bound(128);rho=Fraction(49,257*259)
 odd_shape=sqrt_up(Fraction(257,2)/(1-rho*rho)+rho*rho/(1-rho*rho)**2)
 Ciy=Habs/vv.lo()*(u.absup()+(beta/alpha).absup()*(u*u+vv*vv).absup())
 Cix=Habs/vv.lo()*(1+(beta*u/alpha).absup())
 odd_pref=q.hi()*(A/q.lo())**6*odd*odd_shape
 # Exact finite arrays may contain physical-u uncertainty. This is reflected in all common radii.
 tail_weights=[upper_dyadic(qq**(512-k)) for k in range(1,387)]
 rows=[];bounds=[]
 for i in range(259):
  yband=row_abs_l2(Ey,i);xband=row_abs_l2(Ex,i)
  weighted=sum((Fraction(abs(int(po[0][i,k-1]))+po[1],UNIT)*tail_weights[k-1] for k in range(1,387)),Fraction(0))
  tailbase=upper_dyadic(2*q.hi()*weighted*fac_geom)
  ytail=upper_dyadic(tailbase*polyY);xtail=upper_dyadic(tailbase*polyX)
  oddbase=upper_dyadic(row_abs_l1(po,i)*odd_pref)
  oddY=upper_dyadic(Ciy*oddbase);oddX=upper_dyadic(Cix*oddbase)
  yi=yband+ytail+oddY;xi=xband+xtail+oddX
  finite_match=row_abs_l1(delta,i)*ref_inner_l1_gain
  norm=8*yi+xi+finite_match;bounds.append(norm)
  rows.append({'row':i,'finite_y_l2_upper':pack(yband),'finite_x_l2_upper':pack(xband),'all_n_ge_512_real_y_tail_upper':pack(ytail),'all_n_ge_512_real_x_tail_upper':pack(xtail),'all_n_ge_128_imag_y_upper':pack(oddY),'all_n_ge_128_imag_x_upper':pack(oddX),'finite_matching_all_high_modes_upper':pack(finite_match),'full_reference_dual_norm_upper':pack(norm)})
 den=1-nm[256];post=[bounds[i]+nm[i]*bounds[256]/den for i in range(259)]
 for i,r in enumerate(rows):r['after_rankone_reference_dual_norm_upper']=pack(post[i])
 norm=max(post);Q=rational(modal['full_actual_high_correction_operator']['norm8_upper']);Qf=rational(modal['full_actual_high_rhs_correction']['norm8_upper']);fee=norm*Q
 cp=json.loads((args.completion/'inner_completion_certificate.json').read_text());remaining=rational(cp['remaining_budget_after_infinite_forcing_extension']);newremain=remaining-fee
 gates={'completed_reference_inner_support_at_most_386':True,'complete_reference_dual_lt_22':norm<22,'reference_component_on_actual_high_solution_lt_0_0671':fee<Fraction(671,10000),'remaining_physical_bridge_budget_positive':newremain>0,'entire_odd_bound_strictly_positive':odd>0,'real_tail_ratio_lt_one':qq<1}
 if not all(gates.values()):raise AssertionError(gates)
 report={'campaign_round':18,'scope':'ALL-MODE auxiliary two-sphere functional plus exact forcing-extension identity. Physical-minus-reference bridge is NOT evaluated or discarded.','reference_background':'phi0+(u_star+i/10) phi3 P3, walls a,b; actual a,b,u source intervals retained','original_physical_endpoint_unchanged':True,'evaluated_input_modes':[128,511],'exact_polynomial_inner_y_cutoff':384,'exact_polynomial_inner_x_cutoff':387,'all259_rows':rows,'complete_reference_dual_after_rankone_upper':pack(norm),'reference_component_on_actual_high_correction_upper':pack(fee),'reference_component_on_actual_high_rhs_upper':pack(norm*Qf),'remaining_full_physical_bridge_budget':pack(newremain),'sufficient_full_physical_bridge_dual_budget':pack(newremain/Q),'reference_is_physical_operator':False,'physical_minus_reference_bridge_certified':False,'full_phase_feedback_certified':False,'full_Schur_inverse_certified':False,'new_F_zero':False,'strict_gates':gates,'all_required_gates_pass':True,'source_intervals':{k:s.record()for k,s in src.items()},'complete_imag_ratio_bound_at_128':pack(odd),'all_input_hashes':{f.name:sha(f)for f in (v/'inputs').iterdir()if f.is_file()},'completion_certificate_sha256':sha(args.completion/'inner_completion_certificate.json'),'reference_radial_records_sha256':sha(args.reference/'reference_radial_records.json'),'independent_audit':'NOT_RUN','local_RH_action':'NONE'}
 jsonout(args.out/'completed_reference_certificate.json',report)
 print('FULL_REFERENCE_DUAL_AFTER_RANKONE',pack(norm)['decimal_display']);print('REFERENCE_ON_ACTUAL_HIGH_SOLUTION',pack(fee)['decimal_display']);print('REFERENCE_ON_ACTUAL_HIGH_RHS',pack(norm*Qf)['decimal_display']);print('REMAINING_PHYSICAL_BRIDGE_BUDGET',pack(newremain)['decimal_display']);print('GATES',len(gates),'PASS')
if __name__=='__main__':main()
