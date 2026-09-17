#!/usr/bin/env python3
"""GOAL20B09: full original root-rank-one enclosure; no new PDE/root solve.

Exact integers/Fraction + inherited outward 512-bit scalar primitives.
All old inputs are hashed. The spherical auxiliary field is used only through
bounded finite Laurent moment functionals, never through an unproved large-circle
trace. Full non-spherical differences, all modes, and root comparison errors remain.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, math, sys
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)
BITS=512; SCALE=1<<BITS; N=320; DEG=258

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rat(x): return F(int(x['numerator']),int(x['denominator']))
def loadmodule(p):
    spec=importlib.util.spec_from_file_location('goal20b_density_scalar_original',p)
    m=importlib.util.module_from_spec(spec);sys.modules[spec.name]=m;spec.loader.exec_module(m);return m

def run(web:Path,specfile:Path,out:Path):
    if out.exists() and any(out.iterdir()):raise ValueError('output directory must be empty')
    out.mkdir(parents=True,exist_ok=True)
    manifest=json.loads(specfile.read_text());paths={};hashes={}
    for r in manifest['files']:
        p=web/r['web_relative_path']
        if not p.is_file() or p.stat().st_size!=r['bytes'] or sha(p)!=r['sha256']:
            raise ValueError('input byte mismatch: '+str(p))
        paths[r['alias']]=p;hashes[r['web_relative_path']]=r['sha256']
    h=loadmodule(paths['helper']);up=h.up;down=h.down;sh=h.sqrthi;sl=h.sqrtlo;show=h.show
    b1,b2,b4,b6,b8,same=[json.loads(paths[k].read_text()) for k in ['b1','b2','b4','b6','b8','same']]
    src=same['source'];normal=same['normal_correction'];bindings=[]
    for name,obj in [('b2',b2),('b4',b4),('b8',b8)]:
        if obj['source_intervals']!=src:raise ValueError('different actual source '+name)
        bindings.append('same_actual_source_'+name)
    origsame=next(v for k,v in b1['input_sha256'].items() if k.endswith('/same_phase_parent.json'))
    if origsame!=sha(paths['same']):raise ValueError('normal-density raw not bound to B1')
    bindings.append('same_original_density_certificate')
    for alias in ['b2','b4','b6']:
        rel=next(r['web_relative_path'] for r in manifest['files'] if r['alias']==alias)
        if b8['input_sha256'].get(rel)!=sha(paths[alias]):raise ValueError('B8 dependency mismatch '+alias)
        bindings.append('B8_'+alias)
    if rat(b1['density_jet']['density_bound'])!=h.hi(normal['density_bound']):raise ValueError('density mismatch')
    if rat(b1['density_jet']['old_entire_boundary_residual'])!=h.hi(normal['old_full_inner_defect']):raise ValueError('residual mismatch')
    bindings+=['complete_density_bound','complete_inner_residual_bound']
    al,ah=h.interval(src['a']);bl,bh=h.interval(src['b']);ql,qh=h.interval(src['q']);ul,uh=h.interval(src['u'])
    um=max(abs(ul),abs(uh));alpha_min=-h.hi(src['alpha']);bet=h.hi(src['beta']);v=F(1,10)
    d0,d1,d2=[h.hi(normal[k]) for k in ['d0','d1_inflated','d2_inflated']]
    Mphi=h.hi(normal['density_bound']);Mr=h.hi(normal['old_full_inner_defect'])
    Rb=up(ah+d0);Rlo=down(al-d0);lam=up(1/(2*al));pi0,pi1=h.pi_interval()
    B0=rat(b8['fixed_w_reference']);A=F('1.0003');Blo=down(A*bl/ah);Bhi=up(A*bh/al)
    gamma=up(max(abs(Blo/B0-1),abs(Bhi/B0-1)))
    C=up(10**6*bet*bet*v);Cp=up((1+um/v)/alpha_min)
    CpHilbert=up(sh(1+(um/v)**2)/alpha_min)
    hbar=rat(b8['whole_interpolating_height']);h0=hbar-rat(b8['global_root_difference_A992'])
    gates=[]
    def lt(name,l,r):
        ok=F(l)<F(r);gates.append({'name':name,'left':show(l),'right':show(r),'passed':ok})
        if not ok:raise ArithmeticError(name)
    lt('positive_real_inner_radius',0,Rlo)
    lt('reference_circle_larger_than_two',2,B0)
    lt('reference_circle_inside_original_outer_domain',B0,F('9.92'))
    lt('root_tube_inside_inherited_tube',hbar,F('3e-10'))
    lt('reference_radius_rounding',gamma,F('2e-24'))
    # Full non-spherical boundary-kernel difference. Exact common 1/2 jump cancels.
    Dmax=sh(Rb*Rb+d1*d1);Area=up(Rb*Dmax)
    deltaA=up(max(Area-al*al,ah*ah-Rlo*Rlo))
    deltaD=up(max(Dmax-al,ah-Rlo))
    deltaS=up(max(sh(Rb*Rb+(pi1*d1/2)**2)-al,ah-Rlo))
    near=up((Rb*pi1*pi1*(d1+d2)/8+pi1*d1*d1/4)/Rlo**3)
    ca=up((Rb+d0)*d1/Rlo**3);cb=up(2*Rb*d0/Rlo**3);cc=up(deltaD/(2*al*Rlo))
    delta=F(1,32)
    power=F(1,3);log2=F(0)
    for j in range(256):
        log2=up(log2+2*power/(2*j+1));power=up(power/9)
    log2=up(log2+2*power/(513*(1-F(1,9))));log64=up(6*log2)
    int_near=up(near*(delta*delta/2+delta/Rlo))
    int_far=up(ca*(2-delta+log64/Rlo)+cb*(log64+(1/delta-F(1,2))/Rlo))
    int_const=up(cc*(2+2/Rlo))
    deltaB=up(deltaA*lam+F(4,3)*Area*lam*deltaS+Area*(int_near+int_far+int_const)/2)
    lt('whole_pulled_back_boundary_operator_difference',deltaB,F('.0066'))
    geom={'d0':show(d0),'d1':show(d1),'d2':show(d2),'R_lower':show(Rlo),'R_upper':show(Rb),
      'density_upper':show(Mphi),'whole_inner_residual_upper':show(Mr),'area_jacobian_upper':show(Area),
      'area_difference':show(deltaA),'normal_denominator_difference':show(deltaD),'distance_difference_per_chord':show(deltaS),
      'secant_near_quadratic_bound':show(near),'secant_far_inverse_chord':show(ca),'secant_far_inverse_chord_square':show(cb),
      'secant_constant_difference':show(cc),'chord_split':show(delta),'log64_upper':show(log64),
      'near_integral':show(int_near),'far_integral':show(int_far),'constant_integral':show(int_const),
      'complete_boundary_operator_difference_L2':show(deltaB)}
    print('BOUNDARY_OPERATOR_DIFFERENCE',show(deltaB)['decimal_display'],flush=True)
    # Exact finite test P3^2 times all original signed exterior rows.
    p3={3:F(5,16)*B0**3,-3:F(5,16)/B0**3,1:F(3,16)*B0,-1:F(3,16)/B0}
    p32={}
    for i,x in p3.items():
        for j,y in p3.items():p32[i+j]=p32.get(i+j,F(0))+x*y
    prows=[[rat(x) for x in r['coefficients']] for r in b2['all_259_exact_exterior_rows']]
    if len(prows)!=259 or any(len(r)!=258 for r in prows):raise ValueError('exterior row dimensions')
    ks=list(range(-5,265));qrows=[];Qnums=[];Qdens=[]
    for p in prows:
        q=[]
        for k in ks:
            q.append(sum((c*p[k+j-1] for j,c in p32.items() if 1<=k+j<=258),F(0)))
        den=math.lcm(*(x.denominator for x in q));nums=[x.numerator*(den//x.denominator) for x in q]
        qrows.append(q);Qnums.append(nums);Qdens.append(den)
    # Scaled exact Laurent-to-Legendre weights; no q^n-underflow followed by B0^n amplification.
    # f[n,k] = B0^(k-n) a_((n-k)/2) a_((n+k)/2), all n>=|k| and same parity.
    aa=[F(math.comb(2*j,j),4**j) for j in range(N+1)]
    invlo=[F(1)];invhi=[F(1)]
    for j in range(N+6):invlo.append(down(invlo[-1]/B0));invhi.append(up(invhi[-1]/B0))
    transforms=[]
    for n in range(N):
        ent=[]
        for ix,k in enumerate(ks):
            if abs(k)<=n and (n-k)%2==0:
                w=aa[(n-k)//2]*aa[(n+k)//2]
                fl=int(down(invlo[n-k]*w)*SCALE);fu=int(up(invhi[n-k]*w)*SCALE)
                ent.append((ix,fl,fu))
        transforms.append(ent)
    ell=[];pair_raw=[]
    for i,(nums,den) in enumerate(zip(Qnums,Qdens)):
        lows=[];highs=[];absrow=[]
        for ent in transforms:
            low=high=0
            for k,fl,fu in ent:
                z=nums[k]
                if z>=0:low+=z*fl;high+=z*fu
                else:low+=z*fu;high+=z*fl
            li=low//den;ui=-((-high)//den)
            lows.append(str(li));highs.append(str(ui));absrow.append(F(max(abs(li),abs(ui)),SCALE))
        ell.append(absrow)
        pair_raw.append({'row':i,'binary_scale':BITS,'mode_start':0,'lower_integers':lows,'upper_integers':highs})
    print('CONTINUOUS_SIGNED_TEST_MODE_PAIRINGS',259,N,flush=True)
    # Full normalized sphere response and real non-spherical layer-moment correction.
    ea=h.exphi(ah);t=up(Rb/bl);qB=up(qh*B0);tB=up(t*B0)
    ratios=[];vmods=[]
    for n in range(N):
        if n<256:
            rr=b2['all_256_exact_reference_radial_ratios'][n]
            am=max(abs(rat(rr['v_b_over_v_a_real']['lower'])),abs(rat(rr['v_b_over_v_a_real']['upper'])))
            bm=max(abs(rat(rr['v_b_over_v_a_imag']['lower'])),abs(rat(rr['v_b_over_v_a_imag']['upper'])))
            ratio=sh(am*am+bm*bm);vb=up(ea*ratio)
        else:
            vb=up(1+F(49,2*(2*n-1))/(1-F(49,2*n))+F(1,2**(n-64)));ratio=vb
        ratios.append(ratio);vmods.append(vb)
    qpow=F(1);tpow=F(1);spherefac=[];diffac=[];mode_records=[]
    for n in range(N):
        sf=up(qh*qpow*ratios[n]);ex=h.exphi(Rb*Rb/(2*(2*n+3)))
        dp=up((d0*(n*(n+1)+Rb*Rb)+lam*deltaA+lam*ah*ah*d0*(F(n)/Rlo+Rb/(2*n+3)))/sl(2*n+1)
               +d1*sh(F(n*(n+1),2*n+1)))
        df=up(tpow/bl*vmods[n]*ex*dp)
        spherefac.append(sf);diffac.append(df)
        mode_records.append({'n':n,'normalized_Hankel_ratio_modulus':show(ratios[n]),'normalized_v_n_b_modulus':show(vmods[n]),
                             'paired_sphere_response_factor':show(sf),'paired_full_source_surface_difference_factor':show(df)})
        qpow=up(qpow*qB);tpow=up(tpow*tB)
    # Complete mode tail n>=N, NOT zero padding. Polynomial-geometric sums.
    Vtail=up(1+F(49,2*(2*N-1))/(1-F(49,2*N))+F(1,2**(N-64)))
    tail_sphere_geo=up(F(2*N+1)/(1-qh*qh)+2*qh*qh/(1-qh*qh)**2)
    aa2=d0;aa1=up(d0+lam*ah*ah*d0/Rlo+d1)
    aa0=up(d0*Rb*Rb+lam*deltaA+lam*ah*ah*d0*Rb/3+d1)
    gs0=1/(1-t);gs1=t/(1-t)**2;gs2=t*(1+t)/(1-t)**3
    tail_poly=up((aa2*N*N+aa1*N+aa0)*gs0+(2*aa2*N+aa1)*gs1+aa2*gs2)
    tail_d_factor=up(tpow/bl*Vtail*h.exphi(Rb*Rb/(2*(2*N+3)))*tail_poly)
    tail_e_factor=up(qh*qpow*Vtail)
    lt('complete_mode_tail_ratio',t,F('.102'))
    wbudgets=[];momrows=[]
    Cproj=up(C*CpHilbert)
    for i,er in enumerate(ell):
        qtail=up(sum((abs(z)*invhi[N-k] for k,z in zip(ks,qrows[i])),F(0)))
        n2=F(0);dd=F(0)
        for n,ellabs in enumerate(er):
            term=up(ellabs*spherefac[n]);n2=up(n2+(2*n+1)*term*term)
            dd=up(dd+ellabs*diffac[n])
        ts=up((qtail*tail_e_factor)**2*tail_sphere_geo);td=up(qtail*tail_d_factor)
        norm=sh(n2+ts);dif=up(dd+td)
        sphere_part=up(Cproj*norm*Mr);boundary_part=up(Cproj*norm*deltaB*Mphi);source_part=up(Cproj*dif*Mphi)
        total=up(sphere_part+boundary_part+source_part);wbudgets.append(total)
        momrows.append({'row':i,'sphere_functional_norm':show(norm),'source_surface_difference_functional_bound':show(dif),
          'full_sphere_mode_tail_squared':show(ts),'full_source_surface_mode_tail':show(td),
          'sphere_residual_part':show(sphere_part),'nonsphere_boundary_operator_part':show(boundary_part),
          'nonsphere_source_surface_part':show(source_part),'complete_W_moment_column_bound':show(total)})
    print('COMPLETE_W_MOMENT_MAX',show(max(wbudgets))['decimal_display'],flush=True)
    print('COMPLETE_W_MOMENT_SOURCE_ROW',show(wbudgets[256])['decimal_display'],flush=True)
    # Replace actual finite root difference by the complete W moment, with ALL remaining errors.
    def mag_interval(x):
        if 'lo_integer' in x:return max(abs(h.lo(x)),abs(h.hi(x)))
        return max(abs(rat(x['lower'])),abs(rat(x['upper'])))
    S=rat(b6['H_extension']);circle_records=[];best=[None]*258;choices=[None]*258
    for j,circ in enumerate(b8['all_circles']):
        rho=rat(circ['radius']);sw=rat(circ['fixed_w_radius']);sbound=rat(circ['root_gap_upper'])
        c2=b2['contour_certificates'][j];c4=b4['contour_certificates'][j]
        if rat(c2['radius'])!=rho or rat(c4['radius'])!=rho:raise ValueError('contour order mismatch')
        lt('fixed_circle_covered_by_Delta_'+str(j),sw,rat(c4['w_upper']))
        rpow=F(1);qr=F(0)
        for n,row in enumerate(b6['all256_weighted_coefficients_at_b']):
            qr=up(qr+mag_interval(row['H_weighted_P_radial_correction_at_b'])*rpow);rpow=up(rpow*sw/S)
        qr=up(qr+rat(b6['complete_plane_tail_P_radial'])*rpow+hbar*rat(circ['radial_denominator_derivative']))
        lt('whole_radial_path_derivative_defect_'+str(j),qr,F('.001'))
        wr=rat(c2['kernel']['radial_correction_upper']);dval=rat(c4['delta_value_upper']);source=rat(circ['source_projection_defect'])
        # s + P_star W(b) = (1-d_average)s + P_star Delta(R*) - source_difference
        #                          - P_star[W(R*)-W(b)].
        eroot=up(qr*sbound+Cp*(h0*wr+dval)+source)
        pbound=F(5,16)*(sw**3+sw**-3)+F(3,16)*(sw+sw**-1)
        powfactor=up((1+gamma)*(1+hbar/bl));pf=F(1);rinv=F(1);errs=[]
        for k in range(1,259):
            pf=up(pf*powfactor);rinv=up(rinv/rho)
            value=up(C*rinv*pbound*pbound*(eroot+(pf-1)*sbound));errs.append(value)
            if best[k-1] is None or value<best[k-1]:best[k-1]=value;choices[k-1]=j
        circle_records.append({'radius':show(rho),'fixed_w_radius':show(sw),'root_difference_bound':show(sbound),
          'actual_Bg_radial_derivative_defect':show(qr),'root_linearization_error':show(up(qr*sbound)),
          'W_to_comparison_sphere_error':show(up(Cp*h0*wr)),'finite_Delta_error':show(up(Cp*dval)),
          'exact_source_projection_difference_bound':show(source),'complete_root_to_W_value_error':show(eroot),
          'all258_remaining_rankone_coefficient_bounds':[show(x) for x in errs]})
    nu=[];rows=[]
    for i,p in enumerate(prows):
        err=up(sum((abs(z)*b for z,b in zip(p,best)),F(0)));bound=up(wbudgets[i]+err);nu.append(bound)
        rows.append({'row':i,'complete_W_moment':show(wbudgets[i]),'complete_root_comparison_remainder':show(err),
                     'nu_lower':show(-bound),'nu_upper':show(bound)})
    maxnu=max(nu);diag=nu[256];den=down(1-diag)
    lt('complete_rankone_column_norm',maxnu,F('.85'))
    lt('original_source_diagonal_modulus',diag,F('.1'))
    lt('rankone_denominator_positive',F('.9'),den)
    inv=up(max(1/den,max(1+nu[i]/den for i in range(259) if i!=256)))
    lt('rankone_factor_full_inverse',inv,F('1.95'))
    old=[rat(r['rankone_adjusted_known_centre_to_exact_outer_table']) for r in b8['all259_preconditioned_rows']]
    anew=[up(old[i]+nu[i]*old[256]/den) for i in range(259)];newmax=max(anew)
    lt('known_connected_error_after_exact_rankone_inverse',newmax,F('.46'))
    for i,row in enumerate(rows):row.update({'inherited_rankone_adjusted_known_error':show(old[i]),'after_exact_rankone_inverse_known_error':show(anew[i])})
    outcome={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':9,'version':'rankone_resolvent_v001',
      'scope':'COMPLETE ORIGINAL ROOT-RANK-ONE UNIT AND EXACT RANK-ONE RESOLVENT; NOT FULL SCHUR/DF OR F=0',
      'arithmetic':'integers/Fraction; outward512bit; no floating arithmetic in acceptance',
      'input_sha256':hashes,'binding_checks':bindings,'source_intervals':src,
      'geometry_boundary_kernel':geom,'fixed_w_reference':show(B0),'actual_reference_relative_error':show(gamma),
      'projection_real_linear_Hilbert_norm':show(CpHilbert),'mode_cutoff_for_moment_evaluation':N,
      'actual_W_infinite_modes_retained':True,'spherical_auxiliary_evaluated_on_unproved_large_circle':False,
      'full_mode_tail_constants':{'Vtail':show(Vtail),'spherical_squared_geometric_sum':show(tail_sphere_geo),
         'source_surface_polynomial_sum':show(tail_poly),'source_surface_tail_factor':show(tail_d_factor),'spherical_tail_factor':show(tail_e_factor)},
      'all320_paired_mode_factors':mode_records,'all259_complete_W_moment_rows':momrows,
      'all11_root_comparison_contours':circle_records,
      'all258_remaining_coefficient_choices':[{'frequency':k+1,'circle_index':choices[k],'upper':show(best[k])} for k in range(258)],
      'all259_rankone_intervals_and_error_rows':rows,'complete_rankone_norm_upper':show(maxnu),
      'nu256_interval':{'lower':show(-diag),'upper':show(diag)},'one_minus_nu256_interval':{'lower':show(den),'upper':show(up(1+diag))},
      'exact_rankone_inverse_norm_upper':show(inv),'known_connected_error_after_rankone_inverse_upper':show(newmax),
      'rankone_actual_signed_midpoints_computed':False,'rankone_column_inclusion_computed':True,
      'rankone_unit_denominator_certified':True,'rankone_column_set_to_zero':False,
      'unknown_density_numerically_solved':False,'source_or_root_updated':False,
      'current_full_Schur_inverse_certified':False,'continuous_machine_array_transfer_certified':False,
      'full_primal_dual_feedback_certified':False,'nonlinear_zero_certified':False,'all_c_fin_zero':False,
      'original_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE',
      'publish_status':'PUBLISH_PENDING','strict_gates':gates,'all_required_gates_pass':all(x['passed'] for x in gates)}
    (out/'rankone_resolvent_certificate.json').write_text(json.dumps(outcome,ensure_ascii=False,indent=2)+'\n')
    pairout={'binary_scale':BITS,'definition':'paired_ell_in=B0^(-n) sum_(k=-5)^264 q_ik B0^k a_((n-k)/2) a_((n+k)/2); n>=abs(k), n-k even',
       'finite_signed_test_rows':[{'row':i,'first_frequency':-5,'numerators':[str(z) for z in Qnums[i]],'common_denominator':str(Qdens[i])} for i in range(259)],
       'all259_paired_signed_Legendre_coefficient_intervals':pair_raw,'all_modes_n_ge_cutoff':'retained by explicit complete polynomial-geometric tails in rankone_resolvent_certificate.json'}
    (out/'complete_signed_test_pairings.json').write_text(json.dumps(pairout,ensure_ascii=False,indent=2)+'\n')
    for name,value in [('NU_MAX',maxnu),('NU_SOURCE_DIAGONAL_ABS',diag),('DENOMINATOR_LOWER',den),('EXACT_RANKONE_INVERSE',inv),('KNOWN_CONNECTED_ERROR_AFTER_RANKONE_INVERSE',newmax)]:print(name,show(value)['decimal_display'],flush=True)
    print('STRICT_GATES',len(gates));print('FULL_SCHUR_FEEDBACK_NONLINEAR_PLANE_WAVE_NOT_CERTIFIED')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();run(args.web_root,Path(__file__).resolve().parents[1]/'INPUT_FILES.json',args.out)
if __name__=='__main__':main()
