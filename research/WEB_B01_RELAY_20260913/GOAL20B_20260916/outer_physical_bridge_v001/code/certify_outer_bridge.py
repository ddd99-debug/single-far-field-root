"""Complete outer physical-minus-reference functional, all n>=128.
Accepts only exact rational arithmetic and directed square roots/exponentials.
No nodes, fitting, old inverse, old research main, network, or publication.
"""
from __future__ import annotations
import argparse,hashlib,json,math,sys
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
sys.set_int_max_str_digits(0)
BITS=512; U=1<<BITS

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ceildiv(n,d):return -((-n)//d)
def up(q):
 q=F(q);return F(ceildiv(q.numerator*U,q.denominator),U)
def low(q):
 q=F(q);return F(q.numerator*U//q.denominator,U)
def sqrtlo(q):
 q=F(q)
 if q<0:raise ValueError('negative sqrt')
 return F(math.isqrt((q.numerator<<(2*BITS))//q.denominator),U)
def sqrtup(q):
 q=F(q);l=sqrtlo(q)
 return l if l*l==q else l+F(1,U)
def expup(q):
 q=F(q)
 if q<0:raise ValueError('positive exponential majorant only')
 k=0
 while q>F(1,2):q/=2;k+=1
 t=F(1);s=t
 for j in range(1,161):t=t*q/j;s+=t
 # Every ratio following the first omitted term is <=q/162.
 s=up(s+(t*q/161)/(1-q/162))
 for _ in range(k):s=up(s*s)
 return s

def rat(o):
 if isinstance(o,dict):
  if 'numerator'in o:return F(int(o['numerator']),int(o['denominator']))
  if 'hi_integer'in o:return F(int(o['hi_integer']),1<<o['binary_scale'])
 return F(o)
def lohi(o):
 if 'lo_integer'in o:return (F(int(o['lo_integer']),1<<o['binary_scale']),F(int(o['hi_integer']),1<<o['binary_scale']))
 raise ValueError('source interval format')
def absup(o):
 a,b=lohi(o);return max(abs(a),abs(b))
def pack(q):
 q=F(q)
 with localcontext()as c:c.prec=56;d=str(Decimal(q.numerator)/Decimal(q.denominator))
 return {'numerator':str(q.numerator),'denominator':str(q.denominator),'decimal_display':d}
def encode(x):
 if isinstance(x,F):return pack(x)
 if isinstance(x,dict):return {k:encode(v)for k,v in x.items()}
 if isinstance(x,(tuple,list)):return [encode(v)for v in x]
 return x

def Pabs(s):return F(5,16)*(s**3+s**-3)+F(3,16)*(s+s**-1)
def read_tests(p):
 with p.open()as f:
  tag,nr,nc,bits,rad=f.readline().split();nr,nc,bits,rad=map(int,(nr,nc,bits,rad))
  if tag!='DYADIC_INTERVAL_MATRIX_V1' or(nr,nc)!=(259,386):raise ValueError('wrong original outer test shape')
  m=[[int(x)for x in s.split()]for s in f if s.strip()]
 if len(m)!=nr or any(len(s)!=nc for s in m):raise ValueError('truncated matrix')
 return m,rad,bits

def run(v):
 manifest=json.loads((v/'INPUT_FILES.json').read_text()); hashes={}
 for e in manifest['files']:
  p=v/e['local_path']
  if p.stat().st_size!=e['bytes']or sha(p)!=e['sha256']:raise ValueError('changed input '+str(p))
  hashes[e['local_path']]=e['sha256']
 get=lambda f:json.loads((v/'inputs'/f).read_text())
 sg=get('same_phase.json');a17=get('abel_high.json');mod=get('modal_response.json');nu=get('rankone.json');ref=get('completed_reference.json');fr=get('forcing_remainder.json')
 if hashes['inputs/outer_tests.interval.txt']!=fr['corrected_test_files']['corrected_outer_tests.interval.txt']:raise ValueError('original pO binding')
 if hashes['inputs/modal_response.json']!=fr['input_sha256']['modal_response_parent.json']:raise ValueError('response binding')
 if hashes['inputs/rankone.json']!=fr['input_sha256']['rankone_parent.json']:raise ValueError('Pnu binding')
 if hashes['inputs/abel_high.json']!=mod['input_sha256']['inputs/abel_high.json']:raise ValueError('same physical high realization')
 if hashes['inputs/same_phase.json']!=mod['input_sha256']['inputs/same_phase.json']:raise ValueError('same endpoint binding')
 if sg['source']!=a17['source_intervals']:raise ValueError('source interval mismatch')
 # The B18 reference calculation binds its source and the same corrected pO.
 if ref['source_intervals'] != sg['source']:
  # B18 normalizes the original endpoints to 192 bits; verify containment, never shrink.
  for k,o in ref['source_intervals'].items():
   if k in sg['source'] and isinstance(o,dict)and'lo_integer'in o:
    l,h=lohi(o);sl,sh=lohi(sg['source'][k])
    if not(l<=sl<=sh<=h):raise ValueError('reference source does not enclose original '+k)
 s=sg['source'];alo,ahi=lohi(s['a']);blo,bhi=lohi(s['b']);al,ah=lohi(s['alpha']);alpha_min=min(abs(al),abs(ah));alpha_max=max(abs(al),abs(ah));bet=absup(s['beta']);um=absup(s['u']);ul,uh=lohi(s['u'])
 pi_lo=(blo-ahi)/2;pi_hi=(bhi-alo)/2
 A=F(10003,10000);vv=F(1,10);uc=F('1.545345');du=max(abs(uc-ul),abs(uc-uh));c2=um*um+vv*vv
 Klo=A/ahi;Khi=A/alo;B_lo=Klo*blo;B_hi=Khi*bhi
 wall=a17['wall_bounds']['outer'];mp=a17['physical_multipliers_used']
 h=rat(wall['radial_deviation']);rho=rat(wall['relative_radial_deviation']);dr=rat(mp['outer_r_error']);tm=rat(mp['moving_output_divided_Hc']);dh=rat(mp['Hfac_error'])
 Uang=rat(wall['reference_full_angular_norm']);Vang=rat(wall['variable_angular_error']);fac=rat(wall['actual_factor_error']);er=rat(wall['complete_normalized_real_trace_error']);ei=rat(wall['complete_normalized_imaginary_trace_bound'])
 derror=F(1,25000);dmin=1-derror
 gates={}
 def gate(k,b):
  gates[k]=bool(b)
  if not b:raise AssertionError(k)
 gate('original_radial_height_lt_3e_minus10',h<F(3,10**10))
 gate('relative_radial_height_covers_actual_h_over_b',rho>=h/blo)
 gate('original_alpha_negative',ah<0)
 gate('original_denominator_domain_premise_positive',dmin>0)
 # Whole trace: all n>=128, never a finite modal array.
 C0=up((ahi/blo)/(sqrtlo(pi_lo)*sqrtlo(1-B_lo**-2)))
 Erad=up(2*expup(bhi+2*h)*h)
 Egeom=up(fac*Uang+(1+fac)*Vang)
 # Complete v_n(b)/v_n(a) modulus is <2, including the odd part.
 N=128;Dprod=math.prod(range(1,2*N,2))*math.prod(range(1,2*N+2,2))
 Jref=F(3*(7**(2*N+1)+2),Dprod)
 vbound=1+F(49,2*(2*N-1))/(1-F(49,2*N))+F(1,1<<(N-64))
 gate('whole_reference_radial_ratio_lt_2',vbound<2)
 gate('positive_reference_odd_bound',Jref>0)
 TRa=up(C0*(Uang+er));TIa=up(C0*ei);TI0=up(C0*Uang*Jref)
 dTR=up(C0*(2*Egeom+(1+fac)*(Uang+Vang)*Erad))
 P0=up(Pabs(B_hi));dP=up(P0*((1-rho)**-3-1))
 H0=up(alpha_max*vv+bet*vv*du*P0);dH=up(bet*vv*du*dP);Ha=up(H0+dH)
 Fabs=up(vv*(1+dh));dF=up(dH/(alpha_min*dmin)+(H0/alpha_min)*derror/dmin)
 r0=up(bet*P0);J0=up((H0/alpha_min)*r0);Ja=up(Fabs*(r0+dr+tm));dJ=up(dF*r0+Fabs*(dr+tm))
 CyI=up(um*Ha/vv+c2*Ja/vv);CxI=up(Ha/vv+um*Ja/vv)
 CyI0=up(um*H0/vv+c2*J0/vv);CxI0=up(H0/vv+um*J0/vv)
 Ey=up(dH*TRa+H0*dTR+CyI*TIa+CyI0*TI0)
 Ex=up(dJ*TRa+J0*dTR+CxI*TIa+CxI0*TI0)
 gate('matched_trace_difference_lt_4e_minus8',dTR<F(4,10**8))
 gate('whole_outer_y_difference_lt_2e_minus9',Ey<F(2,10**9))
 gate('whole_outer_x_difference_lt_0_004',Ex<F(4,1000))
 # A legal annulus for low output coefficients, not a smaller physical width.
 eta=F(1,4);dw=F(1,10**6);dc=F(1,1000);Hdomain=F(248,25)
 wm=Klo*blo*eta-dw;wp=Khi*bhi+dw
 gate('phase_disks_and_Cauchy_disks_inside_original_domain',wm-dc>1/Hdomain and wp+dc<Hdomain)
 gate('all_inward_phase_w_moduli_gt_one',wm>1)
 gate('inward_phase_self_mapping',Khi*h<dw)
 Lphase=up(Khi*h/dc);gate('inward_phase_contraction',Lphase<1)
 # Maximum principle in the physical mu ellipse applies to h_mu and g_mu.
 hmu=up(2*h/(dc*(1-wp**-2)))
 Smax=up((wp+wp**-1)/2);chibound=up(Smax/(blo-h-Smax*hmu))
 gate('whole_annulus_chi_lt_one',chibound<1)
 gp=rat(sg['principal_symbol']['g_mu_derivative_upper'])
 Eout=rat(sg['field_errors']['outer_total'])
 ps=up(Pabs(B_hi*eta+dw));hrho=up(alpha_max*vv+bet*vv*du*ps)
 rrho=up(bet*ps+Eout/vv)
 jrho=up((hrho*rrho+chibound*gp)/(alpha_min*dmin))
 h0rho=up(alpha_max*vv+bet*vv*du*Pabs(B_hi*eta))
 j0rho=up(h0rho*bet*Pabs(B_hi*eta)/alpha_min)
 loCy=up(hrho*(1+um/vv)+jrho*c2/vv+h0rho*(1+um/vv)+j0rho*c2/vv)
 loCx=up(jrho*(1+um/vv)+hrho/vv+j0rho*(1+um/vv)+h0rho/vv)
 zeta2=eta**2
 seqsum=eta**(2*N)*((F(N)+F(1,2))/(1-zeta2)+zeta2/(1-zeta2)**2)
 Ltrace=up((ahi/(blo-h))*(2+Erad)*sqrtup(seqsum))
 Ly=up(loCy*Ltrace);Lx=up(loCx*Ltrace)
 gate('positive_full_low_output_tail',0<Ltrace<F(1,10**70))
 m,rad,bits=read_tests(v/'inputs/outer_tests.interval.txt');scale=1<<bits;cut=20
 lowweights=[];highweights=[];allweights=[]
 for row in m:
  ab=[F(abs(x)+rad,scale)for x in row]
  lowweights.append(up(sum(ab[k-1]*eta**-k for k in range(1,cut+1))))
  highweights.append(sqrtup(sum(x*x for x in ab[cut:])))
  allweights.append(sqrtup(sum(x*x for x in ab)))
 nm=[rat(r['nu_upper'])for r in nu['all259_rankone_intervals_and_error_rows']];den=1-nm[256]
 gate('same_rankone_denominator_positive',den>0)
 mh=mod['physical_high_correction_and_feedback'];qh=mh['full_actual_high_correction_operator'];qf=mh['full_actual_high_rhs_correction']
 qy,qx=rat(qh['y_l2_upper']),rat(qh['x_l2_upper']);qfy,qfx=rat(qf['y_l2_upper']),rat(qf['x_l2_upper'])
 rows=[]
 for i in range(259):
  ell=up(lowweights[i]+nm[i]*lowweights[256]/den);sig=up(highweights[i]+nm[i]*highweights[256]/den)
  dy=up(ell*Ly+sig*Ey);dx=up(ell*Lx+sig*Ex)
  fee=up(dy*qy+dx*qx);rf=up(dy*qfy+dx*qfx)
  rows.append({'row':i,'low_abs_weighted_sum':lowweights[i],'high_test_l2_upper':highweights[i],'post_rankone_low_sum':ell,'post_rankone_high_l2':sig,'full_outer_difference_y_functional_upper':dy,'full_outer_difference_x_functional_upper':dx,'full_norm8_dual_upper':up(8*dy+dx),'low_output_component_on_actual_high_correction':up(ell*(Ly*qy+Lx*qx)),'high_output_component_on_actual_high_correction':up(sig*(Ey*qy+Ex*qx)),'full_actual_matrix_feedback_component':fee,'full_actual_rhs_feedback_component':rf})
 unsplit=up(max(allweights[i]+nm[i]*allweights[256]/den for i in range(259))*(Ey*qy+Ex*qx))
 norm=max(r['full_norm8_dual_upper']for r in rows);fee=max(r['full_actual_matrix_feedback_component']for r in rows);rf=max(r['full_actual_rhs_feedback_component']for r in rows)
 remain0=rat(ref['remaining_full_physical_bridge_budget']);remain=remain0-fee
 gate('all_259_rows_retained',len(rows)==259)
 gate('full_outer_bridge_dual_lt_0_01',norm<F(1,100))
 gate('full_actual_outer_bridge_fee_lt_0_00003',fee<F(3,100000))
 gate('full_actual_outer_bridge_rhs_lt_1e_minus13',rf<F(1,10**13))
 gate('strict_positive_remaining_inner_budget',remain>F(45,100))
 result={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':19,'version':'outer_physical_bridge_v001','scope':'Complete OUTER component p_O(Phi_O,phys-Phi_O,0), all n>=128, on the unchanged actual high correction. The INNER physical-minus-reference bridge remains unaccepted.','arithmetic':'exact Fraction; outward 512-bit dyadic stages, integer square roots, full exponential-series remainder. No floating acceptance.','source_intervals':s,'whole_matched_trace':{'reference_coanalytic_inverse_amplitude':C0,'reference_full_angular_norm':Uang,'variable_angular_difference':Vang,'geometric_amplitude_error':fac,'geometric_normalized_operator_difference':Egeom,'complete_radial_Taylor_remainder':Erad,'whole_reference_ratio_upper_used':F(2),'complete_reference_odd_ratio_bound_at_128':Jref,'actual_real_trace_norm':TRa,'actual_imag_trace_norm':TIa,'reference_imag_trace_norm':TI0,'actual_minus_reference_real_trace_norm':dTR},'whole_physical_outer_coefficients':{'reference_P3_modulus':P0,'entire_P3_coordinate_difference':dP,'H0_upper':H0,'H_difference_upper':dH,'H_actual_upper':Ha,'d_minus_one_whole_domain_premise':derror,'H_over_alpha_d_upper':Fabs,'H_over_alpha_d_difference':dF,'r_reference_upper':r0,'r_actual_reference_difference_inherited':dr,'moving_output_divided_H_inherited':tm,'J0_upper':J0,'J_actual_upper':Ja,'J_difference_upper':dJ,'whole_difference_y_to_L2':Ey,'whole_difference_x_to_L2':Ex,'imaginary_multiplier_y_actual':CyI,'imaginary_multiplier_x_actual':CxI,'imaginary_multiplier_y_reference':CyI0,'imaginary_multiplier_x_reference':CxI0},'low_output_contour':{'output_frequencies':[1,cut],'phase_radius':eta,'root_disk_radius':dw,'Cauchy_disk_radius':dc,'original_domain':Hdomain,'w_min':wm,'w_max':wp,'phase_Lipschitz':Lphase,'whole_h_mu_upper':hmu,'whole_chi_upper':chibound,'g_mu_upper_from_inherited_formula_and_maximum_principle':gp,'whole_background_radial_error_from_inherited_positive_majorant':Eout,'low_H_actual_upper':hrho,'low_r_actual_upper':rrho,'low_J_actual_upper':jrho,'low_H_reference_upper':h0rho,'low_J_reference_upper':j0rho,'all_mode_squared_geometric_sum':seqsum,'complete_l2_to_point_trace_upper':Ltrace,'two_physical_reference_y_multiplier_sum':loCy,'two_physical_reference_x_multiplier_sum':loCx,'low_coefficient_y_common_bound_before_radius_factor':Ly,'low_coefficient_x_common_bound_before_radius_factor':Lx},'original_outer_test_interval_shape':[259,386],'original_outer_test_common_radius_units':rad,'original_outer_test_binary_scale':bits,'all259_rows':rows,'complete_outer_physical_reference_dual_norm8_upper':norm,'complete_outer_bridge_on_actual_high_correction_upper':fee,'complete_outer_bridge_on_actual_high_rhs_upper':rf,'maximum_fee_row':max(range(259),key=lambda i:rows[i]['full_actual_matrix_feedback_component']),'previous_remaining_full_bridge_budget':remain0,'remaining_inner_physical_reference_budget':remain,'remaining_inner_dual_sufficient_threshold':remain/rat(qh['norm8_upper']),'unstructured_full_test_majorant_not_error_lower_bound':unsplit,'unstructured_full_test_allocation_pass':unsplit<remain0,'strict_gates':gates,'all_required_gates_pass':all(gates.values()),'outer_physical_minus_reference_bridge_certified':True,'inner_physical_minus_reference_bridge_certified':False,'full_phase_feedback_certified':False,'full_physical_Schur_inverse_certified':False,'nonlinear_zero_certified':False,'new_F_zero':False,'all_c_fin_zero':False,'original_terminal':'UNRESOLVED','actual_high_correction_coefficients_computed':False,'physical_point_updated':False,'Pnu_midpoint_used':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE','publish_status':'PUBLISH_PENDING','input_sha256':hashes}
 return result

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 if a.out.exists()and any(a.out.iterdir()):raise FileExistsError('nonempty output is immutable')
 v=Path(__file__).resolve().parents[1];r=run(v);a.out.mkdir(parents=True,exist_ok=True)
 (a.out/'outer_physical_bridge_certificate.json').write_text(json.dumps(encode(r),ensure_ascii=False,indent=2)+'\n')
 for name in ['complete_outer_physical_reference_dual_norm8_upper','complete_outer_bridge_on_actual_high_correction_upper','complete_outer_bridge_on_actual_high_rhs_upper','remaining_inner_physical_reference_budget']:
  print(name,pack(r[name])['decimal_display'])
 print('MAXIMUM_FEE_ROW',r['maximum_fee_row']);print('STRICT_GATES',len(r['strict_gates']),'PASS')
 print('INNER_BRIDGE_AND_FULL_SCHUR_NOT_CERTIFIED')
if __name__=='__main__':main()
