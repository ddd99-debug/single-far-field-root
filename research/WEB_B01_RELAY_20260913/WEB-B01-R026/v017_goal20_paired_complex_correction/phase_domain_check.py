"""Instantiate the old Jordan-domain hypotheses for the actual corrected outer root."""
def run(ar,const,geo,outer,H):
 I=ar.I
 def iv(d):return I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
 def ub(x):return I(x).upper()
 a,b=[iv(const[k]) for k in ['a','b']]
 phase=I('1.001');caux=a*I('0.9995');cprod=I('1.001')*I('0.9995')
 assert cprod.lo>I(1).hi
 d0=geo['d0'];d2=geo['d2'];assert (a-d0).lo>caux.hi
 inner_delta=I('0.0001');wlo=phase-inner_delta;whi=phase+inner_delta
 assert wlo.lo>I(1).hi and whi.hi<I('1.02').lo
 inner_map=ub(phase*d0/a);inner_lip=ub((phase/a)*d2*(1+1/(wlo*wlo))/2)
 assert inner_map.hi<inner_delta.lo and inner_lip.hi<I('0.1').lo
 hn=ub(iv(outer['candidate_root_polynomial']['weighted_l1_upper'])+iv(outer['candidate_root_approximation_error'])+iv(outer['corrected_root_shift_upper']))
 exterior_phase=phase*b/a;ex_delta=I('1e-7');exlo=exterior_phase-ex_delta;exhi=exterior_phase+ex_delta
 assert exhi.hi<H.lo
 tt=ub(exhi/H);hp=ub(hn/H*(1+tt)/(1-tt)**3)
 exmap=ub(exterior_phase*hn/b);exlip=ub((exterior_phase/b)*hp*(1+1/exlo**2)/2)
 assert exmap.hi<ex_delta.lo and exlip.hi<I('0.01').lo
 minJminus=(a-d0)**2-(1+((whi+1/whi)/2)**2)*d2**2
 minJplus=(b-hn)**2-(1+((exhi+1/exhi)/2)**2)*hp**2
 assert minJminus.lo>0 and minJplus.lo>0
 print('ACTUAL_PHASE_DOMAINS',inner_lip.approx(),exlip.approx(),'AUX_WIDTH_EXP',cprod.approx(),flush=True)
 return {'inner_reference_phase_radius':phase.dump(),'outer_reference_phase_radius':exterior_phase.dump(),'auxiliary_sphere_radius':caux.dump(),'exp_positive_auxiliary_input_width':cprod.dump(),'actual_inner_phase_displacement_bound':inner_map.dump(),'inner_phase_root_lipschitz':inner_lip.dump(),'actual_outer_root_weighted_norm':hn.dump(),'actual_outer_phase_displacement_bound':exmap.dump(),'outer_phase_root_lipschitz':exlip.dump(),'outer_radius_derivative_on_phase_tube':hp.dump(),'complex_inner_normal_square_lower_bound':minJminus.dump(),'complex_outer_normal_square_lower_bound':minJplus.dump(),'current_radial_domains_and_normal_units_legal':True,'current_shape_symbol_nonzero_tested':False,'R025_reused_not_reproved':True}
