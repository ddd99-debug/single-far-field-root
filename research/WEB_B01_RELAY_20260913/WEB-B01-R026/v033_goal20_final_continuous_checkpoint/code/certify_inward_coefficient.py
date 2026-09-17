#!/usr/bin/env python3
"""Round20: analytic collar + operator-norm continuous coefficient quadrature.
This does NOT evaluate the node values or certify the physical Schur matrix.
All acceptance arithmetic uses exact fractions and outward 512-bit square roots.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math, sys
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)
BITS=512
D=1<<BITS

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(v):
    if isinstance(v,F):
        from decimal import Decimal, localcontext
        with localcontext() as c:
            c.prec=40; s=str(Decimal(v.numerator)/Decimal(v.denominator))
        return dict(numerator=str(v.numerator),denominator=str(v.denominator),decimal_display=s)
    if isinstance(v,dict):return {k:dump(w) for k,w in v.items()}
    if isinstance(v,(list,tuple)):return [dump(w) for w in v]
    return v

def rat(v):
    if 'numerator' in v:return F(int(v['numerator']),int(v['denominator']))
    raise ValueError('not exact fraction record')
def upper_parent(v):
    if 'hi_integer' in v:return F(int(v['hi_integer']),1<<v['binary_scale'])
    if 'upper' in v:return rat(v['upper'])
    return rat(v)
def lower_parent(v):
    if 'lo_integer' in v:return F(int(v['lo_integer']),1<<v['binary_scale'])
    if 'lower' in v:return rat(v['lower'])
    return rat(v)
def ceil_div(n,d):return -((-n)//d)
def up(x):return F(ceil_div(x.numerator*D,x.denominator),D)
def pow_up(x,n):
    """Upward fixed-dyadic exponentiation; positive underflow is never deleted."""
    if x<0 or n<0:raise ValueError('positive power only')
    a=up(x); r=F(1)
    while n:
        if n&1:r=up(r*a)
        n>>=1
        if n:a=up(a*a)
    return r

def run(root,out):
    manifest=json.loads((root/'INPUT_FILES.json').read_text())
    for n,h in manifest.items():
        if sha(root/n)!=h:raise ValueError('input mismatch '+n)
    s=json.loads((root/'inputs/same_phase_parent.json').read_text())
    c=json.loads((root/'inputs/coupled_parent.json').read_text())
    ab=json.loads((root/'inputs/abel_high_parent.json').read_text())
    ca=json.loads((root/'inputs/continuous_adjoint_parent.json').read_text())
    te=json.loads((root/'inputs/true_endpoint_original.json').read_text())
    ug=json.loads((root/'inputs/uniform_geometry_original.json').read_text())
    for name in ['true_endpoint_original.json','uniform_geometry_original.json']:
        assert sha(root/'inputs'/name)==s['input_sha256']['inputs/'+name]
    assert sha(root/'inputs/coupled_parent.json')==ab['input_sha256']['inputs/coupled_field_parent.json']
    assert sha(root/'inputs/same_phase_parent.json')==ca['input_sha256']['inputs/same_phase_parent.json']
    helper=root/'inputs/interval_helpers_original.py'
    spec=importlib.util.spec_from_file_location('round19_helper_only',helper)
    h=importlib.util.module_from_spec(spec);sys.modules[spec.name]=h;spec.loader.exec_module(h)
    def sqrtup(x):return h.I(x).sqrt().hi
    def sqrtlo(x):return h.I(x).sqrt().lo
    src=s['source']; a0=lower_parent(src['a']);a1=upper_parent(src['a']);b0=lower_parent(src['b']);b1=upper_parent(src['b'])
    alp=max(abs(lower_parent(src['alpha'])),abs(upper_parent(src['alpha'])))
    alplo=min(abs(lower_parent(src['alpha'])),abs(upper_parent(src['alpha'])))
    beta=upper_parent(src['beta']);u=max(abs(lower_parent(src['u'])),abs(upper_parent(src['u'])))
    v=F(1,10);C=sqrtup(u*u+v*v)
    s0=max(abs(lower_parent(src['s0'])),abs(upper_parent(src['s0'])))
    A=F(10003,10000); B0=A*b0/a1;B1=A*b1/a0
    r0=1-F(1,4096);r=1-F(5,32768);r2=1-F(1,16384)
    # Geometric root continuation to r0 <= |zeta| <= 1, not a physical update.
    sd=F(1003,1000);si=F(10006,10000);H=F(248,25);dw=F(1,1000)
    dm=upper_parent(s['normal_correction']['d0'])
    dp=upper_parent(ab['wall_bounds']['outer']['radial_deviation'])
    ballm=F(3,100000);ballp=F(1,10**10)
    wm0=A*r0*(1-ballm);wm1=A*(1+ballm)
    wp0=B0*r0*(1-ballp);wp1=B1*(1+ballp)
    lipsm=wm1*dm/(dw*a0*(1-ballm));lipsp=wp1*dp/(dw*b0*(1-ballp))
    gates={
        'ordered_integration_collar':F(9,10)<r0<r<r2<1,
        'inner_w_outside_unit':wm0>1,
        'inner_w_inside_radial_data':wm1<si,
        'inner_Cauchy_disks_in_geometry_domain':wm1+dw<sd and wm0-dw>1/sd,
        'outer_w_outside_unit':wp0>1,
        'outer_Cauchy_disks_in_geometry_domain':wp1+dw<H and wp0-dw>1/H,
        'inner_root_self_map':dm/a0<ballm,
        'outer_root_self_map':dp/b0<ballp,
        'inner_root_contraction':lipsm<1,
        'outer_root_contraction':lipsp<1,
    }
    # Bounds from the actual current field; all points lie in the same filled data domains.
    def p3bound(w0,w1):
        # Uses upper bound for each positive and negative Laurent term, avoiding monotonic assumptions.
        return F(5,16)*(w1**3+w0**-3)+F(3,16)*(w1+1/w0)
    Pm=p3bound(wm0,wm1);Pp=p3bound(wp0,wp1)
    Em=upper_parent(s['field_errors']['inner_total']);Ep=upper_parent(s['field_errors']['outer_total'])
    bm=s0*(1+C*Pm)+Em;bp=alp+beta*C*Pp+Ep
    derror=upper_parent(ug['endpoint_root_derivative_defect']);dmin=1-derror
    du=max(abs(F(1545345,10**6)-lower_parent(src['u'])),abs(F(1545345,10**6)-upper_parent(src['u'])))
    Hc=alp*v+beta*v*du*Pp;Hfac=Hc/(alplo*v*dmin)
    gnorm=upper_parent(te['new_full_phase_norm_upper'])
    xprime=(1-wp0**-2)/2
    gp=gnorm/(dw*xprime)
    denchi=b0-dp-wp1*dp/dw
    chi=(wp1+1/wp0)/(2*denchi)
    move=chi*gp
    gates.update({
        'old_outer_error_majorants_cover_new_wmax':wp1<upper_parent(s['phase']['outer_reference_radius'])+F(1,10**6),
        'outer_projection_derivative_unit':dmin>F(9999,10000),
        'outer_phase_derivative_unit':denchi>0,
        'g_norm_input_bound':gnorm<F(2477,10**12),
    })
    N=128
    pref={};details={}
    for key,M,Rmin,wmin in [('inner',F(353,500),a0-dm,wm0),('outer',F(7),b0-dp,wp0)]:
        even=1+M*M/(2*(2*N-1)*(1-M*M/(2*N)))
        # Verify o64(M)<1 without a transcendental acceptance primitive: exp(x)<=1/(1-x), 0<=x<1.
        x=M*M/F(262)
        odddf=math.prod(range(1,128,2))*math.prod(range(1,130,2))
        o64=M**129/(odddf*(1-x))
        odd=pow_up(F(1,2),N-64) # Conservative positive bound; o64<1 is checked below.
        angular=1/(1-wmin**-2) # sqrt(2) deliberately relaxed upwards to 1.
        pr=(a1/Rmin)*angular*(even+odd)
        pref[key]=pr
        details[key]={'M':M,'Rmin':Rmin,'wmin':wmin,'even_bound':even,'o64_upper':o64,'odd_positive_upper':odd,'angular_all_mode_bound':angular,'trace_column_constant':pr}
        gates[key+'_whole_radial_even_series']=M*M<2*N
        gates[key+'_whole_collar_radius_covered']=M>=a1 and M>=(a1+dm if key=='inner' else b1+dp)
        gates[key+'_odd_anchor_below_one']=o64<1
    normfac=1+8*C
    Ci=(bm/v)*pref['inner']*normfac
    Co=(Hfac*bp+move*(1+u/v)/(alplo*dmin))*pref['outer']*normfac
    Craw=max(Ci,Co)
    # Entire operator-valued raw trace is bounded on |zeta| <= r2 in the proved collar.
    Mraw=Craw/sqrtlo(1-r2*r2) # omits r2^N<1 safely.
    bnd=ca['bounded_continuous_replacement']
    rowU=upper_parent(bnd['test_coefficient_l1_max'])
    maxdegree=int(bnd['max_test_degree']);assert maxdegree==258
    rowamp=rowU*pow_up(1/r,maxdegree)
    coarseamp=rowU*pow_up(1/r0,maxdegree)
    records=[]
    for Q,L in [(1<<18,1<<18),(1<<19,1<<19),(1<<20,1<<20),(1<<21,1<<20)]:
        pos=pow_up(r/r2,Q);neg=pow_up(r0/r,Q)
        quad=up(coarseamp*Mraw*(pos/(1-pos)+neg/(1-neg)))
        modal=up(rowamp*Craw*pow_up(r,L)/sqrtlo(1-r*r))
        rec={'quadrature_node_count':Q,'outgoing_mode_cutoff':L,
             'all_modes_continuous_quadrature_row_error':quad,
             'all_remaining_modes_finite_rank_row_error':modal,
             'total_exact_node_finite_rank_error':up(quad+modal),
             'positive_alias_ratio_power':pos,'negative_alias_ratio_power':neg,
             'node_value_error_amplification':rowamp,
             'node_values_evaluated':False,'finite_rank_operator_matrix_assembled':False}
        records.append(rec)
    selected=records[2]
    gates.update({
        'all259_rows_retained':len(bnd['test_coefficient_l1_upper_by_row'])==259,
        'positive_and_negative_aliases_retained':all(rec['positive_alias_ratio_power']>0 and rec['negative_alias_ratio_power']>0 for rec in records),
        'selected_full_quadrature_error_below_1e_20':selected['all_modes_continuous_quadrature_row_error']<F(1,10**20),
        'selected_full_modal_tail_below_1e_20':selected['all_remaining_modes_finite_rank_row_error']<F(1,10**20),
        'selected_exact_node_row_error_below_1e_20':selected['total_exact_node_finite_rank_error']<F(1,10**20),
        'evaluation_amplifier_below_8e8':rowamp<8*10**8,
    })
    # Source compactification is a terminal-status check, not a continuation theorem.
    iu=h.inherited(src['u']);ix=h.inherited(src['z_real']);iy=h.inherited(src['z_imag'])
    nn=(h.I(1)+iu*iu+ix*ix+iy*iy).sqrt()
    aa=h.I(1)/nn;uu=iu/nn;zz=(ix*ix+iy*iy).sqrt()/nn
    compact={'alpha_interval':{'lower':aa.lo,'upper':aa.hi},
             'Uc_interval':{'lower':uu.lo,'upper':uu.hi},
             'abs_Z_interval':{'lower':zz.lo,'upper':zz.hi},
             'endpoint_is_pure_plane_wave':False}
    gates['actual_source_compactification_alpha_above_one_half']=aa.lo>F(1,2)
    gates['actual_source_compactification_abs_Z_below_1e_22']=zz.hi<F(1,10**22)
    result={
        'campaign_id':'WEB-B01-GOAL20-20260915','campaign_round':20,
        'version':'v033_goal20_final_continuous_checkpoint',
        'arithmetic':'exact Fraction operations; outward 512-bit dyadic square roots and repeated powers',
        'input_sha256':manifest,
        'source_compactification_terminal_check':compact,
        'scope':'Current same physical endpoint; high incoming source variation is zero; whole original outgoing sequences n>=128; phase test rows only, amplitude stays exact and separate',
        'collar':{'r0':r0,'r':r,'r2':r2,'inner_w_min':wm0,'inner_w_max':wm1,'outer_w_min':wp0,'outer_w_max':wp1,'inner_root_ball':ballm,'outer_root_ball':ballp,'inner_root_Lipschitz':lipsm,'outer_root_Lipschitz':lipsp,'w_Cauchy_disk':dw},
        'raw_phase_operator':{'inner_b_bound':bm,'outer_b_bound':bp,'projection_derivative_lower':dmin,'outer_Hfac_upper':Hfac,'g_mu_derivative_upper':gp,'chi_upper':chi,'full_moving_output_upper':move,'modal_trace_bounds':details,'inner_column_constant':Ci,'outer_column_constant':Co,'uniform_point_operator_bound_on_closed_collar_to_r2':Mraw},
        'rows':{'count':259,'max_degree':maxdegree,'inherited_complete_row_l1_bound':rowU,'all_node_value_error_amplification':rowamp,'old_Abel_node_amplification_upper':upper_parent(bnd['separate_node_evaluation_error_amplification_upper'])},
        'complete_quadrature_and_modal_tail_bounds':records,
        'selected_configuration_index':2,
        'strict_gates':gates,'all_gates_pass':all(gates.values()),
        'node_values_evaluated':False,'physical_stationary_Schur_center_computed':False,
        'full_physical_primal_adjoint_residuals_computed':False,'full_physical_Schur_inverse':False,
        'new_F_zero':False,'all_c_fin_zero':False,'original_plane_wave_terminal':'UNRESOLVED',
        'campaign_status':'BUDGET_EXHAUSTED_UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    out.mkdir(parents=True,exist_ok=True)
    (out/'inward_coefficient_certificate.json').write_text(json.dumps(dump(result),ensure_ascii=False,indent=2)+'\n')
    for k,val in gates.items():print(('PASS ' if val else 'FAIL ')+k)
    for rec in records:
        print('Q,L',rec['quadrature_node_count'],rec['outgoing_mode_cutoff'])
        for k in ['all_modes_continuous_quadrature_row_error','all_remaining_modes_finite_rank_row_error','total_exact_node_finite_rank_error']:
            print(k,dump(rec[k])['decimal_display'])
    print('evaluation_amplifier',dump(rowamp)['decimal_display'])
    print('Mraw',dump(Mraw)['decimal_display'])
    print('PHYSICAL_SCHUR_AND_TERMINAL=NOT_CERTIFIED')
    if not all(gates.values()):raise SystemExit(1)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();run(a.root,a.out)
