#!/usr/bin/env python3
"""Full positive-output primal envelopes and absolute amplitude feedback.

All scalar acceptance is exact rational arithmetic with directed dyadic
square roots. Bounds retain the complete output tails and all physical
background/source/root transfers. They do not certify the phase feedback.
"""
from __future__ import annotations
import argparse,hashlib,json,math,sys
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
BITS=512;DEN=1<<BITS
CAMPAIGN='WEB-B01-GOAL20B-20260916';VERSION='full_primal_envelope_v001'
def rat(v):
 if isinstance(v,F):return v
 if isinstance(v,dict) and 'numerator' in v:return F(int(v['numerator']),int(v['denominator']))
 return F(v)
def bounds(v):
 if isinstance(v,dict) and 'lo_integer' in v:
  q=1<<int(v['binary_scale']);return F(int(v['lo_integer']),q),F(int(v['hi_integer']),q)
 if isinstance(v,dict) and 'lower' in v:return rat(v['lower']),rat(v['upper'])
 q=rat(v);return q,q
def amax(v):lo,hi=bounds(v);return max(abs(lo),abs(hi))
def amin(v):
 lo,hi=bounds(v)
 if lo<=0<=hi:raise ValueError('zero denominator interval')
 return min(abs(lo),abs(hi))
def up(v):v=F(v);return F(-((-v.numerator*DEN)//v.denominator),DEN)
def su(v):
 v=F(v)
 if v<0:raise ValueError('negative square')
 n=math.isqrt((v.numerator<<(2*BITS))//v.denominator);lo=F(n,DEN);hi=lo if lo*lo==v else F(n+1,DEN)
 assert lo*lo<=v<=hi*hi
 return hi
def ex(v):
 v=F(v)
 if v<0:raise ValueError('negative exponent majorant')
 t=F(1);s=t
 for n in range(1,4097):
  t*=v/n;s+=t;nx=t*v/(n+1);q=v/(n+2)
  if q<1 and nx/(1-q)<F(1,1<<(BITS+20)):return up(s+nx/(1-q))
 raise RuntimeError('exponential failed to terminate')
def disp(v):
 with localcontext() as c:c.prec=48;return str(Decimal(v.numerator)/Decimal(v.denominator))
def enc(v):
 if isinstance(v,F):return dict(numerator=str(v.numerator),denominator=str(v.denominator),decimal_display=disp(v))
 if isinstance(v,dict):return {str(k):enc(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [enc(x) for x in v]
 return v
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def moments(z,N):
 if not 0<z<1:raise ValueError('noncontractive entire series')
 h=1-z;S0=z**N/h;S1=z**N*(N/h+z/h**2);S2=z**N*(N*N/h+2*N*z/h**2+z*(1+z)/h**3)
 return S0,S1,S2
def last_circle(d,k):
 return next(v for v in d[k] if rat(v['radius'])==1)
def read_matrix(p):
 t=Path(p).read_text().split();m,n=map(int,t[:2]);v=list(map(F,t[2:]));
 if len(v)!=m*n:raise ValueError('matrix dimensions')
 return [v[i*n:(i+1)*n] for i in range(m)]

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--bands-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
 if args.out.exists() and any(args.out.iterdir()):raise FileExistsError(args.out)
 root=args.web_root; input_specs={
 'density':'GOAL20B_20260916/density_jet_v001/run1/density_jet_certificate.json',
 'radial':'GOAL20B_20260916/outer_radial_transfer_v001/run1/outer_radial_certificate.json',
 'zero':'GOAL20B_20260916/zero_trace_moments_v001/run1/zero_trace_certificate.json',
 'bridge':'GOAL20B_20260916/representation_bridge_v001/run1/representation_bridge_certificate.json',
 'geometry':'GOAL20B_20260916/inner_geometry_transport_v001/run1/inner_geometry_certificate.json',
 'outer_quad':'GOAL20B_20260916/outer_continuous_nodes_v001/run1/quad_complete/finite_outer_quadrature.json',
 'outer_nodes':'GOAL20B_20260916/outer_continuous_nodes_v001/run1/row_accepted/node_data_channel.json',
 'source':'GOAL20B_20260916/source_covariance_v001/run1/transfer/source_transfer_certificate.json',
 'root':'GOAL20B_20260916/root_transport_rankone_v001/run1/acceptance/root_transport_certificate.json',
 'inner_domain':'GOAL20B_20260916/inner_phase_continuous_v001/run1/domain/inner_domain_certificate.json',
 'inner_acceptance':'GOAL20B_20260916/inner_phase_continuous_v001/run1/acceptance/inner_phase_continuous_certificate.json',
 'stationary':'GOAL20B_20260916/outer_table_machine_v001/run1/acceptance/outer_table_machine_certificate.json',
 'amplitude':'GOAL20B_20260916/full_amplitude_feedback_v001/run1/acceptance/full_amplitude_feedback_certificate.json',
 'X':'WEB-B01-R026/v031_goal20_schur_feedback/run1/feedback256/schur_X.txt',
 'xf':'WEB-B01-R026/v031_goal20_schur_feedback/run1/feedback256/schur_xf.txt',
 'finite':'WEB-B01-R026/v031_goal20_schur_feedback/run1/check256/finite_feedback_certificate.json'}
 d={k:load(root/v) for k,v in input_specs.items() if v.endswith('.json')};hashes={v:sha(root/v) for v in input_specs.values()}
 # Freeze all direct originals. This manifest is generated before the final run.
 expected=load(Path(__file__).resolve().parent.parent/'INPUT_FILES.json')
 for e in expected['files']:
  if e.get('role')=='direct_scalar_or_array':
   p=root/e['web_relative_path']
   if sha(p)!=e['sha256'] or p.stat().st_size!=e['bytes']:raise ValueError('direct input changed')
 checks=[]
 def gate(name,ok):
  checks.append({'name':name,'passed':bool(ok)})
  if not ok:raise ArithmeticError(name)
 for name,o in d.items():
  for rel,h in o.get('input_sha256',{}).items():
   rr=rel.removeprefix('research/WEB_B01_RELAY_20260913/')
   if rr in hashes:gate('parent_hash:'+name+':'+rr, hashes[rr]==h)
 src=d['geometry']['source_intervals'];alo,ahi=bounds(src['a']);blo,bhi=bounds(src['b']);alpha=amin(src['alpha']);alphaU=amax(src['alpha']);beta=amax(src['beta']);u=amax(src['u']);v=F(1,10);A=F('1.0003');H=F('9.92');Klo=A/ahi;Khi=A/alo
 for k in ['a','b','alpha','u']:
  gate('same_physical_source:'+k,bounds(src[k])==bounds(d['amplitude']['source_intervals'][k]))
 cg=d['source']['source_centre'];ug=abs(rat(cg['u']));uc=F('1.545345')
 X=read_matrix(root/input_specs['X']);xf=[r[0] for r in read_matrix(root/input_specs['xf'])];W=[8]*128+[1]*128+[10**6,100,10]
 gate('original_trial_shapes',len(X)==256 and all(len(r)==259 for r in X) and len(xf)==256)
 q=[rat(x) for x in d['inner_domain']['all515_weighted_absolute_trial_coefficients']]
 # Reconstruct the exact absolute coefficient sums, including ALL original high trial terms.
 qexact=[F(8)]*128+[sum(F(W[j])*abs(X[n][j]) for j in range(259)) for n in range(128)]+[F(1)]*128+[sum(F(W[j])*abs(X[n][j]) for j in range(259)) for n in range(128,256)]+[F(10**6),F(100),F(10)]
 gate('all515_weights_bound_original_J',len(q)==515 and all(a<=b for a,b in zip(qexact,q)))
 banddata={};bandhash={}
 for chan,(start,stop) in {'inner':(128,512),'outer':(131,896)}.items():
  seen=set();S=F(0);Sf=F(0);maxrow=F(0);norms=[]
  for p in sorted(args.bands_root.glob(chan+'_residual_*/primal_band.json')):
   o=load(p);gate('band_X_hash:'+p.parent.name,o['original_X_sha256']==hashes[input_specs['X']]);gate('band_xf_hash:'+p.parent.name,o['original_xf_sha256']==hashes[input_specs['xf']]);gate('band_scale:'+p.parent.name,o['scale_bits']==128)
   bandhash[str(p.relative_to(args.bands_root))]=sha(p)
   for r in o['all_rows']:
    k=r['frequency'];gate('distinct_frequency:'+chan+':'+str(k),start<=k<stop and k not in seen);seen.add(k)
    mids=list(map(int,r['all259_mid']));rads=list(map(int,r['all259_rad']));gate('complete_row:'+chan+':'+str(k),len(mids)==len(rads)==259 and min(rads)>=0)
    aa=F(sum(w*(abs(m)+er) for w,m,er in zip(W,mids,rads)),1<<128);gate('row_sum_identity:'+chan+':'+str(k),aa==F(int(r['weighted_absolute_row_sum_integer']),1<<128))
    af=F(abs(int(r['rhs_mid']))+int(r['rhs_rad']),1<<128);S+=aa*aa;Sf+=af*af;maxrow=max(maxrow,aa);norms.append([k,aa,af])
  gate('complete_positive_band:'+chan,seen==set(range(start,stop)))
  banddata[chan]={'first':start,'stop':stop,'finite_sampled_primal_l2':su(S),'finite_sampled_rhs_l2':su(Sf),'all_frequency_majorants':norms}
 # Genuine continuous comparison bounds: all positive output tails retained.
 dc=d['inner_domain'];di=d['inner_acceptance'];oq=d['outer_quad'];on=d['outer_nodes'];nodecompar={}
 innerM=rat(dc['weighted_trial_bounds']['inner_function']);innerMf=rat(dc['xf_bounds']['inner_function'])
 ouH=rat(oq['Hc_bound']);ouK=rat(oq['K_bound']);Cp_g=(1+ug/v)/alpha
 outerM=rat(oq['weighted_whole_outer_row_bound']);outerMf=rat(oq['g_bound'])+(ouH/v+ouK*Cp_g)*rat(oq['xf_outer_value_bound'])
 pointI=rat(di['weighted_node_geometry_function_error']);pointIf=rat(di['xf_node_geometry_function_error'])
 ratios=[];ratiosf=[]
 for rr in on['all259_rows']:
  U=rat(rr['exact_exterior_test_l1'])
  if U:
   ratios.append(rat(rr['sampled_combined_channel_upper'])/U)
   ratiosf.append(rat(rr['sampled_stationary_rhs_channel_upper'])/U)
 pointO=max(ratios);pointOf=max(ratiosf)
 # The inherited formula is U_i times the SAME unweighted point majorant. A maximum also accommodates directed rounding.
 gate('all259_outer_node_majorants_available',len(on['all259_rows'])==259 and ratios and ratiosf)
 for chan,M,Mf,point,pointf,rplus,rminus in [
 ('inner',innerM,innerMf,pointI,pointIf,F(219,200),F(200,219)),
 ('outer',outerM,outerMf,pointO,pointOf,F(107,100),F(1,2))]:
  bd=banddata[chan];N,E=bd['first'],bd['stop'];Q=1024
  gate('alias_geometry:'+chan,0<rminus<1<rplus and E<Q)
  alias=[rplus**(-m-Q)/(1-rplus**(-Q))+rminus**(Q-m)/(1-rminus**Q) for m in range(N,E)]
  aL2=su(sum(x*x for x in alias));tail=rplus**(-E)/su(1-rplus**-2) # corrected below: denominator must be rounded DOWN
  sq=1-rplus**-2;sh=su(sq);slo=sh-F(1,DEN)
  if slo*slo>sq:raise ArithmeticError('sqrt lower')
  gate('tail_denominator_positive:'+chan,slo>0)
  tail=rplus**(-E)/slo
  banddata[chan].update({'whole_function_bound':M,'whole_rhs_function_bound':Mf,'outer_analytic_radius':rplus,'inner_analytic_radius':rminus,'all_retained_alias_factors':alias,'alias_l2_factor':aL2,'all_positive_output_tail_factor':tail,'node_comparison_primal':point,'node_comparison_rhs':pointf,'alias_primal':up(M*aL2),'tail_primal':up(M*tail),'alias_rhs':up(Mf*aL2),'tail_rhs':up(Mf*tail),'continuous_comparison_primal_upper':up(bd['finite_sampled_primal_l2']+point+M*(aL2+tail)),'continuous_comparison_rhs_upper':up(bd['finite_sampled_rhs_l2']+pointf+Mf*(aL2+tail))})
 Rg=max(banddata['inner']['continuous_comparison_primal_upper']/8,banddata['outer']['continuous_comparison_primal_upper']);Rfg=max(banddata['inner']['continuous_comparison_rhs_upper']/8,banddata['outer']['continuous_comparison_rhs_upper'])
 # Physical inner transfer on the full positive projection of each original trial.
 b1,b4,b5=d['density'],d['bridge'],d['geometry'];cc=b5['phase_domain']['columns'];gate('all_original_and_rhs_trials',len(cc)==260)
 TV=sum(F(W[j])*rat(cc[j]['V']) for j in range(259));TVf=rat(cc[259]['V']);Wr=rat(b1['density_jet']['complete_radial_correction_upper']);Deltar=rat(b4['inner_radial_E10006_upper'])
 eI=up((Wr+Deltar)*TV/v+rat(b5['weighted_phase_difference_sum']));eIf=up((Wr+Deltar)*TVf/v+rat(cc[259]['delta_inner_phase']))
 # Physical exterior background/representation/source transfers on the unchanged actual root.
 c2=last_circle(d['radial'],'contour_certificates');c3=last_circle(d['zero'],'complete_trace_kernel_contours');c4=last_circle(b4,'contour_certificates');c7=last_circle(d['source'],'full_circles');c8=last_circle(d['root'],'all_circles')
 Pabs=rat(c2['P3_upper']);sig=rat(d['zero']['dominant_source_polynomial_scalar_upper']);eRad=rat(c2['all_columns_error_sum_upper'])
 eZero=up(rat(c3['derivative_trial_sum_upper'])+rat(c3['regular_source_column_upper'])+10**6*sig*Pabs**2*rat(c3['delta_m_upper']))
 eRep=rat(c4['complete_outer_trial_error_sum_upper'])
 du=amax(d['source']['source_gap']['u']) if 'u'in d['source']['source_gap'] else None
 if du is None:raise ValueError('unknown source gap format')
 fX=[];fY=[];poly=(abs(uc)+u)*(u+ug)+ug*ug+v*v
 for rr in c7['all256_mode_bounds']:
  ar=rat(rr['real_value_upper']);ai=rat(rr['imaginary_value_upper'])
  fX.append((beta*beta/alpha)*Pabs**2*(v*ar+(abs(uc)+u+ug)*ai))
  fY.append(beta*v*Pabs*ar+(alphaU+beta*abs(uc)*Pabs+(beta*beta/alpha)*poly*Pabs**2)*ai)
 modeSource=du*sum(q[n]*fY[n]+q[256+n]*fX[n] for n in range(256))
 eSource=up(modeSource+rat(c7['nonprincipal_background_remainder'])+rat(c7['entire_auxiliary_source_probe_remainder'])+rat(c7['entire_plane_source_probe_remainder']))
 # RHS: phase and operator both retained.
 rhsct=last_circle(d['zero'],'stationary_rhs_contours');eBackgroundf=up(rat(c2['Hc_upper'])*rat(c3['delta_m_upper'])+rat(rhsct['radial_and_zero_order_operator_on_xf_upper']))
 eRepf=rat(c4['stationary_rhs_outer_upper']);eSourcef=up(du*sum(abs(xf[n])*fY[n+128]+abs(xf[n+128])*fX[n+128] for n in range(128))+rat(c7['whole_stationary_rhs_remainder_upper']))
 # Full same-source root transfer: exact source rank one plus a full l2 sequence bound.
 rootraw=d['root'];hbar=rat(rootraw['whole_interpolating_height']);sgap=rat(rootraw['global_root_difference_A992']);B0=rat(rootraw['fixed_w_reference']);rho_w=F('9.919');rlo=blo-hbar
 gate('new_coefficient_circle_is_inside_physical_domain',B0<rho_w<H)
 growth=up((rho_w/B0)**256*ex((bhi+2*hbar)*(rho_w-B0)))
 growth5=up(growth**5)
 tau=Khi*(bhi+hbar)/rho_w;S0,S1,S2=moments(tau*tau,131)
 k0=rat(c8['weighted_all259_trial_kernel']['kernel_remainder_constant']);k1=rat(c8['weighted_all259_trial_kernel']['kernel_linear_frequency'])
 erootRem=up(sgap*growth5*su(k0*k0*S0+2*k0*k1*S1+k1*k1*S2))
 # The exact isolated source column is controlled in L2 AFTER its own phase change, without sqrt(number of modes).
 wpmax=Khi*(bhi+hbar);wpmin=Klo*(blo-hbar);cw=F('0.001');Smax=(wpmax+1/wpmin)/2
 gate('path_cauchy_disks_inside_known_domain',wpmax+cw<H and wpmin-cw>1)
 hprime=2*hbar/(cw*(1-wpmin**-2));jac=1-Smax*hprime/rlo
 gate('whole_phase_Jacobian_unit',jac>F('0.99'))
 Pphase=F(5,16)*(wpmax**3+wpmin**-3)+F(3,16)*(wpmax+wpmin**-1)
 erootRank=up(10**6*beta*beta*v*sgap*Pphase**2/jac)
 eroot=up(erootRank+erootRem)
 fk0=rat(c8['fixed_xf_trial_kernel']['kernel_remainder_constant'])+rat(c8['phase_rhs_kernel']);fk1=rat(c8['fixed_xf_trial_kernel']['kernel_linear_frequency'])
 erootf=up(sgap*growth5*su(fk0*fk0*S0+2*fk0*fk1*S1+fk1*fk1*S2))
 physicalInner=up(banddata['inner']['continuous_comparison_primal_upper']+eI)
 physicalOuter=up(banddata['outer']['continuous_comparison_primal_upper']+eRad+eZero+eRep+eSource+eroot)
 physicalInnerf=up(banddata['inner']['continuous_comparison_rhs_upper']+eIf)
 physicalOuterf=up(banddata['outer']['continuous_comparison_rhs_upper']+eBackgroundf+eRepf+eSourcef+erootf)
 R=up(max(physicalInner/8,physicalOuter));Rf=up(max(physicalInnerf/8,physicalOuterf))
 gain=rat(d['amplitude']['full_amplitude_feedback_gain_upper']);eta=rat(d['stationary']['complete_stationary_centre_defect']);amp=up(gain*R);ampf=up(gain*Rf)
 gate('comparison_complete_primal_norm_below_1e_minus6',Rg<F('1e-6'))
 gate('absolute_amplitude_feedback_reserved_1e_minus3',amp<F('0.001'))
 gate('remaining_phase_budget_positive',1-eta-amp>0)
 out=dict(campaign_id=CAMPAIGN,campaign_round=14,version=VERSION,scope='SAME_PHYSICAL_ENDPOINT_FULL_PRIMAL_AND_HIGH_RHS_NORM_ENVELOPES; PHASE_FEEDBACK_NOT_CERTIFIED',arithmetic='exact Fraction, integer matrices and directed dyadic square roots',input_sha256=hashes,band_sha256=bandhash,source_intervals=src,comparison=banddata,comparison_complete_primal_norm=Rg,comparison_complete_high_rhs_norm=Rfg,
 physical_inner_transfer=dict(full_background_radial=Wr,complete_representation_radial=Deltar,all_weighted_trial_value=TV,fixed_rhs_trial_value=TVf,whole_unweighted_inner_primal_difference=eI,whole_unweighted_inner_rhs_difference=eIf),
 physical_outer_transfer=dict(radial_background=eRad,zero_order_and_transport=eZero,representation=eRep,source_covariance= eSource,source_principal_unweighted_majorant=modeSource,background_rhs=eBackgroundf,representation_rhs=eRepf,source_rhs=eSourcef),
 complete_root_transfer=dict(coefficient_circle=rho_w,inherited_fixed_circle=B0,physical_domain_H=H,growth=growth,termwise_growth_power=5,geometric_rate=tau,all_k_ge_131_moments=[S0,S1,S2],full_remainder_K0=k0,full_remainder_K1=k1,rank_one_source_column_norm_upper=erootRank,full_remainder_norm_upper=erootRem,complete_root_primal_norm_upper=eroot,whole_path_Jacobian_lower=jac,whole_root_rhs_norm_upper=erootf,original_source_column_retained=True),
 physical_channels=dict(inner_unweighted=physicalInner,outer_unweighted=physicalOuter,inner_rhs_unweighted=physicalInnerf,outer_rhs_unweighted=physicalOuterf),full_physical_primal_norm_upper=R,full_physical_high_rhs_norm_upper=Rf,inherited_amplitude_gain=gain,absolute_complete_amplitude_feedback_upper=amp,absolute_complete_amplitude_rhs_feedback_upper=ampf,inherited_stationary_centre_defect=eta,remaining_phase_feedback_budget=1-eta-amp,
 phase_adjoint_residual_or_feedback_certified=False,full_Schur_inverse_certified=False,nonlinear_zero_certified=False,new_F_zero=False,all_c_fin_zero=False,physical_point_updated=False,all_unknown_physical_modes_retained=True,parent_PDE_status='INHERITED_AUTHOR_CANDIDATE_PREMISES',independent_audit='NOT_RUN',local_RH_action='NONE',publish_status='PUBLISH_PENDING',strict_gates=checks,all_listed_gates_pass=all(x['passed']for x in checks))
 args.out.mkdir(parents=True,exist_ok=True);(args.out/'full_primal_certificate.json').write_text(json.dumps(enc(out),ensure_ascii=False,indent=2)+'\n')
 for key in ['comparison_complete_primal_norm','comparison_complete_high_rhs_norm','full_physical_primal_norm_upper','full_physical_high_rhs_norm_upper','absolute_complete_amplitude_feedback_upper','absolute_complete_amplitude_rhs_feedback_upper','remaining_phase_feedback_budget']:print(key,disp(out[key]))
 print('STRICT_CHECKS',len(checks));print('PHASE_FEEDBACK NOT_CERTIFIED; NO_PHYSICAL_UPDATE')
if __name__=='__main__':main()
