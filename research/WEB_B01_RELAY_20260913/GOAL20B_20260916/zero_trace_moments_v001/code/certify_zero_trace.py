#!/usr/bin/env python3
"""GOAL20B round03: zero-order/moving-output background channel.

Only inherited original evidence and exact/outward rational arithmetic are used.
No density solve, PDE node evaluation, fitted geometry, Git write, or local RH.
The accepted operator is an explicitly defined algebraic shadow at the SAME true
root. It is not the old array, not a new physical point, and not a full Schur inverse.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, sys, math
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)

def run(web: Path, inputs: Path, out: Path) -> None:
    spec=json.loads(inputs.read_text()); paths={}; hashes={}
    for rec in spec['files']:
        p=web/rec['web_relative_path']; data=p.read_bytes()
        sha=hashlib.sha256(data).hexdigest()
        if sha!=rec['sha256'] or len(data)!=rec['bytes']:
            raise ValueError('Input identity: '+str(p))
        paths[rec['alias']]=p;hashes[rec['web_relative_path']]=sha
    ss=importlib.util.spec_from_file_location('r03_scalar_helper',paths['helper'])
    h=importlib.util.module_from_spec(ss);sys.modules[ss.name]=h;ss.loader.exec_module(h)
    up,down,sh,sl,hi,lo,show=h.up,h.down,h.sqrthi,h.sqrtlo,h.hi,h.lo,h.show
    def fq(v):return F(int(v['numerator']),int(v['denominator']))
    def packed(values,first):
        den=1
        for x in values:den=math.lcm(den,x.denominator)
        return {'first_frequency':first,'numerators':[str(x.numerator*(den//x.denominator)) for x in values],
                'common_denominator':str(den),'representation':'exact rational coefficients, no decimal previews'}
    def ex(x):
        x=F(x)
        if x<0:raise ValueError('negative exponential majorant')
        k=0
        while x>1:x/=2;k+=1
        z=h.exphi(x)
        for _ in range(k):z=up(z*z)
        return z
    def power(x,n):
        x=F(x)
        if x<0 or n<0:raise ValueError('nonnegative power')
        r=F(1)
        while n:
            if n&1:r=up(r*x)
            n//=2
            if n:x=up(x*x)
        return r
    gates={}
    def lt(name,x,y):
        good=F(x)<F(y)
        gates[name]={'passed':good,'left':show(x),'right':show(y)}
        if not good:raise ArithmeticError(name)
    old=json.loads(paths['round02_raw'].read_text())
    density=json.loads(paths['density_raw'].read_text())
    same=json.loads(paths['same_phase'].read_text())
    end=json.loads(paths['endpoint'].read_text())
    if old['source_intervals']!=same['source']:raise ValueError('source identity')
    if old['input_sha256'][spec['density_repository_path']]!=hashes[spec['density_web_path']]:
        raise ValueError('density predecessor identity')
    if same['input_sha256']['inputs/true_endpoint_original.json']!=hashes[spec['endpoint_web_path']]:
        raise ValueError('endpoint identity')
    fin=json.loads(paths['finite_certificate'].read_text())
    if fin['input_sha256']['schur_xf.txt']!=hashes[spec['xf_web_path']]:raise ValueError('original high RHS trial')
    src=same['source'];aL,aH=lo(src['a']),hi(src['a']);bL,bH=lo(src['b']),hi(src['b'])
    alphaL,alphaH=-hi(src['alpha']),-lo(src['alpha']);beta=hi(src['beta']);u=hi(src['u']);v=F(1,10)
    absz=max(abs(lo(src['z_real'])),abs(hi(src['z_real'])))+max(abs(lo(src['z_imag'])),abs(hi(src['z_imag'])))
    ud=max(abs(F('1.545345')-lo(src['u'])),abs(F('1.545345')-hi(src['u'])))
    A=F('1.0003');Bmin=A*bL/aH;Bmax=A*bH/aL
    # A rational comparison contour, NOT a selected physical parameter.
    D10=10**24;Bc=F(((Bmin+Bmax)/2*D10).numerator//((Bmin+Bmax)/2*D10).denominator,D10)
    Berr=max(abs(Bmin-Bc),abs(Bmax-Bc))
    lt('reference_contour_scalar_error',Berr,F('1e-23'))
    cp=fq(old['fixed_constants']['P_operator_bound']);height=fq(old['fixed_constants']['height'])
    disk=fq(old['fixed_constants']['radial_disk']);Mw=fq(old['fixed_constants']['W_complete_outer_disk'])
    gnorm=fq(old['fixed_constants']['g_A_norm']);m0=fq(old['fixed_constants']['true_m_upper'])
    d0=hi(same['normal_correction']['d0']);d1=hi(same['normal_correction']['d1_inflated'])
    Rlo=aL-d0;Rb=aH+d0;area=fq(density['density_jet']['surface_area_jacobian_upper'])
    Mphi=hi(same['normal_correction']['density_bound']);lam=1/(2*aL)
    sigma=up(beta*beta*v*ud/alphaL)
    Wcomp=up(Mw/(1-height/disk));cw=F('.001')
    lt('reference_W_full_angular_domain',Bc+cw,F('9.92'))
    # The exact finite representation from S24 has 512 outgoing terms, NOT 256.
    terms=same['field_errors']['outer_finite_outgoing_terms']
    if len(terms)!=512:raise ValueError('complete finite background terms')
    wmajor=Bmin+F('1e-6')
    def P3(s):return up(F(5,16)*(s**3+s**-3)+F(3,16)*(s+s**-1))
    def second(ell,slope):
        rl=bL-height;dd=1-2*height/rl-height*height*(1+F(ell*(ell+1))/rl**2)
        lt('auxiliary_radial_denominator_'+str(ell),0,dd)
        return up((2/rl+(1+F(ell*(ell+1))/rl**2)*height)*slope/dd)
    phi20=second(0,alphaH);phi23=second(3,beta)
    contours=[]; rembounds=[];transfers=[];Wbounds=[]
    print('whole W values/gradients and all zero-order source/moving terms',flush=True)
    for ic,c in enumerate(old['contour_certificates']):
        rho=fq(c['radius']);wlo=fq(c['w_modulus_lower']);whi=fq(c['w_modulus_upper'])
        # Include the tiny rational reference-contour displacement on the connecting path.
        wlo2=down(min(wlo,Bc*rho)-rho*Berr)
        whi2=up(max(whi,Bc*rho)+rho*Berr)
        lt('expanded_reference_w_lower_'+str(ic),1,wlo2)
        lt('expanded_reference_w_upper_'+str(ic),whi2+cw,F('9.92'))
        Q=sh((whi2**2+whi2**-2)/2);Xm=up((whi2+whi2**-1)/2)
        Sm=down((wlo2-wlo2**-1)/2)
        Pj=P3(whi2);P0=P3(Bc*rho)
        hc=up(alphaH*v+beta*v*ud*Pj)
        hcp=up(beta*v*ud*(15*Xm*Xm+3)/2)
        chi=fq(c['chi_upper']);rp=fq(c['R_mu_prime_upper'])
        dflat=fq(c['shadow_projected_radial_lower'])
        lt('shadow_denominator_'+str(ic),F('.9999'),dflat)
        if rho<1:
            # Recompute only the algebraic kernel enclosure with expanded w endpoints.
            ds2=up(height*(2*bH+height+2*Rb*Q))
            D0=down((bL-Rb*whi2)*(bL-Rb/whi2)-ds2)
            lt('kernel_distance_'+str(ic),0,D0)
            lt('kernel_monotonicity_'+str(ic),Rb*whi2,bL)
            sm=sl(D0);Ym=up((whi2-whi2**-1)/2)
            im=up((2*bH*Rb*Ym+ds2)/(2*sm));eg=ex(im)
            L=up((bH+height)*Q+Rb);Lq=up(bH+height+Rb*Q)
            k1=up(sm**-2+sm**-3);k2=up(sm**-3+3*sm**-4+3*sm**-5)
            W=up(area*Mphi*eg*(L*k1+lam/sm))
            grad=up(area*Mphi*eg*(k1+L*L*k2+lam*L*k1))
            wr=up(area*Mphi*eg*(Q*k1+Lq*L*k2+lam*Lq*k1))
            wmu=up(grad*(bH+height)*Q/Sm)
            wtrace_mu=up(grad*(rp*Q+(bH+height)*Q/Sm))
            kernel={'distance_squared_lower':show(D0),'complex_distance_lower':show(sm),
                    'exp_i_distance_upper':show(eg),'gradient_upper':show(grad),'radial_upper':show(wr)}
        else:
            W=Wcomp;wr=up(Mw/(disk*(1-height/disk)**2))
            # Separate fixed-r angular derivative from the actual h-composition term.
            wmu=up(2*Wcomp/(cw*(1-wlo2**-2)))
            wtrace_mu=up(wmu+wr*rp)
            kernel={'method':'whole inherited W A_H/radial-disk, angular Cauchy plus h-chain',
                    'radial_upper':show(wr),'fixed_radius_mu_derivative_upper':show(wmu)}
        dm=up(W/v);dgp=up(hcp*dm+hc*wtrace_mu/v)
        deltaK=up(chi*dgp/dflat)
        # Finite background btilde-gamma evaluated on this SAME contour. Each stored term
        # majorizes the 512-mode formula with a positive w^n factor in S24 §3.1.
        ratio=up(whi2/wmajor);rn=F(1);outsum=F(0)
        for t in terms:
            outsum=up(outsum+hi(t)*rn);rn=up(rn*ratio)
        efinite=up(outsum+height*(phi20+(u+v)*Pj*phi23)+absz*Xm*ex((bH+height)*Xm))
        Qrad=up((1/v+beta*Pj*cp)*efinite)
        gtildep=up(fq(c['g_mu_prime_upper'])+dgp)
        # Source coefficient = sigma_signed P3^2 + Treg, with exact auxiliary cancellation.
        Treg=up((hc*Qrad+chi*gtildep)/(alphaL*dflat))
        # Actual trace vs the constant-radius reference, including phase motion.
        dw=up(rho*(Bmax*height/bL+Berr));dx=up((1+wlo2**-2)*dw/2)
        transfer=up(height*wr+dx*wmu)
        dp=up((15*Xm*Xm+3)*dx/2);polyerr=up(dp*(2*P0+dp))
        polynomial_remainder=up(F(10**6)*sigma*(P0*P0*transfer/v+polyerr*dm))
        # Three positive terms, never obtained by subtracting upper bounds.
        derivative_part=up(deltaK*fq(c['complete_projected_trial_trace_sum_upper']))
        regular_source=up(F(10**6)*Treg*dm)
        rem=up(derivative_part+regular_source+polynomial_remainder)
        rr={'radius':show(rho),'w_lower':show(wlo2),'w_upper':show(whi2),'kernel':kernel,
            'complete_W_value_upper':show(W),'complete_W_composed_mu_derivative_upper':show(wtrace_mu),
            'delta_m_upper':show(dm),'delta_g_prime_upper':show(dgp),'delta_effective_coefficient_upper':show(deltaK),
            'finite_background_radial_error_upper':show(efinite),'Q_btilde_upper':show(Qrad),
            'regular_source_multiplier_upper':show(Treg),'reference_phase_displacement_upper':show(dw),
            'actual_vs_spherical_W_upper':show(transfer),'P3_squared_reference_error_upper':show(polyerr),
            'derivative_trial_sum_upper':show(derivative_part),'regular_source_column_upper':show(regular_source),
            'polynomial_reference_remainder_upper':show(polynomial_remainder),'full_regular_column_sum_upper':show(rem)}
        contours.append(rr);rembounds.append((rho,rem));transfers.append((rho,transfer));Wbounds.append((rho,W))
        print('rho',str(rho),'W',show(W)['decimal_display'],'regular aggregate',show(rem)['decimal_display'],flush=True)
    # Exact outgoing layer moments at r=b. They are not new incident fields.
    cut=256;moment=[];coeff=[];t=up(Rb/bL);tn=F(1);expa=ex(aH)
    ca=[F(1)]
    for n in range(1,cut):ca.append(ca[-1]*F(2*n-1,2*n))
    for n,qr in enumerate(old['all_256_exact_reference_radial_ratios']):
        if qr['mode']!=n:raise ValueError('mode ordering')
        re=max(abs(fq(qr['v_b_over_v_a_real']['lower'])),abs(fq(qr['v_b_over_v_a_real']['upper'])))
        im=max(abs(fq(qr['v_b_over_v_a_imag']['lower'])),abs(fq(qr['v_b_over_v_a_imag']['upper'])))
        vb=up(expa*sh(re*re+im*im))
        # Real geometric normal and the complete regular j_n source function.
        jet=up(F(n)/Rlo+Rb/F(2*n+3)+lam+d1*F(n*(n+1),2)/Rlo**2)
        reg=ex(Rb*Rb/F(2*(2*n+3)))
        bn=up(area*Mphi/bL*tn*reg*vb*jet)
        coeff.append(bn);moment.append({'degree':n,'complete_v_n_b_modulus_upper':show(vb),
            'source_normal_jet_factor':show(jet),'whole_layer_Legendre_coefficient_upper':show(bn)})
        tn=up(tn*t)
    lt('real_layer_radius_ratio',t,F('.102'))
    lt('real_source_inside_comparison_sphere',Rb,bL)
    lt('absolute_modal_coefficient_comparison_circle',2*t,1)
    M=F(7);N=256
    df1=df2=1
    for j in range(1,2*N,2):df1*=j
    for j in range(1,2*N+2,2):df2*=j
    odd_start=up(M**(2*N+1)*ex(M*M/F(2*(2*N+3)))/F(df1*df2))
    lt('full_outgoing_odd_tail_start_positive',0,odd_start)
    lt('full_outgoing_odd_tail_start',odd_start,F(1,2**(N-64)))
    lt('full_outgoing_odd_tail_ratio',M*M/F((2*N+1)*(2*N+3)),F(1,2))
    vn_tail=up(1+M*M/(2*(2*N-1)*(1-M*M/(2*N)))+F(1,2**(N-64)))
    pref=up(area*Mphi/bL*ex(Rb*Rb/F(2*(2*N+3)))*vn_tail)
    a2=up(d1/(2*Rlo**2));a1=up(1/Rlo+a2);a0=up(lam+Rb/F(2*N+3))
    pN=power(t,N);S0=up(pN/(1-t));S1=up(pN*(F(N)/(1-t)+t/(1-t)**2))
    S2=up(pN*(F(N*N)/(1-t)+2*N*t/(1-t)**2+t*(1+t)/(1-t)**3))
    all_tail=up(pref*(a0*S0+a1*S1+a2*S2))
    lt('positive_uncomputed_moment_tail',0,all_tail)
    # Fixed Fourier coefficients obtained on an inner circle where the modal sum
    # converges absolutely, then continued to the original angular domain.
    lowlim=24;floor=-5;spherical={};sph_records=[]
    for k in range(floor,lowlim+1):
        su=F(0)
        for n in range(abs(k),cut,2):
            j=(n-k)//2;su=up(su+coeff[n]*ca[j]*ca[n-j])
        res=up(Bc**k*(su+all_tail))
        spherical[k]=res
        sph_records.append({'frequency':k,'finite_mode_sum_upper':show(up(Bc**k*su)),
            'all_modes_n_ge_256_upper':show(up(Bc**k*all_tail)),'full_W_spherical_coefficient_upper':show(res)})
    # Fixed finite Laurent P3(x(Bc*zeta))^2 is multiplied into each actual row BEFORE abs.
    p3={3:F(5,16)*Bc**3,1:F(3,16)*Bc,-1:F(3,16)/Bc,-3:F(5,16)/Bc**3};p6={}
    for k,x in p3.items():
        for l,y in p3.items():p6[k+l]=p6.get(k+l,F(0))+x*y
    regular_coeff_bounds=[]
    for k in range(1,19):
        val,ix=min((up(rem/rho**k),j) for j,(rho,rem) in enumerate(rembounds[:-1]))
        regular_coeff_bounds.append((val,ix))
    rows=[];output_phase_norms=[]
    print('all 259 continuous preconditioned rows with exact finite source convolution',flush=True)
    for i,row in enumerate(old['all_259_exact_exterior_rows']):
        if row['row']!=i:raise ValueError('row ordering')
        p={k+1:fq(x) for k,x in enumerate(row['coefficients'])};q={}
        for m,pm in p.items():
            for j,coef in p6.items():q[m-j]=q.get(m-j,F(0))+pm*coef
        low=up(sum(abs(q.get(k,F(0)))*spherical[k]/v for k in range(floor,lowlim+1)))
        high_norm=sh(sum(vv*vv for k,vv in q.items() if k>lowlim))
        high=up(high_norm*Mw/v)
        main=up(F(10**6)*sigma*(low+high))
        regular_low=up(sum(abs(p[k])*regular_coeff_bounds[k-1][0] for k in range(1,19)))
        pn=sh(sum(vv*vv for k,vv in p.items() if k>=19))
        regular_high=up(pn*rembounds[-1][1])
        new=up(main+regular_low+regular_high)
        before=fq(old['stationary_center_rows'][i]['joint_two_wall_radial_center_upper'])
        rows.append({'row':i,'convolved_source_test_frequency_range':[-5,264],
          'P3_squared_convolved_test':packed([q.get(k,F(0)) for k in range(-5,265)],-5),
          'spherical_low_moment_pairing_upper':show(low),'spherical_remaining_test_l2_upper':show(high_norm),
          'dominant_source_column_upper':show(main),'regular_low_contour_upper':show(regular_low),
          'regular_high_continuous_l2_upper':show(regular_high),'new_zero_order_transport_channel_upper':show(new),
          'inherited_radial_center_upper':show(before),'full_background_data_center_upper':show(up(before+new))})
    ze=max(fq(r['new_zero_order_transport_channel_upper']) for r in rows)
    total=max(fq(r['full_background_data_center_upper']) for r in rows)
    lt('all_259_zero_order_moving_output_source_channel',ze,F('.004'))
    lt('full_background_data_center_budget',total,F('.23'))
    lt('remaining_budget_is_positive',total,1)
    # Complete high block: source=0, so only delta_g' affects it; no finite-trial extrapolation.
    # Recompute the actual all-high trace majorant, without dividing operator-norm bounds.
    abel=json.loads(paths['abel'].read_text())
    if abel['source_intervals']!=src:raise ValueError('all-high source identity')
    piL,_=h.pi_interval();bo=abel['wall_bounds']['outer']
    co=up((aH/bL)/sl(piL*(1-(A*bL/aH)**-2)))
    Tr=up(co*(hi(bo['reference_full_angular_norm'])+hi(bo['complete_normalized_real_trace_error'])))
    Ti=up(co*hi(bo['complete_normalized_imaginary_trace_bound']))
    Tp=up((Tr+(u/v+8*(u*u+v*v)/v)*Ti)/alphaL)
    deltaDzero=up(fq(contours[-1]['delta_effective_coefficient_upper'])*Tp)
    Dflat=fq(old['complete_high_block_transfer']['radial_shadow_high_inverse_bound'])
    neumann=up(Dflat*deltaDzero);inv=up(Dflat/(1-neumann))
    lt('zero_order_full_high_transfer_small',neumann,F('1e-7'))
    lt('full_background_shadow_high_inverse',inv,F('22.319'))
    # Stationary RHS comparison for f=(0,-pi g,0), fsharp=(0,-pi gsharp,0).
    # No high RHS feedback is dropped: qstat = E f - E M [0;xf].
    xf=h.readmat(paths['xf'])
    if (xf.m,xf.n)!=(256,1):raise ValueError('high RHS trial dimensions')
    yf=[F(xf.a[n][0],xf.den) for n in range(128)]
    xx=[F(xf.a[128+n][0],xf.den) for n in range(128)]
    um=(lo(src['u'])+hi(src['u']))/2;ur=(hi(src['u'])-lo(src['u']))/2
    zf=up(sh(sum((xx[n]+um*yf[n])**2+v*v*yf[n]**2 for n in range(128)))+ur*sh(sum(q*q for q in yf)))
    Tfi=up(fq(density['all_mode_trial_bound']['all_mode_complete_inner_trace_norm'])*zf)
    Pfi=up(fq(density['all_mode_trial_bound']['real_point_trace_norm'])*zf)
    ampFactor=fq(density['all_mode_trial_bound']['amplitude_difference_factor'])
    dbminus=fq(density['density_jet']['complete_radial_correction_upper'])
    rhs_contours=[];rhs_geom=[];rhs_mat=[]
    for ic,(c,nc) in enumerate(zip(old['contour_certificates'],contours)):
        rho=fq(c['radius']);W=fq(nc['complete_W_value_upper']);transfer=fq(nc['actual_vs_spherical_W_upper'])
        whi=fq(nc['w_upper']);wlo=fq(nc['w_lower']);Xm=(whi+1/whi)/2
        dx=(1+wlo**-2)*fq(nc['reference_phase_displacement_upper'])/2
        dp=up((15*Xm*Xm+3)*dx/2)
        H0=up(alphaH*v+beta*v*ud*P3(Bc*rho))
        rg=up(H0*transfer/v+beta*v*ud*dp*W/v)
        modes=c['full_finite_trial_modes']
        pvf=up(sum(abs(xx[n])*fq(modes[128+n]['P_x_upper'])+abs(yf[n])*fq(modes[128+n]['P_cy_upper']) for n in range(128)))
        dk=up(fq(c['effective_coefficient_difference_upper'])+fq(nc['delta_effective_coefficient_upper']))
        rm=up(dk*pvf)
        rhs_geom.append((rho,rg));rhs_mat.append((rho,rm))
        rhs_contours.append({'radius':show(rho),'zeroth_order_rhs_reference_transfer_upper':show(rg),
           'full_projected_xf_trace_upper':show(pvf),'radial_and_zero_order_operator_on_xf_upper':show(rm)})
    def pair_spherical(test):
        L=up(sum(abs(q)*spherical[k]/v for k,q in test.items() if k<=lowlim))
        H=up(sh(sum(q*q for k,q in test.items() if k>lowlim))*Mw/v)
        return up(L+H)
    def pair_contours(p,vals):
        L=up(sum(abs(p[k])*min(up(e/rho**k) for rho,e in vals[:-1]) for k in range(1,19)))
        H=up(sh(sum(q*q for k,q in p.items() if k>=19))*vals[-1][1])
        return up(L+H)
    rhs_rows=[]
    for i,row in enumerate(old['all_259_exact_exterior_rows']):
        p={k+1:fq(x) for k,x in enumerate(row['coefficients'])};q3={}
        for m,pm in p.items():
            for j,cj in p3.items():q3[m-j]=q3.get(m-j,F(0))+pm*cj
        background=up(alphaH*v*pair_spherical(p)+beta*v*ud*pair_spherical(q3)+pair_contours(p,rhs_geom))
        ip=density['preconditioned_inner_phase_rows'][i]
        inner=up(dbminus*(fq(ip['inner_phase_l2_upper'])*Tfi/v+fq(ip['amplitude_coefficient_abs'])*ampFactor*Pfi))
        outer=pair_contours(p,rhs_mat)
        rhs_rows.append({'row':i,'actual_phase_rhs_background_replacement_upper':show(background),
          'inner_operator_and_amplitude_on_high_rhs_trial_upper':show(inner),
          'outer_operator_on_high_rhs_trial_upper':show(outer),
          'stationary_rhs_background_channel_upper':show(up(background+inner+outer))})
    rhs_bound=max(fq(x['stationary_rhs_background_channel_upper']) for x in rhs_rows)
    # A trial RHS allocation was 1e-9. Record the outcome without changing it;
    # the center result does not depend on that unproved RHS allocation.
    rhs_trial_met=rhs_bound<F('1e-9')
    record={
      'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':3,'version':'zero_trace_moments_v001',
      'scope':'Full background-data replacement b_minus,b_plus,m,g_prime at the SAME true geometry/source/root; shadow is NOT the saved array, not a physical zero and not an updated root.',
      'arithmetic':'exact rational row products; outward 512-bit dyadic estimates; complete kernel, Bessel and mode tails',
      'input_sha256':hashes,'source_intervals':src,'reference_contour_B':show(Bc),'reference_B_error_upper':show(Berr),
      'dominant_source_polynomial_scalar_upper':show(sigma),
      'complete_trace_kernel_contours':contours,'all_256_layer_moment_majorants':moment,
      'all_higher_layer_moment_sum_upper':show(all_tail),'moment_tail_source_radius_ratio':show(t),
      'all_30_reference_Fourier_coefficient_enclosures':sph_records,
      'finite_reference_P3_squared':{str(k):show(vv) for k,vv in p6.items()},
      'regular_coefficient_choices':[{'frequency':i+1,'bound':show(x),'contour_index':j} for i,(x,j) in enumerate(regular_coeff_bounds)],
      'all_259_center_rows':rows,'zero_order_transport_channel_upper':show(ze),'combined_background_data_center_upper':show(total),
      'maximal_zero_order_row':max(rows,key=lambda r:fq(r['new_zero_order_transport_channel_upper']))['row'],
      'maximal_combined_row':max(rows,key=lambda r:fq(r['full_background_data_center_upper']))['row'],
      'complete_shadow_high_transfer':{k:show(x) for k,x in {'old_all_high_projected_trace_bound':Tp,
          'additional_high_operator_difference_upper':deltaDzero,'old_shadow_inverse_times_difference':neumann,
          'new_shadow_high_inverse_upper':inv}.items()},
      'stationary_rhs_high_trial_outgoing_l2_bound':show(zf),'stationary_rhs_contours':rhs_contours,
      'stationary_rhs_rows':rhs_rows,'stationary_rhs_background_channel_upper':show(rhs_bound),
      'rhs_trial_allocation':show(F('1e-9')),'rhs_trial_allocation_met':rhs_trial_met,
      'strict_gates':gates,'all_gates_pass':True,
      'density_numerically_solved':False,'layer_moment_values_numerically_evaluated':False,
      'layer_moment_and_continuous_coefficient_bounds_numerically_certified':True,
      'physical_geometry_or_source_updated':False,'same_true_root_moved':False,
      'shadow_identified_with_saved_771_array':False,'full_eta_center':None,'full_eta_feedback':None,
      'full_physical_Schur_inverse':False,'new_F_zero':False,'all_c_fin_zero':False,'nonlinear_contraction':False,
      'original_plane_wave_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    out.mkdir(parents=True,exist_ok=True)
    (out/'zero_trace_certificate.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print('ZERO_ORDER_TRANSPORT_CENTER',show(ze)['decimal_display'])
    print('COMBINED_BACKGROUND_CENTER',show(total)['decimal_display'])
    print('SHADOW_HIGH_INVERSE',show(inv)['decimal_display'])
    print('STATIONARY_RHS_BACKGROUND',show(rhs_bound)['decimal_display'])
    print('STRICT_COMPARISONS',len(gates))
    print('BACKGROUND_DATA_CHANNEL_ONLY; FULL_SCHUR_RIGHT_HAND_SIDE_NONLINEAR_AND_TERMINAL_NOT_CERTIFIED')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--inputs',type=Path,default=Path(__file__).resolve().parents[1]/'INPUT_FILES.json')
    args=ap.parse_args();run(args.web_root.resolve(),args.inputs.resolve(),args.out.resolve())
