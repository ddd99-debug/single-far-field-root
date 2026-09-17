#!/usr/bin/env python3
"""Whole-circle certificate for the current, nonzero-residual matched principal symbol.

This verifies the explicit inequalities proved in RESULT.md. It does NOT evaluate a
finite PDE collocation matrix, invert the full current Jacobian, or certify F=0.
All input files are hashed before the original 512-bit interval helper is imported.
The helper's old solver/main is never executed. Only Python's standard library is used.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--out', type=Path, required=True)
    arg=ap.parse_args()
    manifest=json.loads((ROOT/'INPUT_FILES.json').read_text())
    for name, rec in manifest.items():
        data=(ROOT/name).read_bytes()
        if hashlib.sha256(data).hexdigest()!=rec['sha256']:
            raise ValueError('Input checksum mismatch: '+name)
    spec=importlib.util.spec_from_file_location('original_interval_helper',ROOT/'inputs/interval_helpers_original.py')
    ar=importlib.util.module_from_spec(spec); spec.loader.exec_module(ar)
    I,C=ar.I,ar.C
    def read(name): return json.loads((ROOT/'inputs'/name).read_text())
    def iv(d):
        if d['binary_scale']!=512: raise ValueError('Unexpected interval scale')
        return I(int(d['lo_integer']),int(d['hi_integer']),raw=True)
    def upper(x): return I(x).upper()
    def lower(x): return I(I(x).lo,raw=True)
    def abs_iv(x):
        x=I(x)
        lo=0 if x.lo<=0<=x.hi else min(abs(x.lo),abs(x.hi))
        return I(lo,max(abs(x.lo),abs(x.hi)),raw=True)
    def ubabs(x): return upper(abs_iv(x))
    def cc(xs,n): return C(*xs[n]) if n<len(xs) else C()
    gates={}
    def lt(name,x,y):
        gates[name]=I(x).hi<I(y).lo
        if not gates[name]: raise ArithmeticError('Failed strict upper gate: '+name)
    def gt(name,x,y):
        gates[name]=I(x).lo>I(y).hi
        if not gates[name]: raise ArithmeticError('Failed strict lower gate: '+name)
    co=read('constants_original.json')['constants']
    a,b,al,be,q,s0=[iv(co[x]) for x in ['a','b','alpha','beta','q','s0']]
    mt=read('material_refined_original.json'); en=read('energy_original.json')
    ep=read('true_endpoint_original.json'); prev=read('uniform_geometry_original.json')
    ph=read('phase_domains_original.json'); cand=read('candidate_M256_original.json')
    du,dx,dy=map(iv,mt['joint_source_du_dx_dy'])
    u=I(cand['unknowns'][64])+du
    z=C(I(cand['unknowns'][65])/I('1e17')+dx,I(cand['unknowns'][66])/I('1e17')+dy)
    v=I('1/10'); c=C(u,v); uc=I('1.545345')
    gt('a_positive',a,0);gt('beta_positive',be,0);gt('minus_alpha_positive',-al,0)
    A=read('current_a_source_original.json')['source_a_corrections']
    sf=read('current_sources_original.json'); BB=sf['source_b_corrections']; PP=sf['source_p_corrections']
    jf=read('joint_fields_original.json'); VV=jf['outgoing_first_geometry']; QQ=jf['outgoing_second_joint']
    assert len(A)==len(BB)==len(PP)==384 and len(VV)==len(QQ)==512
    coeff=[cc(A,n)+c*cc(BB,n)+z*cc(PP,n)+cc(VV,n)+cc(QQ,n) for n in range(512)]
    wa=[upper(x.r.ab()+x.i.ab()) for x in coeff]
    za=upper(z.r.ab()+z.i.ab()); ca=upper(u.ab()+v)

    # Whole-current-inner-geometry bounds; no finite-center substitution.
    d0,d1_orig,d2_orig=map(iv,mt['unit_parameter_family']['family_d0_d1_d2'])
    # Extra factor two removes any distinction between directional and tensor bounds
    # in the NEW boundary-normal estimate. The old inverse bound is inherited unchanged.
    d1=2*d1_orig; d2=2*d2_orig
    Rb=a+d0; Rlo=a-d0
    si=I('1.0006'); sd=I('1.003'); eps=I('.002')
    lt('Cauchy_rotation_margin',si*ar.expi(eps),sd)
    Mr=iv(en['endpoint_inner_defect_upper'])
    Kphi=iv(en['families']['unit_parameter_family']['density_inverse'])
    Mp=upper(Mr*Kphi)
    pi=I('355/113')
    zL=2*d0/a+(d0/a)**2+(pi*d1/(2*a))**2
    zD=2*d0/a+(d0/a)**2+(d1/a)**2
    lt('distance_branch',zL,I('.01'));lt('normal_branch',zD,I('.01'))
    Dmin=a*(1-zD).sqrt(); Dmax=a*(1+zD).sqrt()
    area=Rb*Dmax; eL=zL/(1+(1-zL).sqrt()); dD=a*zD/(1+(1-zD).sqrt())
    es=(pi*d1*d1/4+Rb*pi*pi*(d2+d1)/8)/(Dmin*a*a*(1-zL))+dD/(2*a*Dmin)
    lam=1/(2*a); ex=ar.expi(2*a*eL)
    Is=upper(area*ex/(a*(1-zL).sqrt()))
    Kd=upper(area*ex*(lam+es)*(1+1/(a*(1-zL).sqrt())))
    gi=upper((1+d1*d1/(Dmin*Dmin))/(Rlo*Rlo))
    yb=Rb+d1; y2=Rb+2*d1+d2; nb=upper(yb/Dmin)
    Np=upper((Rb+2*d1+d2)/Dmin+yb*(Rb*d1+d1*d2)/(Dmin**3))
    phig=upper(2*yb*gi*Mp/eps)
    philap=upper(8*gi*Mp/eps**2+16*gi*gi*yb*y2*Mp/eps)
    shapegrad=upper(4*Np*gi*Mp/eps)
    # Weak-kernel integration-by-parts identity, including curvature and D-kernel term.
    Tbound=upper(Is*(nb*nb*(philap+Mp)+nb*shapegrad)+Kd*nb*phig)
    Wnu=upper(Tbound+lam*(I('.5')+Kd)*Mp)
    # On the boundary: W_r=(R/D)W_nu+grad_S R dot grad_S r/D^2.
    Wr=upper(Rb/Dmin*Wnu+d1/(Dmin*Dmin)*2*Mr/eps)
    lt('entire_inner_radial_correction',Wr,I('1.2e-10'))

    def phi_second(base,rad,ell,slope):
        rl=base-rad
        den=1-2*rad/rl-rad*rad*(1+I(ell*(ell+1))/(rl*rl))
        gt('radial_ODE_denominator_'+str(ell)+'_'+str(base.lo)[:10],den,0)
        bp=ubabs(slope)/den
        return upper((2/rl+(1+I(ell*(ell+1))/(rl*rl))*rad)*bp)
    def p3(R):
        return I('5/16')*(R**3+(1/R)**3)+I('3/16')*(R+1/R)
    # Complete 512-mode finite REPRESENTATION; the exact infinite correction is Wr.
    inner_terms=[]
    pref=ar.expi(a+2*d0); rn=a/Rlo; sw=I(1);rp=rn
    for n in range(512):
        inner_terms.append(upper(wa[n]*pref*rp*(2+I(n+1)/Rlo)*sw))
        sw=sw*si;rp=rp*rn
    inner_out=upper(sum(inner_terms,I(0)))
    inner_aux=upper((phi_second(a,d0,0,s0)+ca*p3(si)*phi_second(a,d0,3,s0))*d0)
    mi=(si+1/si)/2
    inner_plane=upper(za*mi*ar.expi(Rb*mi))
    inner_error=upper(inner_out+inner_aux+inner_plane+Wr)

    K=I('1.0003')/a; Am=K*a; Ap=K*b
    dm=I('.00005');dp=I('.000001')
    wmhi=Am+dm;wmlo=Am-dm;wphi=Ap+dp;wplo=Ap-dp
    gt('inner_phase_outside_unit',wmlo,1)
    lt('inner_phase_inside_data_domain',wmhi,si)
    H=I('9.92');lt('outer_phase_inside_true_data_domain',wphi,H)
    # Reuse the full inherited phase proof, but check that its exact parameters
    # match this assembly. These tests do not replace the original Jordan proof.
    expected_phase = {
        'common_phase_level': K, 'auxiliary_ball_radius': I('.9999')*a,
        'exp_auxiliary_width': I('.9999')*a*K,
        'inner_w_center': Am, 'outer_w_center': Ap,
        'inner_w_disk_radius': dm, 'outer_w_disk_radius': dp,
    }
    for name, value in expected_phase.items():
        lt('inherited_phase_parameter_'+name, ubabs(iv(ph[name])-value), I('1e-140'))
    gt('positive_auxiliary_width',iv(ph['exp_auxiliary_width']),1)
    lt('inherited_inner_disk_self_map',iv(ph['inner_fixed_point_displacement']),dm)
    lt('inherited_outer_disk_self_map',iv(ph['outer_fixed_point_displacement']),dp)
    for name in ['inner_fixed_point_lipschitz','outer_fixed_point_lipschitz']:
        lt('inherited_'+name,iv(ph[name]),1)
    for name in ['real_wall_gap_lower','inner_normal_square_modulus_lower',
                 'outer_normal_square_modulus_lower','updated_Re_z_lower']:
        gt('inherited_'+name,iv(ph[name]),0)

    hh=iv(ep['endpoint_actual_root_norm']);rl=b-hh
    outer_terms=[]; pref=ar.expi(b+2*hh)*a/rl; t=a*wphi/rl;tn=I(1)
    for n in range(512):
        outer_terms.append(upper(wa[n]*pref*tn*(2+I(n+1)/rl)))
        tn=tn*t
    outer_out=upper(sum(outer_terms,I(0)))
    outer_aux=upper((phi_second(b,hh,0,al)+ca*p3(wphi)*phi_second(b,hh,3,be))*hh)
    mp=(wphi+1/wplo)/2
    outer_plane=upper(za*mp*ar.expi((b+hh)*mp))
    Mc=iv(ep['endpoint_current_complete_Dirichlet_correction'])
    outer_corr=upper(Mc/I('.0001')/(1-hh/I('.0001'))**2)
    outer_error=upper(outer_out+outer_aux+outer_plane+outer_corr)

    # Reference and actual contours are different; pay both evaluation changes.
    mum=(wmhi+1/wmlo)/2
    muerrm=(1+1/wmlo**2)*dm/2
    muerrp=(1+1/wplo**2)*dp/2
    coordm=upper(s0.ab()*ca*(I('7.5')*mum*mum+I('1.5'))*muerrm)
    coordp=upper(be*ca*(I('7.5')*mp*mp+I('1.5'))*muerrp)
    EM=upper(inner_error+coordm); EP=upper(outer_error+coordp)
    bm0=upper(s0.ab()*(1+ca*p3(Am)))
    bp0=upper(al.ab()+be*ca*p3(Ap))
    A3=s0*v*I('5/16')*(be*Ap**3-al*Am**3)
    A1=s0*v*I('3/16')*(be*Ap-al*Am)
    AN1=s0*v*I('3/16')*(be/Ap-al/Am)
    AN3=s0*v*I('5/16')*(be/(Ap**3)-al/(Am**3))
    lead=abs_iv(A3)
    rest=upper(abs_iv(A1)+abs_iv(AN1)+abs_iv(AN3))
    ref_lower=lower(lead-rest)
    Derr=upper(EM*bp0+EP*bm0+EM*EP)

    # g_mu' and R_+' on the actual circle from full A_H norms, not angular sampling.
    G=iv(ep['new_full_phase_norm_upper'])
    xpmin=(1-1/wplo**2)/2
    fder=upper((1/(2*wplo*(1-wphi/H))+1/(2*wplo*(1-1/(wplo*H))))/xpmin)
    Gp=upper(G*fder);Rprime=upper(hh*fder)
    Sp=(wphi+1/wplo)/2
    chiden=b-hh-Sp*Rprime;gt('phase_velocity_denominator',chiden,0)
    chi=upper(Sp/chiden)
    Hc_margin=lower((-al)*v-be*v*(uc-u).ab()*p3(wphi))
    gt('Hc_zero_free_on_filled_outer_domain',Hc_margin,I('.0069'))
    Pubm=upper((s0/al).ab()+(1+u.ab()/v)/(-al)*inner_error)
    transport=upper((al*v).ab()/Hc_margin*chi*Gp*Pubm)
    Bmin=lower(ref_lower-Derr-transport)
    ddefect=iv(prev['endpoint_root_derivative_defect'])
    lt('outer_root_radial_derivative_unit',ddefect,I('.00004'))
    eprop_lower=lower((a-d0)/(b+hh)*((1-1/wmlo**2)/(1+1/wplo**2)).sqrt())
    symbol_lower=lower(eprop_lower*Hc_margin/((-al)*v*(1+ddefect))*Bmin)
    gt('reference_cubic_dominance',ref_lower,521)
    lt('all_field_and_contour_error',Derr,I('22.1'))
    lt('nonzero_residual_coordinate_transport',transport,I('.000025'))
    gt('normalized_principal_symbol_lower',Bmin,I('499.7'))
    gt('complete_principal_symbol_lower',symbol_lower,I('.38'))
    # Entire homotopy to a nonzero cubic. This certifies winding 3, not full invertibility.
    lt('full_homotopy_gap',rest+Derr+transport,lower(lead))

    result={
        'campaign_id':'WEB-B01-GOAL20-20260915','campaign_round':11,
        'version':'v024_goal20_same_phase_fredholm','arithmetic':'512-bit outward dyadic integer intervals',
        'physical_object':'Same round09 descent endpoint with operator-defined full geometry/source increments; not a new point',
        'input_sha256':{k:x['sha256'] for k,x in manifest.items()},
        'source':{'u':u.dump(),'z_real':z.r.dump(),'z_imag':z.i.dump(),'a':a.dump(),'b':b.dump(),'q':q.dump(),'alpha':al.dump(),'beta':be.dump(),'s0':s0.dump(),'v':v.dump()},
        'phase':{'K':K.dump(),'inner_reference_radius':Am.dump(),'outer_reference_radius':Ap.dump(),'inner_disk':dm.dump(),'outer_disk':dp.dump(),'inner_data_radius':si.dump(),'density_radius':sd.dump(),'rotation_derivative_radius':eps.dump(),'c_aux':(I('.9999')*a).dump(),'exp_tau':(I('.9999')*a*K).dump()},
        'normal_correction':{'old_full_inner_defect':Mr.dump(),'density_inverse_inherited':Kphi.dump(),'density_bound':Mp.dump(),'d0':d0.dump(),'d1_inflated':d1.dump(),'d2_inflated':d2.dump(),'single_kernel_bound':Is.dump(),'double_kernel_and_adjoint_bound':Kd.dump(),'inverse_metric_bound':gi.dump(),'density_surface_gradient':phig.dump(),'density_surface_laplacian':philap.dump(),'normal_derivative_upper':Wnu.dump(),'radial_derivative_upper':Wr.dump()},
        'field_errors':{'inner_finite_outgoing_terms':[x.dump() for x in inner_terms],'outer_finite_outgoing_terms':[x.dump() for x in outer_terms],'inner_outgoing_sum':inner_out.dump(),'inner_auxiliary_shift':inner_aux.dump(),'inner_entire_plane':inner_plane.dump(),'inner_total':inner_error.dump(),'outer_outgoing_sum':outer_out.dump(),'outer_auxiliary_shift':outer_aux.dump(),'outer_entire_plane':outer_plane.dump(),'outer_full_correction':outer_corr.dump(),'outer_total':outer_error.dump(),'inner_contour_shift':coordm.dump(),'outer_contour_shift':coordp.dump()},
        'principal_symbol':{'reference_Laurent_coefficients':{'3':A3.dump(),'1':A1.dump(),'-1':AN1.dump(),'-3':AN3.dump()},'reference_cubic_modulus':lead.dump(),'reference_other_terms_upper':rest.dump(),'reference_lower_bound':ref_lower.dump(),'field_and_contour_error_upper':Derr.dump(),'g_mu_derivative_upper':Gp.dump(),'phase_velocity_upper':chi.dump(),'Hc_lower_bound':Hc_margin.dump(),'Pu_inner_radial_upper':Pubm.dump(),'coordinate_transport_upper':transport.dump(),'normalized_bracket_lower_bound':Bmin.dump(),'propagation_amplitude_lower_bound':eprop_lower.dump(),'full_principal_symbol_lower_bound':symbol_lower.dump(),'winding_number':3},
        'index_accounting':{'full_scalar_geometry_to_Hplus':-3,'remove_Fourier_constant':1,'original_real_source_parameters':3,'physical_amplitude_row':-1,'complete_augmented_index':0},
        'strict_gates':gates,
        'full_current_same_phase_derivative_Fredholm':'PROVED_WITH_THE_FULL_OPERATOR_REMAINDER_RETAINED',
        'full_current_same_phase_derivative_invertible':False,
        'numerical_finite_Schur_block_certified':False,'nonlinear_iteration_closed':False,
        'new_F_zero':False,'all_c_fin_zero':False,'pure_plane_wave_terminal':False,
        'independent_audit':'NOT_RUN','local_RH_action':'NONE',
    }
    arg.out.mkdir(parents=True,exist_ok=False)
    (arg.out/'same_phase_certificate.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for name,x in [('INNER_RADIAL_CORRECTION',Wr),('INNER_FIELD_ERROR',inner_error),('OUTER_FIELD_ERROR',outer_error),('REFERENCE_GAP',ref_lower),('FIELD_AND_CONTOUR_ERROR',Derr),('TRANSPORT_ERROR',transport),('NORMALIZED_SYMBOL_LOWER',Bmin),('FULL_SYMBOL_LOWER',symbol_lower)]:
        print(name, x.approx())
    print('WINDING_NUMBER 3; FULL_AUGMENTED_FREDHOLM_INDEX 0')
    print('ALL_STRICT_GATES',len(gates),'PASS; F_ZERO false; FULL_INVERSE false')

if __name__=='__main__':main()
