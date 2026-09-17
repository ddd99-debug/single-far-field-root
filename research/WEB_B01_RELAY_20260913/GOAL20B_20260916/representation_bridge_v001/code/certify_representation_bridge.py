#!/usr/bin/env python3
"""Exact finite-background bridge at the unchanged actual endpoint.

The 512- and 192-term representations are compared after exact outgoing-basis
identification and cancellation of their common incident field. No old solver,
root finder, density solve, Git write or local RH is run. All acceptances are
conditional on the hashed inherited author-candidate PDE evidence.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, sys
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)


def run(web: Path, manifest: Path, out: Path) -> None:
    spec=json.loads(manifest.read_text()); paths={}; identities={}
    for r in spec['files']:
        p=web/r['web_relative_path']; data=p.read_bytes()
        hs=hashlib.sha256(data).hexdigest()
        if len(data)!=r['bytes'] or hs!=r['sha256']:
            raise ValueError('Input bytes differ: '+r['web_relative_path'])
        paths[r['alias']]=p; identities[r['web_relative_path']]=hs
    def module(name,path):
        s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s)
        sys.modules[name]=m;s.loader.exec_module(m);return m
    h=module('round04_scalar_primitives',paths['scalar_helper'])
    ar=module('round04_interval_primitives',paths['interval_helper']); I,C=ar.I,ar.C
    up,down,sh,lo,hi,show=h.up,h.down,h.sqrthi,h.lo,h.hi,h.show
    def fq(x):return F(int(x['numerator']),int(x['denominator']))
    def iv(x):return I(int(x['lo_integer']),int(x['hi_integer']),raw=True)
    def cu(z):return F((z.r.ab()+z.i.ab()).hi,1<<512)
    def expup(x):
        x=F(x);n=0
        if x<0:raise ValueError('positive exponential majorant only')
        while x>1:x/=2;n+=1
        e=h.exphi(x)
        for _ in range(n):e=up(e*e)
        return e
    def power(x,n):
        x=F(x);v=F(1)
        if x<0 or n<0:raise ValueError('positive power')
        while n:
            if n&1:v=up(v*x)
            n//=2
            if n:x=up(x*x)
        return v
    def interval_abs(j):return max(abs(fq(j['lower'])),abs(fq(j['upper'])))
    def dumpc(z):return {'real':z.r.dump(),'imag':z.i.dump()}
    def cc(xs,n):return C(*xs[n]) if n<len(xs) else C()
    gates={}
    def lt(name,x,y):
        ok=F(x)<F(y);gates[name]={'passed':ok,'left':show(x),'right':show(y)}
        if not ok:raise ArithmeticError(name)
    b1=json.loads(paths['round01_raw'].read_text());b2=json.loads(paths['round02_raw'].read_text())
    b3=json.loads(paths['round03_raw'].read_text());same=json.loads(paths['same_phase'].read_text())
    if same['source']!=b2['source_intervals'] or same['source']!=b3['source_intervals']:
        raise ValueError('Different actual endpoint/source interval')
    # Link the four coefficient sources to the actual 512-mode representation.
    for alias,oldkey in [('source_a','inputs/current_a_source_original.json'),
                         ('source_bp','inputs/current_sources_original.json'),
                         ('joint_fields','inputs/joint_fields_original.json'),
                         ('interval_helper','inputs/interval_helpers_original.py')]:
        if hashlib.sha256(paths[alias].read_bytes()).hexdigest()!=same['input_sha256'][oldkey]:
            raise ValueError('Actual representation input binding '+alias)
    old_manifest=json.loads(paths['old192_manifest'].read_text())
    rec=old_manifest['files']['inputs/head128_source_outgoing.txt']
    expected=rec if isinstance(rec,str) else rec['sha256']
    if hashlib.sha256(paths['old192'].read_bytes()).hexdigest()!=expected:
        raise ValueError('Original 192 coefficient binding')
    fin=json.loads(paths['finite_certificate'].read_text())
    if hashlib.sha256(paths['xf'].read_bytes()).hexdigest()!=fin['input_sha256']['schur_xf.txt']:
        raise ValueError('Original xf binding')
    for parent,name in [(b2,'round01_raw'),(b3,'round02_raw')]:
        wanted=hashlib.sha256(paths[name].read_bytes()).hexdigest()
        if wanted not in parent['input_sha256'].values():raise ValueError('Predecessor raw binding '+name)
    src=same['source'];u=iv(src['u']);z=C(iv(src['z_real']),iv(src['z_imag']));c=C(u,I('1/10'))
    aL,aH=lo(src['a']),hi(src['a']);bL,bH=lo(src['b']),hi(src['b']);v=F(1,10);A=F('1.0003')
    uabs=max(abs(lo(src['u'])),abs(hi(src['u'])));cabs=sh(uabs*uabs+v*v)
    alphaL=-hi(src['alpha']);beta=hi(src['beta'])
    d0=hi(same['normal_correction']['d0']);si=F('1.0006');Rlo=aL-d0
    height=fq(b2['fixed_constants']['height']);cp=fq(b2['fixed_constants']['P_operator_bound'])
    disk=fq(b2['fixed_constants']['radial_disk']);Mw=fq(b2['fixed_constants']['W_complete_outer_disk'])
    wr_global=fq(b2['fixed_constants']['whole_outer_radial_composition_upper'])
    H=F('9.92');cw=F('.001')
    lt('positive_original_inner_radius',0,Rlo)
    ca=json.loads(paths['source_a'].read_text())['source_a_corrections']
    sbp=json.loads(paths['source_bp'].read_text());cb=sbp['source_b_corrections'];cpp=sbp['source_p_corrections']
    joint=json.loads(paths['joint_fields'].read_text());vg=joint['outgoing_first_geometry'];qg=joint['outgoing_second_joint']
    if [len(ca),len(cb),len(cpp),len(vg),len(qg)]!=[384,384,384,512,512]:raise ValueError('512 representation support')
    words=paths['old192'].read_text().split();m,n=map(int,words[:2]);ww=words[2:]
    if (m,n)!=(192,3) or len(ww)!=2*m*n:raise ValueError('192 complex representation dimensions')
    old=[[C(ww[2*(i*n+j)],ww[2*(i*n+j)+1]) for j in range(n)] for i in range(m)]
    coeff=[];mods=[];inner_terms=[];inner_v=inner_d=F(0);ea=expup(aH);ein=expup(aH+2*d0)
    ratio_in=aH/Rlo;pow_in=ratio_in;ellpow=F(1)
    print('exact common-basis identification: all 512 affine outgoing coefficients',flush=True)
    for n in range(512):
        norm=(I(n)+I('1/2')).sqrt()/(I('1.0003')**n)
        a0,b0,p0=old[n] if n<192 else (C(),C(),C())
        # Cancellation is done BEFORE inserting the common u,z intervals.
        da=cc(ca,n)+cc(vg,n)+cc(qg,n)-a0*norm
        db=cc(cb,n)-b0*norm;dp=cc(cpp,n)-p0*norm
        dn=da+c*db+z*dp;mag=up(cu(dn));mods.append(mag)
        val=up(mag*ein*pow_in*ellpow);rad=up(val*(2+F(n+1)/Rlo))
        inner_v=up(inner_v+val);inner_d=up(inner_d+rad)
        coeff.append({'mode':n,'normalization_positive':norm.dump(),
                      'affine_a':dumpc(da),'affine_b':dumpc(db),'affine_p':dumpc(dp),
                      'actual_delta_coefficient':dumpc(dn),'absolute_upper':show(mag)})
        inner_terms.append({'mode':n,'value_majorant':show(val),'radial_majorant':show(rad)})
        pow_in=up(pow_in*ratio_in);ellpow=up(ellpow*si)
    witness=coeff[192]['actual_delta_coefficient']['real']
    lt('representation_difference_mode192_positive',F('5.90218e-21'),lo(witness))
    lt('representation_difference_mode192_upper',hi(witness),F('5.90219e-21'))
    lt('inner_complete_representation_value',inner_v,F('4.452e-20'))
    lt('inner_complete_representation_radial',inner_d,F('1.233e-17'))
    # Whole upper bounds for every retained mode; no field fit or new Hankel solve.
    ratios=[]
    for n,j in enumerate(b2['all_256_exact_reference_radial_ratios']):
        if j['mode']!=n:raise ValueError('Reference ratio order')
        ratios.append(up(interval_abs(j['v_b_over_v_a_real'])+interval_abs(j['v_b_over_v_a_imag'])))
    radial_tail=up(1+F(49)/(2*511*(1-F(49,512)))+F(1,1<<192))
    ratios.extend([radial_tail]*256)
    delta_v=up(2*expup(bH+2*height)*height)
    delta_vprime=up(4*expup(bH+2*height)*height)
    vr=[up(x+delta_v) for x in ratios]
    vp=[up(1+delta_vprime)]
    for n in range(1,512):vp.append(up(bH*ea*ratios[n-1]/(2*n-1)+delta_vprime))
    def outer_sums(wmax):
        rlo=bL-height;r=aH/rlo;f=r
        vals=rads=ang=F(0);terms=[]
        for n in range(512):
            basis=up(f*mods[n]);val=up(basis*vr[n])
            rad=up(basis*(vp[n]+F(n+1)/rlo*vr[n]))
            am=up(val*F(n*(n+1),2))
            vals=up(vals+val);rads=up(rads+rad);ang=up(ang+am)
            terms.append({'mode':n,'value_upper':show(val),'radial_upper':show(rad),'fixed_mu_derivative_upper':show(am)})
            f=up(f*r*wmax)
        return vals,rads,ang,terms
    gv,gd,ga,_=outer_sums(H)
    # This is a Banach-algebra bound on E_H, not just a grid maximum.
    dtrue=F('.99996');d512_global=down(dtrue-cp*wr_global);d192_global=down(d512_global-cp*gd)
    lt('global_outer_192_projected_radial_unit',F('.9999'),d192_global)
    d512inner=fq(b1['all_mode_trial_bound']['shadow_Pu_b_lower'])
    d192inner=down(d512inner-cp*inner_d)
    lt('filled_inner_192_projected_radial_unit',9,d192inner)
    Tsum=fq(b1['all_mode_trial_bound']['weighted_trial_trace_norm_sum'])
    Psum=fq(b1['all_mode_trial_bound']['weighted_trial_real_point_bound_sum'])
    amp_factor=up(73*cp*cp*inner_d/(d512inner*d192inner))
    # Exact original high RHS support, norm and normalization are unchanged.
    xf=h.readmat(paths['xf'])
    if (xf.m,xf.n)!=(256,1):raise ValueError('xf dimensions')
    um=(lo(src['u'])+hi(src['u']))/2;ur=(hi(src['u'])-lo(src['u']))/2
    yv=[F(xf.a[i][0],xf.den) for i in range(128)]
    xv=[F(xf.a[128+i][0],xf.den) for i in range(128)]
    xfenergy=sh(sum((xv[i]+um*yv[i])**2+v*v*yv[i]**2 for i in range(128)))
    xfnorm=up(xfenergy+ur*sh(sum(t*t for t in yv)))
    Txf=up(fq(b1['all_mode_trial_bound']['all_mode_complete_inner_trace_norm'])*xfnorm)
    Pxf=up(fq(b1['all_mode_trial_bound']['real_point_trace_norm'])*xfnorm)
    contours=[];column_sum=[];rhs_sum=[];dKtotal=[]
    print('finite representation bridge on all inherited continuous contours',flush=True)
    for i,j in enumerate(b2['contour_certificates']):
        k=b3['complete_trace_kernel_contours'][i];rho=fq(j['radius'])
        if fq(k['radius'])!=rho:raise ValueError('Contour identity')
        whi=fq(j['w_modulus_upper']);wlo=fq(j['w_modulus_lower'])
        vv,dd,ang,terms=outer_sums(whi)
        rp=fq(j['R_mu_prime_upper']);chi=fq(j['chi_upper']);hc=fq(j['Hc_upper']);p3=fq(j['P3_upper'])
        xm=(whi+1/whi)/2;ud=max(abs(F('1.545345')-lo(src['u'])),abs(F('1.545345')-hi(src['u'])))
        hcp=up(beta*v*ud*(15*xm*xm+3)/2)
        dm=up(vv/v);dmu=up((ang+dd*rp)/v);dgp=up(hcp*dm+hc*dmu)
        d512=fq(j['shadow_projected_radial_lower']);d192=down(d512-cp*dd)
        lt('outer_denominator_'+str(i),F('.9999'),d192)
        finiteE=fq(k['finite_background_radial_error_upper'])
        gp512=up(fq(j['g_mu_prime_upper'])+fq(k['delta_g_prime_upper']))
        K512=up((hc*(beta*p3+finiteE/v)+chi*gp512)/d512)
        dKrad=up((hc/v+K512*cp)*dd/d192)
        dKzero=up(chi*dgp/d192);dk=up(dKrad+dKzero);dKtotal.append(dk)
        K192=up(K512+dk);source_coeff=up(K192/alphaL+beta*v*p3)
        sum512=up(fq(j['complete_projected_trial_trace_sum_upper'])+F(10**6)*fq(k['delta_m_upper'])/alphaL)
        err=up(dk*sum512+F(10**6)*source_coeff*dm);column_sum.append(err)
        # For the RHS no source increment occurs in xf.
        oldxf=fq(b3['stationary_rhs_contours'][i]['full_projected_xf_trace_upper'])
        rh=up(hc*dm+dk*oldxf);rhs_sum.append(rh)
        contours.append({'radius':show(rho),'w_upper':show(whi),
           'all_512_mode_bounds':terms,'delta_value_upper':show(vv),'delta_radial_upper':show(dd),
           'delta_composed_mu_derivative_upper':show(ang+dd*rp),'delta_m_upper':show(dm),
           'delta_g_prime_upper':show(dgp),'d512_lower':show(d512),'d192_lower':show(d192),
           'K512_upper':show(K512),'K192_upper':show(K192),
           'delta_K_radial_upper':show(dKrad),'delta_K_zero_transport_upper':show(dKzero),
           'source_multiplier_without_canceling_terms_upper':show(source_coeff),
           'complete_weighted_trial_numerator_sum_upper':show(sum512),
           'complete_outer_trial_error_sum_upper':show(err),'stationary_rhs_outer_upper':show(rh)})
    # Every contour is legal; minimization only selects among valid upper bounds.
    low=[];low_rhs=[];choices=[]
    for m in range(1,19):
        vs=[up(column_sum[i]/fq(c['radius'])**m) for i,c in enumerate(contours)]
        rs=[up(rhs_sum[i]/fq(c['radius'])**m) for i,c in enumerate(contours)]
        il=min(range(len(vs)),key=vs.__getitem__);ir=min(range(len(rs)),key=rs.__getitem__)
        low.append(vs[il]);low_rhs.append(rs[ir]);choices.append({'frequency':m,'center_contour_index':il,
           'center_upper':show(vs[il]),'rhs_contour_index':ir,'rhs_upper':show(rs[ir])})
    rows=[];maxnew=maxall=maxrhs=F(0)
    for i in range(259):
        ir=b1['preconditioned_inner_phase_rows'][i];pr=b2['all_259_exact_exterior_rows'][i]
        if ir['row']!=i or pr['row']!=i or b3['all_259_center_rows'][i]['row']!=i:raise ValueError('Row order')
        Pi=fq(ir['inner_phase_l2_upper']);ai=fq(ir['amplitude_coefficient_abs']);p=[fq(z) for z in pr['coefficients']]
        if len(p)!=258:raise ValueError('Complete exterior row support')
        lowc=up(sum(abs(p[m-1])*low[m-1] for m in range(1,19)))
        tailP=sh(sum(t*t for t in p[18:]));highc=up(tailP*column_sum[-1])
        inner=up(inner_d*Pi*Tsum/v+ai*amp_factor*Psum)
        new=up(inner+lowc+highc);inherited=fq(b3['all_259_center_rows'][i]['full_background_data_center_upper'])
        whole=up(inherited+new)
        rhs=up(sum(abs(p[m-1])*low_rhs[m-1] for m in range(1,19))+tailP*rhs_sum[-1]
               +Pi*inner_d*Txf/v+ai*amp_factor*Pxf)
        maxnew=max(maxnew,new);maxall=max(maxall,whole);maxrhs=max(maxrhs,rhs)
        rows.append({'row':i,'inner_radial_and_amplitude_bridge_upper':show(inner),
                     'outer_low_coefficients_bridge_upper':show(lowc),'outer_remaining_test_bridge_upper':show(highc),
                     'complete_new_representation_channel_upper':show(new),
                     'inherited_complete_background_upper':show(inherited),'combined_background_and_representation_upper':show(whole),
                     'stationary_rhs_representation_channel_upper':show(rhs)})
    # Thresholds are expressly budget allocations, not the original full-Schur gate.
    lt('finite_representation_center_allocation',maxnew,F('0.00001'))
    lt('combined_center_background_and_representation',maxall,F('0.229'))
    lt('rhs_representation_channel_allocation',maxrhs,F('1e-12'))
    Ttr=fq(b1['all_mode_trial_bound']['all_mode_complete_inner_trace_norm'])
    Tpu=fq(b3['complete_shadow_high_transfer']['old_all_high_projected_trace_bound'])
    highdiff=max(up(inner_d*Ttr*(1+8*cabs)/(8*v)),up(dKtotal[-1]*Tpu))
    kinv=fq(b3['complete_shadow_high_transfer']['new_shadow_high_inverse_upper'])
    perturb=up(kinv*highdiff);lt('same_space_high_transfer',perturb,F('1e-10'))
    newkinv=up(kinv/(1-perturb));lt('same_space_new_high_inverse',newkinv,F('22.319'))
    result={
       'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':4,'version':'representation_bridge_v001',
       'scope':'Common-basis finite outgoing representation transfer at the UNCHANGED true geometry/root/source; NOT old sampled-array or full-Schur acceptance',
       'arithmetic':'512-bit outward integer intervals and exact rational majorants; decimal displays secondary',
       'input_sha256':identities,'source_intervals':src,
       'normalization':'coefficient_old_standard_n=A^(-n)*sqrt(n+1/2)*(s_n0+c*s_n1+z*s_n2), A=1.0003',
       'all_512_affine_common_basis_coefficients':coeff,
       'difference_modes_n_ge_512':'IDENTICALLY_ZERO_FOR_THIS_FINITE_REPRESENTATION_DIFFERENCE_ONLY',
       'physical_outgoing_correction_W':'UNCHANGED_AND_NOT_TRUNCATED',
       'exact_representation_independence':'U512 - E(trace U512) = U192 - E(trace U192); E(trace Delta) = Delta',
       'mode192_strict_nonzero_witness':witness,
       'inner_all_mode_bounds':inner_terms,'inner_value_E10006_upper':show(inner_v),
       'inner_radial_E10006_upper':show(inner_d),
       'outer_A992_value_upper':show(gv),'outer_A992_radial_upper':show(gd),
       'filled_inner_192_Pu_radial_lower':show(d192inner),'filled_outer_192_Pu_radial_lower':show(d192_global),
       'outer_ratio_modulus_majorants':[show(x) for x in vr],
       'outer_ratio_radial_derivative_majorants':[show(x) for x in vp],
       'contour_certificates':contours,'coefficient_choices':choices,'all_259_center_and_rhs_rows':rows,
       'new_representation_center_upper':show(maxnew),'combined_center_background_and_representation_upper':show(maxall),
       'new_stationary_rhs_representation_upper':show(maxrhs),
       'previous_rhs_background_trial_1e_minus9_still_not_met':True,
       'complete_high_transfer':{'difference_upper':show(highdiff),'inverse_times_difference':show(perturb),'new_high_inverse_upper':show(newkinv)},
       'strict_gates':gates,'all_listed_gates_pass':all(x['passed'] for x in gates.values()),
       'physical_point_updated':False,'true_root_replaced':False,'new_density_solved':False,
       'new_background_fit_run':False,'old_program_main_run':False,'same_geometry_192_shadow_equals_saved_array':False,
       'continuous_center_remaining_certified':False,'full_feedback_certified':False,'physical_Schur_inverse':False,
       'new_F_zero':False,'all_c_fin_zero':False,'nonlinear_closure':False,'original_terminal':'UNRESOLVED',
       'independent_audit':'NOT_RUN','local_RH_action':'NONE','publish_status':'PUBLISH_PENDING'}
    out.mkdir(parents=True,exist_ok=True)
    (out/'representation_bridge_certificate.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for name,x in [('INNER_VALUE',inner_v),('INNER_RADIAL',inner_d),('NEW_REPRESENTATION_CENTER',maxnew),
                   ('COMBINED_CENTER_CHANNELS',maxall),('STATIONARY_RHS_REPRESENTATION',maxrhs),('NEW_HIGH_INVERSE',newkinv)]:
        print(name,show(x)['decimal_display'])
    print('STRICT_COMPARISONS',len(gates))
    print('REPRESENTATION_CHANNEL_ONLY; TRUE_ROOT_COORDINATES_CONTINUOUS_ARRAY_AND_FULL_SCHUR_REMAIN_OPEN')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();run(args.web_root,Path(__file__).resolve().parents[1]/'INPUT_FILES.json',args.out)
