#!/usr/bin/env python3
"""New full real-bordered bounds. Imports frozen bounds; executes no old solver."""
from __future__ import annotations
import argparse,hashlib,json
from fractions import Fraction as F
from decimal import Decimal,Context,ROUND_CEILING
from pathlib import Path
from math import factorial

def show(x):
    x=F(x);c=Context(prec=45,rounding=ROUND_CEILING)
    return str(c.divide(Decimal(x.numerator),Decimal(x.denominator)))
def upper(x):return F(x[1]) if isinstance(x,list) else F(x)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',required=True,type=Path);ns=ap.parse_args()
    if ns.out.exists() and any(ns.out.iterdir()):raise SystemExit('Refusing nonempty output directory')
    ns.out.mkdir(parents=True,exist_ok=True)
    ip=Path(__file__).resolve().parent/'INPUT_BOUNDS.json';ib=ip.read_bytes();d=json.loads(ib)
    e4=upper(d['epsilon4_parent_11']);dq=F(d['Q_Taylor_segment'][1])-F(d['Q_Taylor_segment'][0])
    z=upper(d['rho']);fp=upper(d['F_parent_11']);f=upper(d['F_target_10']);dk=upper(d['K_difference_target_10'])
    assert 0<dq<F(1,10**60) and F(d['Q'][0])>F(126,1250) and F(d['Q'][1])<F(1009,10000)
    eps=16*11*e4+100*dq
    assert eps<F(1,10**40) and z<F(1,10**60)
    # Exact scalar source-composition constants used in the proof.
    rmin=F(69,100)
    assert F(80)/rmin<116 and 1/rmin+80**2/rmin**3<20000
    assert (1+12*116)/rmin<2020
    d2mu=2*F(116)/rmin**2+24*F(116)**2/rmin**2+12*F(20000)/rmin
    assert d2mu<1100000
    grad=6*116+114*(116*5000+1100*2020)
    hess=6*(116**2+20000)+114*(116**2*5000+20000*5000+2*116*1100*2020+180*2020**2+1100*1100000)
    assert grad<4*10**8 and hess<4*10**11
    trace_difference=6*(2*11*4*10**8+11*78*4*10**11)
    assert trace_difference<10**16
    assert 3**39<10**19
    # Normal trace bound includes density-to-normal conversion and the ACTUAL outer residual.
    geometric_gamma=128*(8*10**12)*(2*10**7)+128*56*10**16+(32*10**7)*56*10**7+10**16
    assert geometric_gamma<10**24
    assert 128*56*(5*10**21)+2*10**21<10**26
    assert 128*57<10**4
    gap=1-F(10,11)**2
    smoothing_squared=128**2*120/gap**6
    assert smoothing_squared<300000**2
    gamma_delta=300000*(10**24*eps+10**26*z+10**4*fp)
    assert gamma_delta<F(1,10000)
    # Frozen l-infinity inverse lifted quantitatively to the required weighted l2 space.
    assert F(111,100)**31<26
    assert 16**2*32*26**2<2400**2
    assert F(7,5)**4 > F(42,33)
    assert F(111,100)**3<F(7,5)
    assert F(3,50)*F(18,25)<F(11,50)**2
    high_inverse=2400+(1+F(11,50)*2400)/(1-F(11,50))
    assert high_inverse<3100
    assert 200*3100+1<10**6
    assert F(208,1000)*F(101,100)**2*2<1
    assert 30000*390000<120000**2
    # Complete true coefficient differences, including the moving-Q reference correction.
    e_delta=6*dk+10**9*e4+10000*dq
    control_trace_delta=10**8*e_delta+10**23*eps+10**12*dq
    scalar_A_delta=360000000*gamma_delta+77000*e_delta
    scalar_G_delta=22000000000*gamma_delta+22000*control_trace_delta
    normalized_scalar_difference=4*scalar_A_delta+2*scalar_G_delta+10**7*dq
    relative_scalar=10**6*normalized_scalar_difference
    assert relative_scalar<F(1,1000)
    scalar_inverse=F(10**6)/(1-relative_scalar)
    assert scalar_inverse<F(1002*10**3)
    assert F(11,1000)*2*10**6==22000
    assert scalar_inverse*22000<23*10**9
    hb=6*(2+2*230*8*(92*10**9)+4*10**5*(23*10**9))
    assert hb<6*10**16 and hb<10**17
    # Full tangential transport. Positive Fourier widths are retained.
    assert F(8)/(1-F(125,126))<1100
    assert 1/(1-F(125,126)**2)<64
    assert F(8)/(1-F(1,10))<10
    assert 14*(128*2+128)<10**4
    assert 4*128**2*(1+F(10,11)**2)/gap**3 < 10000**2
    tangent_relative=10**17*10**12*fp
    assert tangent_relative<F(1,10**50)
    assert 6*(256+128)*100<10**7
    meridian_inverse=10**7*10**17/(1-tangent_relative)
    assert meridian_inverse<10**25
    # Complete one-step physical normal-graph update, not a double-zero-wall claim.
    inner_c2_squared=16**2*120/(1-F(125,126)**2)**6
    outer_c2_squared=16**2*120/(1-F(1,10)**2)**6
    assert inner_c2_squared<(5*10**7)**2 and outer_c2_squared<200**2
    ha=F(92*10**11)*f;hb_step=F(6*10**18)*f;ctrl=F(23*10**11)*f
    move=F(25*10**21)*f
    assert 20*(5*10**7)*ha<=move and 20*200*hb_step<=move and 20000*ctrl<move
    assert move<F(1,10**6)/4
    remainder=10**21*move**2
    new_full_trace=100*remainder
    assert new_full_trace<F(21,10**105)
    assert 10**20*move<F(1,10**30)
    assert 10**24*move<1
    assert 1+F(1,5)*3000/9<100
    out={'research_id':'WEB-B01-R008/v002','SOURCE_HEAD':'4bb6c4d5158b7ab438e3005011f223e639820ead',
      'input_sha256':hashlib.sha256(ib).hexdigest(),
      'whole_fixed_R007_source_box':True,
      'real_normal_bordered_inverse_upper':'1e17','real_meridian_bordered_inverse_upper':'1e25',
      'domain':'real A_sigma^(1/4) x real A_H^(1/4) x R^2; equivalently real Laurent X_H x R^2',
      'target':'fixed actual base-flux quotient Y_H^0; H=log(10), sigma=log(10Q)',
      'bounds':{'rotated_embedding_C2_difference':show(eps),'moving_Q_difference':show(dq),
        'normal_multiplier_difference':show(gamma_delta),'normalized_outgoing_difference':show(e_delta),
        'actual_control_response_difference':show(control_trace_delta),
        'scalar_A_difference':show(scalar_A_delta),'scalar_control_difference':show(scalar_G_delta),
        'full_normalized_scalar_difference':show(normalized_scalar_difference),
        'full_scalar_relative_defect':show(relative_scalar),'full_scalar_inverse':show(scalar_inverse),
        'tangential_relative_defect':show(tangent_relative),'complete_meridian_inverse':show(meridian_inverse)},
      'newton_normal_graph_step':{'inner_normal_A_sigma_upper':show(ha),'outer_normal_A_H_upper':show(hb_step),
        'two_actual_entire_control_coefficients_max_upper':show(ctrl),
        'joint_C2_geometry_and_incidence_increment_upper':show(move),
        'full_physical_outer_C0_after_one_step_upper':show(new_full_trace),
        'entire_inner_trace':'EXACTLY_ZERO_BY_ACTUAL_OUTGOING_SOLVE',
        'extra_entire_controls_proved_zero':False,'next_matched_analytic_domain_certified':False},
      'actual_eta':None,'actual_q':None,'accepted_as_nonzero_double_zero_step':False,
      'independent_audit':'NOT_RUN','old_root_first_field_quadratic_solvers_executed':False}
    (ns.out/'certificate.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'new_real_border_checks':'PASS','relative_scalar_upper':show(relative_scalar),
      'tangent_relative_upper':show(tangent_relative),'meridian_inverse_upper':show(meridian_inverse),
      'actual_one_step_full_C0_upper':show(new_full_trace),'double_zero_step':'NOT_CERTIFIED'},indent=2))
if __name__=='__main__':main()
