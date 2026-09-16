#!/usr/bin/env python3
"""Round17: complete mixed high inverse using exact angular normalization.

All numerical acceptance uses SHA-locked standard-library 512-bit outward
interval arithmetic. Parent PDE bounds are inherited premises, not a new
independent audit. This program neither calls a parent solver main nor fits
fields, roots, or matrix columns. Mathematical estimates: RESULT.md.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]

def run(N: int=128) -> dict:
    if not isinstance(N,int) or N<128:
        raise ValueError('Proved range: integer N >= 128.')
    hashes=json.loads((BASE/'INPUT_FILES.json').read_text())
    for name,sha in hashes.items():
        if hashlib.sha256((BASE/name).read_bytes()).hexdigest()!=sha:
            raise RuntimeError('Input SHA mismatch: '+name)
    spec=importlib.util.spec_from_file_location('locked_dyadic',BASE/'inputs/interval_helpers_original.py')
    if spec is None or spec.loader is None:raise RuntimeError('Interval import failed')
    ih=importlib.util.module_from_spec(spec);spec.loader.exec_module(ih)
    I=ih.I
    def rd(d):
        if d['binary_scale']!=512:raise ValueError('Unexpected binary scale')
        return I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
    def up(d):return rd(d).upper()
    def min_upper(*xs):return I(min(I(x).hi for x in xs),raw=True)
    gates={}
    def lt(name,l,r):
        l,r=I(l),I(r);ok=l.hi<r.lo
        gates[name]={'left':l.dump(),'right':r.dump(),'strict':ok}
        if not ok:raise AssertionError(name)
    def encode(x):
        if isinstance(x,I):return x.dump()
        if isinstance(x,dict):return {k:encode(v) for k,v in x.items()}
        if isinstance(x,(list,tuple)):return [encode(v) for v in x]
        return x
    p=json.loads((BASE/'inputs/coupled_field_parent.json').read_text())
    tr=json.loads((BASE/'inputs/trace_tail_certificate_original.json').read_text())
    fd=json.loads((BASE/'inputs/same_phase_certificate_original.json').read_text())
    if p['campaign_round']!=16 or p['complete_mixed_high_cutoff']!=65536:
        raise ValueError('Wrong parent mixed realization')
    src={k:rd(vv) for k,vv in p['source_intervals'].items()}
    a,b,q,alpha,beta,s0,u,v=[src[k] for k in ('a','b','q','alpha','beta','s0','u','v')]
    A=I('1.0003');B=A/q;sa=-s0;pi=ih.pi_interval();sqrt2=I(2).sqrt()
    C=ih.expi(I(1)/4)/4
    rm=p['radial_multipliers'];geo=p['geometry_comparison'];pc=p['principal_comparison']
    cc=up(rm['c_modulus_bound']);Bm=up(rm['inner_b_bound']);Bp=up(rm['outer_b_bound'])
    Sp=up(rm['outer_s_bound']);dsm=up(rm['inner_s_error'])
    drm=up(rm['inner_r_reference_error']);drp=up(rm['outer_r_reference_error'])
    dh=up(pc['delta_h']);trans=up(pc['moving_output_divided_Hc_bound'])
    k3=rd(pc['outer_cubic_coefficient']);Pm=up(geo['p_reference_norm'])
    G=up(fd['principal_symbol']['phase_velocity_upper'])*up(fd['principal_symbol']['g_mu_derivative_upper'])
    dmin=I('0.99996')
    def p3(r):return I(5)/16*(r**3+r**-3)+I(3)/16*(r+r**-1)
    Pp=p3(B).upper()
    for key,value in [('a',a),('minus_alpha',-alpha),('minus_s0',sa),('v',v),('k3',k3)]:lt(key+'_positive',0,value)
    lt('inner_reference_circle',1,A);lt('outer_reference_circle',1,B)
    lt('inherited_inner_radial_unit',I('.1095'),rd(p['filled_inner_unit']['bminus_modulus_lower']))
    gamma_global=(C*pi/2).upper()
    lt('universal_angular_Schur_gate',gamma_global,I('.504236'))
    walls={}
    for side,r0,Aj,M in [('inner',a,A,I('.706')),('outer',b,B,I(7))]:
        w=tr['walls'][side];dev=up(w['radial_deviation']);rho=(dev/r0).upper()
        nu=up(w['actual_principal_relative_error']);t=Aj**-2;J=N//2
        lt(side+'_actual_radius_positive',0,r0-dev)
        lt(side+'_complete_radius_below_radial_majorant',r0+dev,M)
        D=ih.expi(I(1)/(4*(2*N+1))).upper()
        full_alt=(D+D*C/(N+I('.5')-J)*t/(1-t)+(2*pi).sqrt()*t**(J+1)/(1-t)).upper()
        refnorm=min_upper(sqrt2,full_alt)
        critical=1-1/Aj
        lt(side+'_variable_parameter_disc',rho,critical)
        variation=(sqrt2*rho/(critical-rho)).upper()
        varnorm=(refnorm+variation).upper()
        geom=(nu*refnorm+(1+nu)*variation).upper()
        lt(side+'_full_even_series_ratio',M*M/(2*N),1)
        even=((M*M+a*a)/(2*(2*N-1)*(1-M*M/(2*N)))).upper()
        df=math.prod(range(1,128,2))*math.prod(range(1,130,2))
        odd64=(M**129/df*ih.expi(M*M/(2*131))).upper()
        lt(side+'_full_odd_ratio_after64',M*M/(129*131),I('.5'))
        oddN=(odd64/(2**(N-64))).upper()
        odd=(2*(1+nu)*varnorm*oddN/(I(3)/4).sqrt()).upper()
        evenabs=1+M*M/(2*(2*N-1)*(1-M*M/(2*N)))
        imag=(odd*evenabs).upper()
        eps=(geom+(1+nu)*varnorm*even+odd).upper()
        gamma_geom=(C/(N+I('.5'))*t/(1-t)).upper()
        gamma=min_upper(gamma_global,gamma_geom)
        inv=(1/(1-gamma)).upper()
        lt(side+'_reference_angular_inverse_gate',gamma,1)
        lt(side+'_imaginary_tail_upper_positive',0,imag)
        lt(side+'_imaginary_tail_bound',imag,I('1e-120'))
        walls[side]={
            'reference_radius':r0,'phase_radius':Aj,'radial_deviation':dev,
            'relative_radial_deviation':rho,'actual_factor_error':nu,
            'coefficient_t':t,'finite_bound_split_J':J,'Wallis_diagonal_upper':D,
            'reference_full_angular_norm':refnorm,'alternative_full_angular_bound':full_alt,
            'constant_parameter_radius':critical,'variable_angular_error':variation,
            'variable_full_angular_norm':varnorm,'complete_geometric_normalized_error':geom,
            'radial_power_majorant':M,'complete_even_radial_difference':even,
            'entire_odd_mode64':odd64,'entire_odd_after_cutoff':oddN,
            'complete_odd_normalized_trace':odd,'complete_normalized_real_trace_error':eps,
            'complete_normalized_imaginary_trace_bound':imag,
            'universal_offdiagonal_bound':gamma_global,'geometric_offdiagonal_bound':gamma_geom,
            'selected_offdiagonal_bound':gamma,'reference_angular_high_inverse_bound':inv,
            'angular_inverse_tail_after_J_inclusive':{str(j):(gamma**(j+1)/(1-gamma)).upper() for j in [0,8,32,64,128,256]}
        }
    wm,wp=walls['inner'],walls['outer']
    Lm=wm['reference_angular_high_inverse_bound'];Lp=wp['reference_angular_high_inverse_bound']
    em=wm['complete_normalized_real_trace_error'];ep=wp['complete_normalized_real_trace_error']
    Um=wm['reference_full_angular_norm'];Up=wp['reference_full_angular_norm']
    im=wm['complete_normalized_imaginary_trace_bound'];ip=wp['complete_normalized_imaginary_trace_bound']
    e11=(Lm*(em+dsm/sa*(Um+em)+cc*Bm/(sa*v)*im)).upper()
    e12=(Lm*(Pm*em+drm/sa*(Um+em)+Bm/(sa*v)*im)).upper()
    e21=(Lp*((1+dh)*Sp/k3*(Up+ep)+((1+dh)*cc*Bp/(v*k3)+G*cc*cc/((-alpha)*v*v*dmin*k3))*ip)).upper()
    # Exact orthonormal Legendre multiplication coefficients, not their limit.
    da=I(1)/((2*N-5)*(2*N-3))
    factor=(1+da)*(1+da).sqrt();p1=I(15)/16*factor-I(3)/4
    deltaP=((factor-1)+I(16)/5*p1*(B**-2+B**-4)+factor*B**-6).upper()
    e22=(deltaP+Lp*((dh*beta*Pp+(1+dh)*(drp+trans))*Up/k3+(1+dh)*(beta*Pp+drp+trans)*ep/k3+((1+dh)*Bp/(v*k3)+G*u.ab()/((-alpha)*v*v*dmin*k3))*ip)).upper()
    PA=(A**3).upper()
    Z=[[(e11+PA*e21).upper(),(e12+PA*e22).upper()],[e21,e22]]
    row1=(Z[0][0]+Z[0][1]/8).upper();row2=(8*Z[1][0]+Z[1][1]).upper()
    defect=ih.maximum(row1,row2).upper()
    cm=up(pc['coanalytic_inverse_bounds'][0]);cp=up(pc['coanalytic_inverse_bounds'][1])
    leftm=(Lm*cm/sa).upper();leftp=(Lp*cp/(v*k3)).upper()
    pre=((1+PA/8)*ih.maximum(leftm,leftp)).upper()
    inverse=(pre/(1-defect)).upper()
    lt('inner_normalized_trace_error',em,I('.181107'))
    lt('outer_normalized_trace_error',ep,I('.12015'))
    lt('complete_weighted_row1',row1,I('.621633'))
    lt('complete_weighted_row2',row2,I('.873399'))
    lt('complete_coupled_high_gate',defect,I('.873399'))
    lt('complete_coupled_high_inverse',inverse,I('22.318'))
    return encode({
        'campaign_id':'WEB-B01-GOAL20-20260915','campaign_round':17,
        'version':'v030_goal20_abel_normalized_high_block',
        'arithmetic':'512-bit outward dyadic integer intervals; no floating acceptance',
        'input_sha256':hashes,'source_intervals':src,
        'scope':'Same operator-defined round09 endpoint; no new physical configuration',
        'mixed_operator':'Exact same local v029 coupled_field_tail mixed realization',
        'field_convention':'V=q_dotlambda+Vscr[x+c*y]; c frozen at the endpoint; x,y real coefficient sequences',
        'high_input':'y,x from N','high_output':'inner reality from N; outer moving phase from N+3',
        'norm':'max(||y||l2/8,||x||l2); raw high output same weighted product',
        'complete_mixed_high_cutoff':N,'wall_bounds':walls,
        'physical_multipliers_used':{'inner_s_error':dsm,'inner_r_error':drm,'outer_s_bound':Sp,'outer_r_error':drp,'Hfac_error':dh,'moving_output_divided_Hc':trans,'inner_reference_P3_norm':Pm,'outer_reference_P3_norm':Pp,'exact_inner_P3_operator_norm':PA,'exact_outer_P3_shift_error':deltaP,'outer_cubic_normalizer':k3},
        'block_error_before_triangular_inverse':[[e11,e12],[e21,e22]],
        'block_error_after_triangular_inverse':Z,
        'complete_weighted_row_bounds':[row1,row2],
        'complete_preconditioned_error_upper':defect,
        'left_diagonal_preconditioner_rows':[leftm,leftp],
        'complete_left_preconditioner_norm_upper':pre,
        'complete_mixed_high_inverse_norm_upper':inverse,
        'mixed_inverse_tail_after_J_inclusive':{str(j):(pre*defect**(j+1)/(1-defect)).upper() for j in [0,8,32,64,128,256,512]},
        'finite_exact_Schur_dimension':2*N+3,'strict_gates':gates,'all_gates_pass':True,
        'all_cutoffs_N_ge_128_by_monotone_bounds':True,
        'finite_Schur_entries_computed':False,'finite_Schur_inverse_certified':False,
        'old_131_array_is_this_Schur':False,'new_F_zero_or_all_c_fin_zero':False,
        'original_plane_wave_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE',
        'execution_scope':'New scalar whole-operator bounds; inherited PDE premises; no numerical summation of infinite inverse or recomputation of old field/root solvers.'
    })

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--N',type=int,default=128)
    args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    data=run(args.N)
    (args.out/'abel_coupled_high_certificate.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('Locked inputs SHA-256: PASS')
    print('New strict gates:',len(data['strict_gates']))
    print('Same complete mixed system; N =',args.N)
    print('Complete preconditioned error:',data['complete_preconditioned_error_upper']['decimal_preview'])
    print('Complete high inverse:',data['complete_mixed_high_inverse_norm_upper']['decimal_preview'])
    print('Exact finite Schur dimension:',data['finite_exact_Schur_dimension'])
    print('Full finite Schur, all c_fin, new F=0: NOT_CERTIFIED')
    print('Independent audit: NOT_RUN')
if __name__=='__main__':main()
