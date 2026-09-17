#!/usr/bin/env python3
"""Whole-X_H physical amplitude and its COMPLETE adjoint residual row.

Reads exact predecessor bytes. It does not run preceding research programs,
recompute Gaussian nodes, form a new inverse, or perform publication.
Fractions and directed rational bounds, not decimal displays, are authoritative.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import sys
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
from typing import Any

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
BITS = 512
DEN = 1 << BITS
CAMPAIGN = 'WEB-B01-GOAL20B-20260916'
VERSION = 'full_amplitude_feedback_v001'

def rat(o: Any) -> F:
    if isinstance(o, F): return o
    if isinstance(o, dict):
        if 'numerator' in o: return F(int(o['numerator']), int(o['denominator']))
        if 'lo_integer' in o:
            if int(o['lo_integer']) != int(o['hi_integer']):
                raise ValueError('An interval must not be silently replaced by an endpoint')
            return F(int(o['lo_integer']), 1 << int(o['binary_scale']))
    if isinstance(o, (int, str)): return F(o)
    raise TypeError(type(o))

def interval(o: Any) -> tuple[F,F]:
    if isinstance(o, dict) and 'lo_integer' in o:
        d = 1 << int(o['binary_scale'])
        lo, hi = F(int(o['lo_integer']), d), F(int(o['hi_integer']), d)
        if lo > hi: raise ValueError('Reversed interval')
        return lo, hi
    if isinstance(o, dict) and 'lower' in o and 'upper' in o:
        lo, hi = rat(o['lower']), rat(o['upper'])
        if lo > hi: raise ValueError('Reversed rational interval')
        return lo, hi
    x = rat(o); return x, x

def absmax(o: Any) -> F:
    lo, hi = interval(o); return max(abs(lo), abs(hi))

def absmin(o: Any) -> F:
    lo, hi = interval(o)
    if lo <= 0 <= hi: raise ValueError('Denominator interval meets zero')
    return min(abs(lo), abs(hi))

def up(x: F) -> F:
    x = F(x)
    return F(-((-x.numerator * DEN)//x.denominator), DEN)

def sqrt_bounds(x: F) -> tuple[F,F]:
    x = F(x)
    if x < 0: raise ValueError('Negative square root')
    k = math.isqrt((x.numerator << (2*BITS)) // x.denominator)
    lower = F(k,DEN)
    upper = lower if lower*lower == x else F(k+1,DEN)
    assert lower*lower <= x <= upper*upper
    return lower,upper

def su(x: F) -> F: return sqrt_bounds(x)[1]

def exp_upper(x: F) -> F:
    """Complete positive Taylor sum, with an explicit geometric remainder."""
    x = F(x)
    if x < 0: raise ValueError('Only nonnegative exponential arguments used')
    term = F(1); total = F(1)
    for n in range(1,4097):
        term *= x/n; total += term
        nxt = term*x/(n+1)
        rho = x/(n+2)
        if rho < 1 and nxt/(1-rho) < F(1,1 << (BITS+24)):
            return up(total+nxt/(1-rho))
    raise RuntimeError('Finite exponential computation did not reach its declared tail')

def display(x: F) -> str:
    with localcontext() as c:
        c.prec=48
        return str(Decimal(x.numerator)/Decimal(x.denominator))

def encode(o: Any) -> Any:
    if isinstance(o,F):
        return {'numerator':str(o.numerator),'denominator':str(o.denominator),'decimal_display':display(o)}
    if isinstance(o,dict): return {str(k):encode(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)):return [encode(v) for v in o]
    return o

def read_matrix(p: Path) -> list[list[F]]:
    tokens=p.read_text().split()
    m,n=map(int,tokens[:2]);vals=tokens[2:]
    if len(vals)!=m*n: raise ValueError(f'Matrix length mismatch: {p}')
    return [[F(v) for v in vals[i*n:(i+1)*n]] for i in range(m)]

def geometric_moments(z: F,N: int) -> list[F]:
    """Exact sum_{n>=N} n^j z^n, j=0,1,2,3. No cutoff of the sum."""
    if not 0<z<1:raise ValueError('Geometric rate outside (0,1)')
    h=1-z
    e=[1/h,z/h**2,z*(1+z)/h**3,z*(1+4*z+z*z)/h**4]
    return [z**N*sum(F(math.comb(j,l))*N**(j-l)*e[l] for l in range(j+1)) for j in range(4)]

def odd_trace_tail(N:int,ahi:F,rlo:F,rhi:F,A:F,V0:F) -> dict[str,F|int]:
    """All real-wall imaginary outgoing modes n>=N, l2 -> C0.

    Exact Im(H_n(r)/H_n(a)) formula uses j_n(r),j_n(a) and both
    Hankel denominators. The two factorially small terms are kept positive.
    """
    ff=math.prod(range(1,2*N,2))*math.prod(range(1,2*N+2,2))
    e1=exp_upper(rhi*rhi/(2*(2*N+3)))
    e2=exp_upper(ahi*ahi/(2*(2*N+3)))
    t1=ahi*rhi/A;t2=ahi**3/(A*rlo)
    c1=ahi*e1;c2=ahi*(ahi/rlo)*V0*e2
    first=su(F(2*N+1,2))*(c1*t1**N+c2*t2**N)/ff
    ratio=su(F(2*N+3,2*N+1))*max(t1,t2)/((2*N+1)*(2*N+3))
    if not 0<ratio<1:raise ValueError('Odd-mode geometric ratio not valid')
    dlow=sqrt_bounds(1-ratio*ratio)[0]
    # Keep the tiny rational numerator. Do not round a positive outgoing tail to zero.
    tail=first/dlow
    return dict(N=N,first_mode_upper=first,successive_ratio_upper=ratio,
                entire_l2_tail_upper=tail,t1=t1,t2=t2,
                exponential_majorant_1=e1,exponential_majorant_2=e2)

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--web-root',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    root=args.web_root.resolve();out=args.out.resolve()
    if out.exists() and any(out.iterdir()):raise FileExistsError('Refusing nonempty output directory')
    manifest=json.loads((Path(__file__).resolve().parent.parent/'INPUT_FILES.json').read_text())
    data={};paths={};hashes={}
    for e in manifest['files']:
        p=root/e['web_relative_path'];raw=p.read_bytes();sha=hashlib.sha256(raw).hexdigest()
        if len(raw)!=e['bytes'] or sha!=e['sha256']:raise ValueError(f'Input mismatch: {p}')
        paths[e['alias']]=p;hashes[e['web_relative_path']]=sha
        if p.suffix=='.json':data[e['alias']]=json.loads(raw)
    b1,b4,b5,b9,d10,b10,b12,hp=[data[k] for k in ['density','bridge','geometry','rankone','domain','amplitude','centre','high_phase']]
    bindings=[]
    # Every cross-reference among actual loaded original inputs is checked when present.
    for name,j in data.items():
        for rel,sha in j.get('input_sha256',{}).items():
            if rel in hashes:
                if sha!=hashes[rel]:raise ValueError(f'Parent linkage mismatch: {name}: {rel}')
                bindings.append(f'{name}:{rel}')
    if b10['bounds_sha256']!=hashes[next(e['web_relative_path'] for e in manifest['files'] if e['alias']=='domain')]:
        raise ValueError('Amplitude/domain identity failed')
    bindings.append('amplitude:exact-domain-hash')
    src=d10['source_intervals']
    for name,j,key in [('geometry',b5,'source_intervals'),('bridge',b4,'source_intervals'),('rankone',b9,'source_intervals'),('high_phase',hp,'source_bounds')]:
        for k in ['a','b','alpha','u','v']:
            if interval(j[key][k])!=interval(src[k]):raise ValueError(f'Physical-source mismatch: {name}:{k}')
            bindings.append(f'physical-source:{name}:{k}')
    amap=list(range(256))+list(range(384,640))+[768,769,770]
    if b10['complete_original_515_basis_map']!=amap:raise ValueError('Original amplitude basis map differs')
    amp=b10['all515_exact_continuous_amplitude_intervals']
    if len(amp)!=515:raise ValueError('Missing finite amplitude coordinates')
    Yfile=read_matrix(paths['Y']);R=read_matrix(paths['Rhat'])
    if len(Yfile)!=256 or any(len(x)!=259 for x in Yfile):raise ValueError('Y file is columns, expected 256x259')
    if len(R)!=259 or any(len(x)!=259 for x in R):raise ValueError('Rhat shape')
    Yamp=[row[258] for row in Yfile]  # actual row258 of transposed Y, zero beyond its original support
    alo,ahi=interval(src['a']);alpha=absmin(src['alpha']);v=rat('0.1');A=rat('1.0003')
    u=absmax(src['u']);ug=abs(rat(d10['source_centre']['u']))
    sigma=rat(d10['ellipse']);ds=rat(d10['geometry_height_majorant'])
    rglo=rat(d10['radial_lower']);dg_ellipse=rat(d10['denominator_lower_on_entire_filled_ellipse'])
    real=b5['inner_phase_transfer'];dr=rat(real['d_full']);eps=rat(real['epsilon0'])
    rlo=alo-dr;rhi=ahi+dr
    V0=up(1+exp_upper(ahi)*(exp_upper(2*dr)-1));V1=up(2*exp_upper(ahi+2*dr))
    tau_real=ahi/(A*rlo);mom=geometric_moments(tau_real**2,128)
    base_sqrt=su(mom[1]+mom[0]/2)
    deriv_sqrt=su(mom[3]+F(5,2)*mom[2]+2*mom[1]+mom[0]/2)
    trace0=up((ahi/rlo)*V0*base_sqrt)
    trace1=up((ahi/rlo)*(V1*base_sqrt+V0*deriv_sqrt/rlo))
    odd128=odd_trace_tail(128,ahi,rlo,rhi,A,V0)
    odd256=odd_trace_tail(256,ahi,rlo,rhi,A,V0)
    I128=odd128['entire_l2_tail_upper'];I256=odd256['entire_l2_tail_upper']
    # Analytic Legendre orthogonality is applied to the radial multiplier, NOT to |P_n| sigma^n.
    V0s=up(1+exp_upper(ahi)*(exp_upper(2*ds)-1))
    tau=ahi/(A*rglo*sigma)
    C=up(73*su(F(2))*sigma**36*(ahi/rglo)*V0s/(alpha*dg_ellipse*(1-1/sigma)))
    real_tail=C*tau**256/sqrt_bounds(1-tau*tau)[0]
    dg_real=rat(b5['source_centre_inner_denominator_lower'])
    tail_x_odd=73*ug*I256/(v*alpha*dg_real)
    tail_y=73*(ug*ug+v*v)*I256/(v*alpha*dg_real)
    # Reuse ALL validated128..255 comparison coefficients; no new Gaussian nodes.
    finite_y=[absmax(amp[n]) for n in range(128,256)]
    finite_x=[absmax(amp[256+n]) for n in range(128,256)]
    fy2=sum(x*x for x in finite_y);fx2=sum(x*x for x in finite_x)
    norm_y=su(fy2+tail_y*tail_y)
    norm_x=su(fx2+(real_tail+tail_x_odd)**2)
    comparison=up(8*norm_y+norm_x)
    # Entire physical numerator and denominator transport, on all high modes.
    Cp=(1+max(u,ug)/v)/alpha
    Wrad=rat(b1['density_jet']['complete_radial_correction_upper'])
    Delta_rad=rat(b4['inner_radial_E10006_upper'])
    dd=up(Cp*(Wrad+Delta_rad)+rat(b5['denominator_difference_upper']))
    dphys=rat(b1['all_mode_trial_bound']['actual_Pu_b_lower'])
    deltaN=up((eps*trace1+(u+ug+8*(u*u+ug*ug+2*v*v))*I128/v)/alpha)
    Ng=up((trace0+(ug+8*(ug*ug+v*v))*I128/v)/alpha)
    transport=up(73*(deltaN/dphys+Ng*dd/(dphys*dg_real)))
    physical=up(comparison+transport)
    # Keep Y_amp D, using the ORIGINAL continuous physical phase response bounds.
    ph=hp['bounded_continuous_replacement']
    Mi=rat(ph['complete_high_phase_inner_bound']);Mo=rat(ph['complete_high_phase_outer_bound'])
    yi=su(sum(x*x for x in Yamp[:128]));yo=su(sum(x*x for x in Yamp[128:]))
    YD=up(yi*Mi+yo*Mo)
    residual=up(physical+YD)
    nr=[rat(x['nu_upper']) for x in b9['all259_rankone_intervals_and_error_rows']]
    if len(nr)!=259 or any(x<0 for x in nr):raise ValueError('nu inclusion format')
    dnu=1-nr[256]
    if dnu<=0:raise ValueError('Rank-one denominator not certified')
    weights=[F(8)]*128+[F(1)]*128+[F(10**6),F(100),F(10)]
    ac=[abs(R[i][258])/weights[i] for i in range(259)]
    if len(b10['all259_preconditioned_channel_rows'])!=259:raise ValueError('Missing parent row bounds')
    for i,row in enumerate(b10['all259_preconditioned_channel_rows']):
        if ac[i]!=rat(row['original_amplitude_preconditioner_coefficient_abs']):
            raise ValueError(f'Amplitude Rhat column binding failed, row{i}')
    rows=[]
    Dinv=F('22.318')
    high_inverse=data['high_inverse']
    if interval(high_inverse['complete_mixed_high_inverse_norm_upper'])[1] >= Dinv:
        raise ValueError('Inherited complete physical high inverse bound is not22.318')
    invrel=next(e['web_relative_path'] for e in manifest['files'] if e['alias']=='high_inverse')
    if hp['input_sha256']['inputs/abel_high_parent.json']!=hashes[invrel]:
        raise ValueError('Physical phase/high inverse realization mismatch')
    bindings.append('same-physical-high-inverse-and-phase-realization')
    for i in range(259):
        factor=up(ac[i]+nr[i]*ac[256]/dnu)
        dual=up(factor*residual)
        gain=up(dual*Dinv)
        rows.append(dict(row=i,original_scaled_amplitude_column_abs=ac[i],
                         complete_rankone_left_column_upper=factor,
                         amplitude_part_of_complete_preconditioned_dual_upper=dual,
                         matrix_and_rhs_feedback_gain_upper=gain))
    maxgain=max(x['matrix_and_rhs_feedback_gain_upper'] for x in rows)
    maxdual=max(x['amplitude_part_of_complete_preconditioned_dual_upper'] for x in rows)
    imax=max(range(259),key=lambda i:rows[i]['matrix_and_rhs_feedback_gain_upper'])
    budget=rat(b12['remaining_full_feedback_allocation'])
    gates=[]
    def gt(name:str,l:F,r:F)->None:
        passed=l>r;gates.append(dict(name=name,relation='>',left=l,right=r,passed=passed))
        if not passed:raise ArithmeticError(name)
    def lt(name:str,l:F,r:F)->None:
        passed=l<r;gates.append(dict(name=name,relation='<',left=l,right=r,passed=passed))
        if not passed:raise ArithmeticError(name)
    gt('physical_real_inner_radius',rlo,F(0))
    lt('whole_mode_real_evaluation_rate',tau_real,F(1))
    gt('comparison_analytic_sigma',sigma,F(1))
    lt('orthogonal_tail_geometric_rate',tau,F(1))
    gt('comparison_filled_denominator',dg_ellipse,F(4))
    gt('comparison_real_denominator',dg_real,F(9))
    gt('physical_real_denominator',dphys,F(9))
    for N,od in [(128,odd128),(256,odd256)]:
        gt(f'outgoing_odd_tail_{N}_kept_strictly_positive',od['entire_l2_tail_upper'],F(0))
        lt(f'outgoing_odd_ratio_{N}',od['successive_ratio_upper'],F('0.0001'))
        lt(f'outgoing_odd_tail_{N}_bounded',od['entire_l2_tail_upper'],F(1,10**150))
    lt('complete_comparison_amplitude_on_all_high_modes',comparison,F('0.000003'))
    lt('physical_comparison_transfer_on_all_high_modes',transport,F('0.0000003'))
    lt('whole_physical_amplitude_row_on_all_high_modes',physical,F('0.000003'))
    lt('complete_Y_amplitude_D_not_deleted',YD,F('0.0000002'))
    lt('complete_physical_amplitude_dual_residual',residual,F('0.00000301'))
    gt('same_actual_nu_source_denominator',dnu,F('0.9'))
    lt('amplitude_component_preconditioned_dual',maxdual,F('0.0000011'))
    lt('feedback_gain_in_original_high_norm',maxgain,F('0.000024'))
    gt('unchanged_inherited_total_feedback_budget',budget,F('0.54'))
    result=dict(campaign_id=CAMPAIGN,campaign_round=13,version=VERSION,
        scope='Same physical P_*. Complete amplitude row and amplitude component of the true adjoint residual on ALL original n>=128 high inputs.',
        arithmetic='Exact Fraction inputs; 512-bit directed dyadic square roots/exponential upper bounds; complete geometric and factorial tails.',
        input_sha256=hashes,binding_checks=bindings,source_intervals=src,
        input_norm='X_H: max(||y||l2/8, ||x||l2); real coefficient sequences, n>=128',
        dual_norm='8||ell_y||l2+||ell_x||l2',
        comparison_ellipse=dict(sigma=sigma,height=ds,radial_lower=rglo,denominator_lower=dg_ellipse,
            real_radial_V0=V0s,orthogonal_rate=tau,full_real_amplitude_coefficient_constant=C,
            tail_start=256,complete_real_x_tail_l2=real_tail,complete_odd_x_tail_l2=tail_x_odd,
            complete_odd_y_tail_l2=tail_y),
        all128_comparison_high_mode_records=[dict(mode=128+i,y_continuous_interval=amp[128+i],
             x_continuous_interval=amp[384+i],y_abs_upper=finite_y[i],x_abs_upper=finite_x[i]) for i in range(128)],
        comparison_high_norm=dict(y_l2_upper=norm_y,x_l2_upper=norm_x,whole_dual_norm_upper=comparison),
        whole_real_high_trace=dict(radial_height=dr,radial_lower=rlo,radial_upper=rhi,
            tau=tau_real,V0=V0,V1=V1,geometric_moments_n_ge_128=mom,
            value_operator_upper=trace0,radial_operator_upper=trace1,
            complete_outgoing_odd_128=odd128,complete_outgoing_odd_256=odd256),
        actual_transport=dict(full_geometry_gap_upper=eps,full_W_radial_upper=Wrad,
            full_512_192_radial_difference_upper=Delta_rad,
            inherited_geometry_source_denominator_difference=rat(b5['denominator_difference_upper']),
            physical_denominator_lower=dphys,comparison_real_denominator_lower=dg_real,
            total_denominator_difference_upper=dd,projection_bound=Cp,
            whole_high_numerator_difference_upper=deltaN,whole_comparison_numerator_upper=Ng,
            full_high_amplitude_transport_upper=transport),
        physical_complete_high_amplitude_norm_upper=physical,
        full_amplitude_adjoint_residual=dict(definition='s_amp = a_phys|X_H - Y_amp D_phys',
            Y_file_storage='256 x259 columns; physical amplitude row is column258; exact zero extension only for saved finite Y',
            all256_Y_amplitude_entries=Yamp,inner_Y_l2_upper=yi,outer_Y_l2_upper=yo,
            inherited_actual_inner_phase_operator_upper=Mi,inherited_actual_outer_phase_operator_upper=Mo,
            full_Y_amp_D_upper=YD,whole_s_amp_dual_norm_upper=residual),
        all259_feedback_gain_rows=rows,
        amplitude_component_of_preconditioned_dual_norm_upper=maxdual,
        full_amplitude_feedback_gain_upper=maxgain,maximum_feedback_gain_row=imax,
        feedback_gain_interpretation='Matrix contribution <= gain * ||(C-DX) Wfin||; RHS contribution <= gain * ||r_f||. Residual norms are NOT certified by this increment.',
        inherited_stationary_centre_defect=rat(b12['complete_stationary_centre_defect']),
        inherited_remaining_total_feedback_budget=budget,
        sufficient_primal_norm_for_amplitude_alone_to_fit_entire_budget=budget/maxgain,
        full_primal_residual_norm_certified=False,full_phase_adjoint_residual_certified=False,
        total_feedback_certified=False,full_Schur_inverse_certified=False,new_F_zero=False,
        all_c_fin_zero=False,physical_point_updated=False,
        existing_stationary_centre_claim_unchanged=True,original_terminal='UNRESOLVED',
        independent_audit='NOT_RUN',local_RH_action='NONE',publish_status='PUBLISH_PENDING',
        strict_gates=gates,all_listed_gates_pass=all(x['passed'] for x in gates))
    out.mkdir(parents=True,exist_ok=True)
    (out/'full_amplitude_feedback_certificate.json').write_text(json.dumps(encode(result),ensure_ascii=False,indent=2)+'\n')
    for k,x in [('COMPARISON_COMPLETE_HIGH_AMPLITUDE',comparison),('PHYSICAL_ALL_HIGH_TRANSPORT',transport),
                ('PHYSICAL_COMPLETE_HIGH_AMPLITUDE',physical),('FULL_Y_AMP_D',YD),('COMPLETE_AMPLITUDE_DUAL_RESIDUAL',residual),
                ('PRECONDITIONED_AMPLITUDE_DUAL_COMPONENT',maxdual),('FULL_AMPLITUDE_FEEDBACK_GAIN',maxgain)]:
        print(k,display(x))
    print('PRIMAL_AND_PHASE_DUAL_NOT_YET_CERTIFIED')
    print('STRICT_GATES',len(gates))
    print('BINDING_CHECKS',len(bindings))

if __name__=='__main__':main()
