#!/usr/bin/env python3
"""Verified inverse of the ACTUAL shifted principal-symbol Toeplitz limit.

The parent complete PDE/contour certificates are immutable inputs.  This program
computes outward dyadic bounds for a new factorization; it does not claim a bound
for the unassembled full compact tail, a specific physical cutoff, or a zero.
Only the Python standard library and the locked original interval helper are used.
"""
from pathlib import Path
import argparse, hashlib, importlib.util, json
ROOT=Path(__file__).resolve().parents[1]

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args(); args.out.mkdir(parents=True,exist_ok=False)
    manifest=json.loads((ROOT/'INPUT_FILES.json').read_text())
    for name,rec in manifest.items():
        b=(ROOT/name).read_bytes()
        if hashlib.sha256(b).hexdigest()!=rec['sha256']:
            raise ValueError('Input hash mismatch: '+name)
    sp=importlib.util.spec_from_file_location('locked_arithmetic',ROOT/'inputs/interval_helpers_original.py')
    ar=importlib.util.module_from_spec(sp);sp.loader.exec_module(ar); I=ar.I
    iv=lambda d:I(int(d['lo_integer']),int(d['hi_integer']),raw=True) if d['binary_scale']==512 else (_ for _ in ()).throw(ValueError('scale'))
    up=lambda x:I(x).upper()
    lo=lambda x:I(I(x).lo,raw=True)
    gates={}
    def lt(name,x,y):
        gates[name]={'passed':I(x).hi<I(y).lo,'lhs':I(x).dump(),'rhs':I(y).dump()}
        if not gates[name]['passed']:raise ArithmeticError(name)
    def gt(name,x,y):return lt(name,y,x)
    p=json.loads((ROOT/'inputs/same_phase_certificate_original.json').read_text())
    ept=json.loads((ROOT/'inputs/true_endpoint_original.json').read_text())
    ug=json.loads((ROOT/'inputs/uniform_geometry_original.json').read_text())
    src=p['source']; ps=p['principal_symbol']; phase=p['phase']
    a,b,q,al,be,u,v=[iv(src[x]) for x in ['a','b','q','alpha','beta','u','v']]
    A=I('1.0003'); B=A/q; uc=I('1.545345')
    gt('a_positive',a,0);gt('b_larger_a',b,a);gt('inner_phase_outside_unit',A,1)
    gt('outer_phase_outside_inner',B,A);gt('minus_alpha_positive',-al,0);gt('beta_positive',be,0)
    # Old exact identities are checked as interval inclusion, not equality of midpoints.
    identities={}
    for name,x in [('q_equals_a_over_b',q-a/b),('K_equals_A_over_a',iv(phase['K'])-A/a),
                   ('phase_outer_radius_equals_B',iv(phase['outer_reference_radius'])-B)]:
        identities[name]={'interval':x.dump(),'contains_zero':x.lo<=0<=x.hi}
        if not identities[name]['contains_zero']:raise ValueError(name)
    h=up(iv(ept['endpoint_actual_root_norm']))
    d0=up(iv(p['normal_correction']['d0']))
    dd=up(iv(ug['endpoint_root_derivative_defect']))
    eps_m=up(d0/a);eps_p=up(h/b)
    lt('inner_relative_radius',eps_m,I('0.000022789'))
    lt('outer_relative_radius',eps_p,I('3.393e-11'))
    lt('root_derivative_unit',dd,I('0.00004'))
    # Exact phase equation gives w_-=A*zeta*(1+eps_-), similarly w_+.
    rm=up((2*eps_m+eps_m**2)/((1-eps_m)**2*(A*A-1)))
    rp=up((2*eps_p+eps_p**2)/((1-eps_p)**2*(B*B-1)))
    lt('inner_square_root_relative_disk',rm,I('.076'))
    lt('outer_square_root_relative_disk',rp,I('1e-10'))
    dr=up((eps_m+eps_p)/(1-eps_p))
    ds=up(rm/(1+(1-rm).sqrt()))
    di=up(1/(1-rp).sqrt()-1)
    de=up((1+dr)*(1+ds)*(1+di)-1)
    lt('complete_propagation_amplitude_relative_error',de,I('.038752'))
    W=B+iv(phase['outer_disk'])
    # For |w|>1, the positive Laurent majorant is increasing with |w|.
    P3=up(I('5/16')*(W**3+(1/W)**3)+I('3/16')*(W+1/W))
    dH=up(be*(uc-u).ab()*P3/(-al))
    dh=up((dH+dd)/(1-dd))
    lt('Hc_relative_error',dH,I('.658334'))
    lt('Hc_over_d_relative_error',dh,I('.658400'))
    c3=iv(ps['reference_Laurent_coefficients']['3'])
    gt('negative_cubic_coefficient',-c3,0)
    lead=lo(-c3)
    rest=up(iv(ps['reference_other_terms_upper']))
    field=up(iv(ps['field_and_contour_error_upper']))
    transport=up(iv(ps['coordinate_transport_upper']))
    db=up((rest+field+transport)/lead)
    lt('full_bracket_relative_error_including_transport',db,I('.048188'))
    nu=up((1+de)*(1+dh)*(1+db)-1)
    lt('actual_full_normalized_symbol_neumann_gate',nu,I('.805675'))
    # Coanalytic c_ref and 1/c_ref have only nonpositive modes; exact product order.
    M0=up(((1+1/(B*B))/(1-1/(A*A))).sqrt()/(lead*q))
    L=up(M0/(1-nu))
    lt('coanalytic_inverse_norm',M0,I('.774916'))
    lt('tail_limit_inverse_norm',L,I('3.98772'))
    lt('tail_limit_inverse_below_four',L,4)
    allowance=I('1/8');ratio=up(L*allowance);Bfull=up(L/(1-ratio))
    lt('conditional_full_tail_preconditioned_error',ratio,I('.5'))
    lt('conditional_full_high_inverse_below_eight',Bfull,8)
    rems={str(J):up(M0*nu**(J+1)/(1-nu)).dump() for J in [0,8,32,64,128,256]}
    result={
      'campaign_id':'WEB-B01-GOAL20-20260915','campaign_round':14,
      'version':'v027_goal20_eventual_high_block','arithmetic':'512-bit outward dyadic intervals',
      'scope':'actual shifted PRINCIPAL-SYMBOL Toeplitz operator on H_+^0; not the full current derivative',
      'source_identity':src,
      'input_sha256':{n:r['sha256'] for n,r in manifest.items()},
      'interval_identity_checks':identities,
      'full_factor_bounds':{k:x.dump() for k,x in {
        'A':A,'B':B,'inner_relative_radius':eps_m,'outer_relative_radius':eps_p,
        'root_derivative_defect':dd,'inner_sqrt_argument_deviation':rm,'outer_sqrt_argument_deviation':rp,
        'radial_ratio_deviation':dr,'inner_sqrt_deviation':ds,'outer_inverse_sqrt_deviation':di,
        'propagation_factor_deviation':de,'P3_actual_outer_circle_majorant':P3,
        'Hc_relative_deviation':dH,'Hc_over_d_deviation':dh,'cubic_leading_coefficient':c3,
        'reference_rest':rest,'actual_field_and_contour_error':field,
        'nonzero_residual_output_transport':transport,'bracket_deviation':db,
        'normalized_symbol_deviation':nu,'coanalytic_inverse_bound':M0,'tail_limit_inverse_bound':L,
        'full_tail_total_error_allowance':allowance,'conditional_preconditioned_full_tail_error':ratio,
        'conditional_full_high_inverse_bound':Bfull}.items()},
      'limit_inverse_neumann_truncation_error_bounds':rems,
      'strict_gates':gates,
      'actual_shifted_principal_toeplitz_inverse':'CERTIFIED_WITH_EXPLICIT_SERIES',
      'eventual_actual_high_block_inverse':'PROVED_IN_RESULT_USING_COMPLETE_COMPACT_REMAINDER',
      'specific_physical_cutoff':None,
      'N128_physical_high_block_accepted':False,
      'actual_compact_tail_numeric_norm_computed':False,
      'full_physical_Schur_computed':False,
      'full_current_DF_inverse':False,'all_c_fin_zero':False,'new_F_zero':False,
      'original_plane_wave_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    (args.out/'tail_limit_certificate.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    for key in ['propagation_factor_deviation','Hc_over_d_deviation','bracket_deviation',
                'normalized_symbol_deviation','coanalytic_inverse_bound','tail_limit_inverse_bound',
                'conditional_full_high_inverse_bound']:
        print(key,result['full_factor_bounds'][key]['decimal_preview'])
    print('STRICT_GATES',len(gates),'PASSED')
    print('SPECIFIC_PHYSICAL_CUTOFF = NOT_CERTIFIED')
if __name__=='__main__':main()
