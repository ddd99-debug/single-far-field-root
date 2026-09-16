#!/usr/bin/env python3
"""GOAL20 round 16: full coupled outgoing-field high block.

Only Python standard library and the SHA-locked inherited dyadic interval class
are used. No roots, fields, matrix columns, or old solver mains are recomputed.
The parent PDE bounds are INPUTS, not independently re-audited here. All new
bounds apply to the same operator-defined round09 endpoint, not its midpoint.

Usage: python code/certify_coupled_tail.py --out run1
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]

def load_interval_module():
    hashes = json.loads((BASE / 'INPUT_FILES.json').read_text())
    for name, expected in hashes.items():
        actual = hashlib.sha256((BASE / name).read_bytes()).hexdigest()
        if actual != expected:
            raise RuntimeError(f'Input SHA-256 mismatch: {name}')
    spec = importlib.util.spec_from_file_location(
        'locked_round01_dyadic', BASE / 'inputs/interval_helpers_original.py')
    if spec is None or spec.loader is None:
        raise RuntimeError('Cannot load interval class')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, hashes

def run():
    ih, hashes = load_interval_module()
    I, SCALE = ih.I, ih.SCALE
    data = json.loads((BASE/'inputs/same_phase_certificate_original.json').read_text())
    trace = json.loads((BASE/'inputs/trace_tail_certificate_original.json').read_text())
    def read(d):
        if d['binary_scale'] != 512:
            raise ValueError('Unexpected interval denominator')
        return I(int(d['lo_integer']), int(d['hi_integer']), raw=True)
    def upper(d): return read(d).upper()
    gates = {}
    def lt(name, a, b):
        a, b = I(a), I(b)
        ok = a.hi < b.lo
        gates[name] = {'left':a.dump(), 'right':b.dump(), 'strict':ok}
        if not ok: raise AssertionError(name)
    def maximum(*xs): return ih.maximum(*xs)
    def encode(obj):
        if isinstance(obj,I): return obj.dump()
        if isinstance(obj,dict): return {k:encode(v) for k,v in obj.items()}
        if isinstance(obj,(list,tuple)): return [encode(v) for v in obj]
        return obj

    source = {k:read(v) for k,v in data['source'].items()}
    a,b,q,alpha,beta,s0,u,v = [source[k] for k in
        ('a','b','q','alpha','beta','s0','u','v')]
    A=I('1.0003'); B=A/q; uc=I('1.545345'); sa=-s0
    cabs=(u*u+v*v).sqrt().upper()
    lt('a_positive',0,a); lt('b_above_a',a,b)
    lt('v_positive',0,v); lt('minus_s0_positive',0,sa)
    lt('beta_positive',0,beta); lt('minus_alpha_positive',0,-alpha)
    for key,want in [('inner_reference_radius',A),('outer_reference_radius',B)]:
        got=read(data['phase'][key])
        if got.hi < want.lo or want.hi < got.lo:
            raise AssertionError('Phase identity mismatch '+key)
    lt('selected_inner_ellipse_contains_actual_circle',A+I('0.00005'),
       read(data['phase']['inner_data_radius']))

    Em=upper(data['field_errors']['inner_total'])
    Ep=upper(data['field_errors']['outer_total'])
    dm=upper(data['normal_correction']['d0'])
    dp=upper(trace['walls']['outer']['radial_deviation'])
    chi=upper(data['principal_symbol']['phase_velocity_upper'])
    gp=upper(data['principal_symbol']['g_mu_derivative_upper'])
    Hmin=read(data['principal_symbol']['Hc_lower_bound'])
    lt('Hc_zero_free_parent',0,Hmin)
    delta_d=I('0.00004')
    dmin=1-delta_d

    def p3_bound(r):
        return I(5)/16*(r**3+r**-3)+I(3)/16*(r+r**-1)
    def p3_w_derivative(lo,hi):
        return I(15)/16*(hi**2+lo**-4)+I(3)/16*(1+lo**-2)

    # New unit bound for b_- on the FULL filled ellipse, not just its circle.
    si=read(data['phase']['inner_data_radius'])
    ellipse_real=(si+1/si)/2
    ellipse_imag=(si-1/si)/2
    distance_to_segment=ellipse_imag+(ellipse_real-1)
    p3_lipschitz=(15*ellipse_real**2+3)/2
    bminus_lower=(sa*v/cabs-sa*cabs*p3_lipschitz*distance_to_segment-Em)
    lt('true_bminus_filled_domain_unit',I('0.1095'),bminus_lower)
    # r=Im b/v, s=Re b-u Im b/v; no pointwise complex conjugation used.
    r_m=dm/a; r_p=dp/b
    wmlo=A*(1-r_m); wmhi=A*(1+r_m)
    wplo=B*(1-r_p); wphi=B*(1+r_p)
    lt('inner_actual_w_outside_unit',1,wmlo)
    lt('outer_actual_w_outside_unit',1,wplo)
    Pm=p3_bound(A).upper()
    Pma=p3_bound(wmhi).upper(); Ppa=p3_bound(wphi).upper()
    dPm=(p3_w_derivative(wmlo,wmhi)*A*r_m).upper()
    dPp=(p3_w_derivative(wplo,wphi)*B*r_p).upper()
    smerr=((1+u.ab()/v)*Em).upper()
    sperr=((1+u.ab()/v)*Ep).upper()
    rmerr=(Em/v+sa*dPm).upper()
    rperr=(Ep/v+beta*dPp).upper()
    Sm=(sa+smerr).upper(); Sp=((-alpha)+sperr).upper()
    Rm=(sa*Pma+Em/v).upper(); Rp=(beta*Ppa+Ep/v).upper()
    Bm=(sa*(1+cabs*Pma)+Em).upper()
    Bp=((-alpha)+beta*cabs*Ppa+Ep).upper()
    k3=(beta*I(5)/16*B**3)
    rsub=(beta*(I(3)/16*(B+B**-1)+I(5)/16*B**-3)).upper()
    transport=(chi*gp/Hmin).upper()
    dh=((beta*(uc-u).ab()*p3_bound(B+I('0.000001'))/(-alpha)
         +delta_d)/(1-delta_d)).upper()
    nm=upper(trace['walls']['inner']['actual_principal_relative_error'])
    np=upper(trace['walls']['outer']['actual_principal_relative_error'])
    cminv=upper(trace['walls']['inner']['coanalytic_principal_inverse_bound'])
    cpinv=upper(trace['walls']['outer']['coanalytic_principal_inverse_bound'])
    M1=(cminv/sa).upper()
    M2=(cpinv/(v*k3)).upper()
    lt('trace_amplitude_inner_relative_bound',nm,I('0.040312'))
    lt('trace_amplitude_outer_relative_bound',np,I('3.428e-11'))
    lt('outer_h_factor_bound',dh,I('0.6584'))

    # Principal 2x2 defect relative to U0=[[I,-T_p],[0,I]].
    d11=(nm+(1+nm)*smerr/sa).upper()
    d12=(nm*Pm+(1+nm)*rmerr/sa).upper()
    d21=((1+np)*(1+dh)*Sp/k3).upper()
    d22=(np+(1+np)*dh+(1+np)*(1+dh)*
         (rsub+rperr+transport)/k3).upper()
    principal=[[d11,d12],[d21,d22]]

    N=65536
    if trace['selected_common_primitive_trace_cutoff'] != N:
        raise AssertionError('Unexpected parent cutoff')
    eps={}; imag={}; odd_factors={}
    for side in ['inner','outer']:
        w=trace['walls'][side]; selected=w['selected_sharp_certificate']
        if selected['N']!=N: raise AssertionError('Parent N mismatch')
        eps[side]=upper(selected['primitive_trace_compact_tail_norm_upper'])
        M=read(w['radial_power_majorant_M']); Rmin=read(w['actual_radius_lower'])
        lt(side+'_even_ratio',M*M/(2*N),1)
        even_ratio=(1+M*M/(2*(2*N-1)*(1-M*M/(2*N)))).upper()
        odd=upper(selected['complete_odd_radiating_series'])
        # Exact outgoing imaginary part:
        # Im(v_n(R)/v_n(a))=[O_n(R)E_n(a)-E_n(R)O_n(a)]/|v_n(a)|^2.
        # |v_n(a)|>=1, |E_n|<=even_ratio; all odd modes retained.
        imag[side]=((a/Rmin)*even_ratio*odd).upper()
        odd_factors[side]={'even_majorant':even_ratio,'entire_odd_tail':odd,
                           'imaginary_trace_tail_bound':imag[side]}
        lt(side+'_odd_bound_is_positive',0,imag[side])
    em,ep=eps['inner'],eps['outer']
    im,ip=imag['inner'],imag['outer']
    lt('inner_imaginary_high_response',im,I('1e-150'))
    lt('outer_imaginary_high_response',ip,I('1e-150'))

    # Compact remainder bounds BY COLUMN; preserve cancellation in x+c y.
    # Column order is (y,x). Each block acts l2 -> l2.
    t11=(M1*(Sm*em+cabs*Bm/v*im)).upper()
    t12=(M1*(Rm*em+Bm/v*im)).upper()
    t21=(M2*(v*(1+dh)*Sp*ep+
         ((1+dh)*cabs*Bp+chi*gp*cabs*cabs/((-alpha)*v*dmin))*ip)).upper()
    t22=(M2*((v*(1+dh)*Rp+chi*gp/((-alpha)*dmin))*ep+
         ((1+dh)*Bp+chi*gp*u.ab()/((-alpha)*v*dmin))*ip)).upper()
    compact=[[t11,t12],[t21,t22]]
    e11=d11+t11; e12=d12+t12; e21=d21+t21; e22=d22+t22
    Z=[[ (e11+Pm*e21).upper(), (e12+Pm*e22).upper() ],
       [e21.upper(),e22.upper()]]
    weight=I(8)
    row1=(Z[0][0]+Z[0][1]/weight).upper()
    row2=(weight*Z[1][0]+Z[1][1]).upper()
    contraction=maximum(row1,row2).upper()
    lt('complete_coupled_high_row1',row1,I('0.670046'))
    lt('complete_coupled_high_row2',row2,I('0.672603'))
    lt('complete_coupled_high_Neumann_gate',contraction,I('0.672603'))
    preconditioner=((1+Pm/weight)*maximum(M1,M2)).upper()
    inverse=(preconditioner/(1-contraction)).upper()
    lt('complete_coupled_high_inverse_report_bound',inverse,I('4.278'))
    tails={}
    for J in [0,8,32,64,128,256]:
        tails[str(J)]=(preconditioner*contraction**(J+1)/(1-contraction)).upper()

    result={
      'campaign_id':'WEB-B01-GOAL20-20260915','campaign_round':16,
      'version':'v029_goal20_coupled_field_tail',
      'arithmetic':'512-bit outward dyadic integer intervals',
      'input_sha256':hashes,
      'scope':'Same operator-defined round09 endpoint; exact linear mixed system, no new physical configuration',
      'source_intervals':source,
      'input_field_convention':'V=q_dotlambda+outgoing[x+c*y], c=u+i/10 FROZEN at the endpoint',
      'high_input':'both real outgoing coefficient sequences start at N',
      'high_output':'inner reality constraint starts at N, outer moving phase starts at N+3',
      'norm':'max(||y||_l2/8,||x||_l2); output same weighted product',
      'complete_mixed_high_cutoff':N,
      'filled_inner_unit':{'si':si,'semi_major':ellipse_real,'semi_minor':ellipse_imag,
        'distance_to_real_segment':distance_to_segment,'P3_lipschitz':p3_lipschitz,
        'bminus_modulus_lower':bminus_lower,
        'inverse_bminus_bound':1/bminus_lower},
      'geometry_comparison':{'A':A,'B':B,'wminus_lower':wmlo,'wminus_upper':wmhi,
        'wplus_lower':wplo,'wplus_upper':wphi,'p_reference_norm':Pm,
        'inner_P3_coordinate_error':dPm,'outer_P3_coordinate_error':dPp},
      'radial_multipliers':{'inner_s_error':smerr,'outer_s_error':sperr,
        'inner_r_reference_error':rmerr,'outer_r_reference_error':rperr,
        'inner_s_bound':Sm,'outer_s_bound':Sp,'inner_r_bound':Rm,'outer_r_bound':Rp,
        'inner_b_bound':Bm,'outer_b_bound':Bp,'c_modulus_bound':cabs},
      'principal_comparison':{'nu_minus':nm,'nu_plus':np,'delta_h':dh,
        'outer_cubic_coefficient':k3,'outer_other_Laurent_terms':rsub,
        'moving_output_divided_Hc_bound':transport,
        'coanalytic_inverse_bounds':[cminv,cpinv],
        'left_preconditioner_row_bounds':[M1,M2],
        'block_defect_before_U0_inverse':principal},
      'complete_trace_real_remainder_bounds':eps,
      'complete_trace_imaginary_remainder':odd_factors,
      'complete_compact_block_bounds_after_left_diagonal':compact,
      'block_defect_after_U0_inverse':Z,
      'unweighted_row_sum_upper_NOT_a_lower_bound':maximum(Z[0][0]+Z[0][1],Z[1][0]+Z[1][1]),
      'selected_weight':8,'preconditioned_row_bounds':[row1,row2],
      'complete_preconditioned_error_upper':contraction,
      'complete_left_preconditioner_norm_upper':preconditioner,
      'complete_mixed_high_inverse_norm_upper':inverse,
      'full_Neumann_inverse_truncation_error_after_J_inclusive':tails,
      'strict_gates':gates,
      'full_coupled_physical_linear_high_block_certified':True,
      'all_larger_cutoffs_by_parent_monotone_bounds':True,
      'original_h_only_high_cutoff_certified':False,
      'global_trace_inverse_norm_needed_for_this_gate':False,
      'finite_compatible_Schur_dimension':2*N+3,
      'finite_compatible_Schur_computed':False,
      'full_current_DF_inverse':False,'nonlinear_contraction':False,
      'new_F_zero':False,'all_c_fin_zero':False,
      'original_plane_wave_terminal':'UNRESOLVED','independent_audit':'NOT_RUN',
      'local_RH_action':'NONE',
      'execution_scope':'Only new scalar operator bounds; parent complete PDE and trace bounds used as author-supplied premises; no numerical execution of infinite field or inverse series.'
    }
    return encode(result)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args(); args.out.mkdir(parents=True,exist_ok=True)
    result=run()
    (args.out/'coupled_field_high_certificate.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('Input SHA-256 checks: PASS')
    print('New strict gates:',len(result['strict_gates']))
    print('Full inner radial unit lower:',result['filled_inner_unit']['bminus_modulus_lower']['decimal_preview'])
    print('Mixed high cutoff:',result['complete_mixed_high_cutoff'])
    print('Complete preconditioned high defect:',result['complete_preconditioned_error_upper']['decimal_preview'])
    print('Complete mixed high inverse bound:',result['complete_mixed_high_inverse_norm_upper']['decimal_preview'])
    print('Physical h-only high inverse: NOT_CERTIFIED')
    print('Full Schur, all c_fin, new F=0: NOT_CERTIFIED')
    print('Independent audit: NOT_RUN')

if __name__=='__main__':main()
