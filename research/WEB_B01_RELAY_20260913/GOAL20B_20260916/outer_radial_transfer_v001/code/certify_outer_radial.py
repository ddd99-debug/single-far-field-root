#!/usr/bin/env python3
"""Round02: actual exterior radial-data channel, not a full Schur/zero test.

Exact decimal arrays; outward 512-bit rational interval polynomial evaluation.
No PDE/root/density fit, no network, no publication. Old helper definitions only.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, sys
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)

def run(web:Path, spec_path:Path, out:Path):
    spec=json.loads(spec_path.read_text()); paths={}; hashes={}
    for r in spec['files']:
        p=web/r['web_relative_path']; data=p.read_bytes()
        h=hashlib.sha256(data).hexdigest()
        if h!=r['sha256'] or len(data)!=r['bytes']:raise ValueError('input identity: '+str(p))
        paths[r['alias']]=p; hashes[r['repository_path']]=h
    mod=importlib.util.spec_from_file_location('density_helper_r02',paths['helper'])
    helper=importlib.util.module_from_spec(mod);sys.modules[mod.name]=helper;mod.loader.exec_module(helper)
    up,down,sh,sl,hi,lo,show=helper.up,helper.down,helper.sqrthi,helper.sqrtlo,helper.hi,helper.lo,helper.show
    def fq(rec):return F(int(rec['numerator']),int(rec['denominator']))
    def eh(x):
        x=F(x)
        if x<0:raise ValueError('exp majorant argument')
        steps=0
        while x>1:x/=2;steps+=1
        v=helper.exphi(x)
        for _ in range(steps):v=up(v*v)
        return v
    class Iv:
        __slots__=('l','h')
        def __init__(self,l,h=None):self.l=down(F(l));self.h=up(F(l if h is None else h))
        def __add__(self,o):
            if not isinstance(o,Iv):o=Iv(o)
            return Iv(self.l+o.l,self.h+o.h)
        __radd__=__add__
        def __neg__(self):return Iv(-self.h,-self.l)
        def __sub__(self,o):return self+-asiv(o)
        def __mul__(self,o):
            o=asiv(o);v=[self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h]
            return Iv(min(v),max(v))
        __rmul__=__mul__
        def __truediv__(self,o):
            o=asiv(o)
            if o.l<=0<=o.h:raise ZeroDivisionError('interval denominator')
            return self*Iv(1/o.h,1/o.l)
        def square(self):return Iv(0 if self.l<=0<=self.h else min(self.l*self.l,self.h*self.h),max(self.l*self.l,self.h*self.h))
        def absup(self):return max(abs(self.l),abs(self.h))
        def rec(self):return {'lower':show(self.l),'upper':show(self.h)}
    def asiv(o):return o if isinstance(o,Iv) else Iv(o)
    same=json.loads(paths['same_phase'].read_text());ab=json.loads(paths['abel'].read_text())
    end=json.loads(paths['endpoint'].read_text());prev=json.loads(paths['density_certificate'].read_text())
    if same['source']!=ab['source_intervals']:raise ValueError('source mismatch')
    if hashlib.sha256(paths['endpoint'].read_bytes()).hexdigest()!=same['input_sha256']['inputs/true_endpoint_original.json']:raise ValueError('actual endpoint binding')
    if hashes[spec['density_repository_path']]!=spec['density_certificate_sha256']:raise ValueError('round01 result binding')
    fin=json.loads(paths['finite_certificate'].read_text())
    for alias,name in [('R','schur_inverse.txt'),('X','schur_X.txt'),('Y','schur_Y.txt')]:
        if hashlib.sha256(paths[alias].read_bytes()).hexdigest()!=fin['input_sha256'][name]:raise ValueError('original trial '+name)
    gates={}
    def lt(name,x,y):
        ok=F(x)<F(y);gates[name]={'passed':ok,'left':show(x),'right':show(y)}
        if not ok:raise ArithmeticError(name)
    src=same['source']; aL,aH=lo(src['a']),hi(src['a']);bL,bH=lo(src['b']),hi(src['b'])
    alow,ahigh=-hi(src['alpha']),-lo(src['alpha']);beta=hi(src['beta']);u=hi(src['u']);v=F(1,10)
    A=F('1.0003');Bmin=A*bL/aH;Bmax=A*bH/aL;cp=up((1+u/v)/alow);cc=sh(u*u+v*v)
    du_ref=max(abs(F('1.545345')-lo(src['u'])),abs(F('1.545345')-hi(src['u'])))
    normal=same['normal_correction']; d0,d1=hi(normal['d0']),hi(normal['d1_inflated'])
    rlo=aL-d0;rb=aH+d0;area=fq(prev['density_jet']['surface_area_jacobian_upper'])
    density=hi(normal['density_bound']);lambda_up=1/(2*aL)
    height=hi(end['endpoint_actual_root_norm']);M_W=hi(end['endpoint_current_complete_Dirichlet_correction']);g_norm=hi(end['new_full_phase_norm_upper'])
    disk=F(1,10000);H=F('9.92');cw=F(1,1000);dmin=F('0.99996');split=18
    def p3(s):return up(F(5,16)*(s**3+s**-3)+F(3,16)*(s+s**-1))
    Hc_min=down(alow*v-beta*v*du_ref*p3(H));m_bound=up(g_norm/Hc_min)
    lt('Hc_filled_domain_unit',0,Hc_min)
    lt('inherited_true_root_derivative',hi(end['endpoint_actual_root_lipschitz']),1-dmin)
    lt('composition_radius',height,disk)
    radial_high=up(M_W/(disk*(1-height/disk)**2))
    lt('shadow_outer_projected_derivative_unit',cp*radial_high,F('0.00000002'))
    radii=[F(1,5),F(1,4),F(3,10),F(7,20),F(2,5),F(9,20),F(1,2),F(11,20),F(3,5),F(13,20),F(1)]
    # Same exact exterior phase branch across .2 <= |zeta| <= 1.
    eps_ball=F(1,10**10);wtop=Bmax*(1+eps_ball);wbottom=Bmin*F(1,5)*(1-eps_ball)
    lt('outer_phase_entire_annulus_outside_w_unit',1,wbottom-cw)
    lt('outer_phase_entire_annulus_inside_geometry',wtop+cw,H)
    lt('outer_phase_fixed_point_image',height/bL,eps_ball)
    phase_lip=up(wtop*height/(cw*bL));lt('outer_phase_fixed_point_contraction',phase_lip,F('0.000001'))
    # The source relation b-a=2pi is inherited; this only checks compatible enclosures.
    piL,piH=helper.pi_interval()
    lt('inherited_b_minus_a_compatible_lower',bL-aH,2*piH)
    lt('inherited_b_minus_a_compatible_upper',2*piL,bH-aL)
    print('new paired finite Hankel polynomials (all 256 trial modes)',flush=True)
    aiv,biv=Iv(aL,aH),Iv(bL,bH)
    radial_records=[];refR=[];refI=[]
    def poly(n,z):
        # Increasing-power terms: avoids magnifying a dyadic enclosure of
        # a sub-grid leading coefficient by b**n in descending Horner.
        re,im,term=Iv(1),Iv(0),Iv(1)
        for j in range(1,n+1):
            term=term*z*F(2*(n-j+1),j*(2*n-j+1))
            if j%4==0:re=re+term
            elif j%4==1:im=im-term
            elif j%4==2:re=re-term
            else:im=im+term
        return re,im
    for n in range(256):
        ar,ai=poly(n,aiv);br,bi=poly(n,biv);den=ar.square()+ai.square()
        lt('hankel_polynomial_denominator_'+str(n),0,den.l)
        qr=(br*ar+bi*ai)/den;qi=(bi*ar-br*ai)/den
        refR.append(qr.absup());refI.append(qi.absup())
        radial_records.append({'mode':n,'v_b_over_v_a_real':qr.rec(),'v_b_over_v_a_imag':qi.rec()})
    radial_variation=up(2*eh(bH+2*height)*height)
    # Central-binomial angular coefficients kept exact.
    ca=[F(1)]
    for n in range(1,256):ca.append(ca[-1]*F(2*n-1,2*n))
    R,X,Y=[helper.readmat(paths[a]) for a in ['R','X','Y']]
    if (R.m,R.n,X.m,X.n,Y.m,Y.n)!=(259,259,256,259,256,259):raise ValueError('original dimensions')
    weights=[F(8)]*128+[F(1)]*128+[F(10**6),F(100),F(10)]
    col_x=[];col_y=[]
    for j in range(259):
        xv=[F(int(j==128+n)) for n in range(128)]+[-F(X.a[128+n][j],X.den) for n in range(128)]
        yv=[F(int(j==n)) for n in range(128)]+[-F(X.a[n][j],X.den) for n in range(128)]
        col_x.append(xv);col_y.append(yv)
    # Weighted l1 per input mode; summing exact nonnegative terms preserves the column sum bound.
    ax=[sum(weights[j]*abs(col_x[j][n]) for j in range(259)) for n in range(256)]
    ay=[sum(weights[j]*abs(col_y[j][n]) for j in range(259)) for n in range(256)]
    rows=[];row_coefs=[]
    print('all 259 exact exterior preconditioned row combinations',flush=True)
    for i in range(259):
        p=[F(R.a[i][128+m],R.den)/weights[i] for m in range(130)]
        for h in range(128):p.append(-F(sum(R.a[i][j]*Y.a[128+h][j] for j in range(259)),R.den*Y.den)/weights[i])
        tail_energy=sum(x*x for x in p[split:]);rn=sh(tail_energy)
        row_coefs.append(p)
        rows.append({'row':i,'coefficient_frequencies':'outer1..258; actual Fourier, not Legendre',
                     'coefficients':[show(x) for x in p], 'tail_start_frequency':split+1,
                     'tail_l2_upper':show(rn)})
    den_phi=down(1-2*height/(bL-height)-height**2*(1+12/(bL-height)**2))
    lt('original_phi3_radial_ODE_denominator',0,den_phi)
    phi=up(height*beta/den_phi)
    contour_records=[];contour_values=[]
    for idx,rho in enumerate(radii):
        wmin=down(Bmin*rho*(1-height/bL));wmax=up(Bmax*rho*(1+height/bL))
        xm=up((wmax+1/wmax)/2);ym=up((wmax-1/wmax)/2);qn=sh((wmax*wmax+wmax**-2)/2)
        if rho<1:
            perturb=up(height*(2*bH+height+2*rb*qn))
            re_sq=down((bL-rb*wmax)*(bL-rb/wmax)-perturb)
            lt('kernel_real_distance_squared_'+str(rho),0,re_sq)
            lt('radial_monotonicity_source_'+str(rho),rb,bL*xm)
            lt('radial_monotonicity_target_'+str(rho),rb*wmax,bL)
            sm=sl(re_sq);im_s=up((2*bH*rb*ym+perturb)/(2*sm));exp_s=eh(im_s)
            zabs=up((bH+height)*qn+rb);qdotz=up(bH+height+rb*qn)
            u1=up(sm**-2+sm**-3);u2=up(sm**-3+3*sm**-4+3*sm**-5)
            radial=up(area*density*exp_s*(qn*u1+qdotz*zabs*u2+lambda_up*qdotz*u1))
            kernel={'real_distance_squared_lower':show(re_sq),'distance_modulus_lower':show(sm),
                    'imaginary_distance_upper':show(im_s),'Green_exponential_upper':show(exp_s),
                    'complex_unit_vector_norm_upper':show(qn),'q_dot_displacement_upper':show(qdotz),
                    'displacement_norm_upper':show(zabs),'radial_correction_upper':show(radial)}
        else:
            radial=radial_high;kernel={'method':'inherited whole A_9.92 radial disk plus full composition',
                                      'radial_correction_upper':show(radial)}
        pj=p3(wmax);hc=up(ahigh*v+beta*v*du_ref*pj)
        gp=up(2*g_norm/(cw*(1-wmin**-2)));rp=up(2*height/(cw*(1-wmin**-2)))
        sb=up((wmax+1/wmin)/2);chi_den=down(bL-height-sb*rp)
        lt('moving_output_denominator_'+str(rho),0,chi_den);chi=up(sb/chi_den)
        mr=up(beta*pj+hi(same['field_errors']['outer_total'])/v)
        Ktrue=up((hc*mr+chi*gp)/dmin)
        ds=down(dmin-cp*radial);lt('outer_shadow_d_'+str(rho),F('0.9999'),ds)
        dK=up((hc/v+Ktrue*cp)*radial/ds)
        mode_re=[];mode_im=[];px=[];py=[];trace_modes=[]
        t=up(wmin**-2);rhopow=F(1)
        for n in range(256):
            # Horner in positive t: no angular cancellation claimed.
            sm=F(0)
            for j in range(n,-1,-1):sm=up(sm*t+ca[j]*ca[n-j])
            ell=up(sh(F(2*n+1,2))*sm)
            sf=up((aH/(bL-height))*rhopow*ell)
            re=up(sf*(refR[n]+radial_variation));im=up(sf*(refI[n]+radial_variation))
            pr=up((re+(u/v)*im)/alow);pcy=up((cc*cc/v)*im/alow)
            mode_re.append(re);mode_im.append(im);px.append(pr);py.append(pcy)
            trace_modes.append({'mode':n,'normalized_angular_upper':show(ell),'real_trace_upper':show(re),
                                'imag_trace_upper':show(im),'P_x_upper':show(pr),'P_cy_upper':show(pcy)})
            rhopow=up(rhopow*rho)
        source_u=up(phi*pj/alow+m_bound/alow)
        plane=eh((bH+height)*ym+height*xm);source_z=up(cp*F(1,10**17)*plane)
        tsum=up(sum(ax[n]*px[n]+ay[n]*py[n] for n in range(256))+weights[256]*source_u+(weights[257]+weights[258])*source_z)
        cols=[]
        for j in range(259):
            val=up(sum(abs(col_x[j][n])*px[n]+abs(col_y[j][n])*py[n] for n in range(256)))
            if j==256:val=up(val+source_u)
            if j in [257,258]:val=up(val+source_z)
            cols.append(val)
        # Either summation is valid; retain a rigorous comparison and use the larger.
        tsum=max(tsum,up(sum(weights[j]*cols[j] for j in range(259))))
        agg=up(dK*tsum)
        rec={'radius':show(rho),'w_modulus_lower':show(wmin),'w_modulus_upper':show(wmax),
             'kernel':kernel,'P3_upper':show(pj),'Hc_upper':show(hc),'g_mu_prime_upper':show(gp),
             'R_mu_prime_upper':show(rp),'chi_upper':show(chi),'true_effective_coefficient_upper':show(Ktrue),
             'shadow_projected_radial_lower':show(ds),'effective_coefficient_difference_upper':show(dK),
             'complete_projected_trial_trace_sum_upper':show(tsum),'all_columns_error_sum_upper':show(agg),
             'all_259_projected_trial_numerator_upper':[show(x) for x in cols],
             'full_finite_trial_modes':trace_modes}
        contour_records.append(rec);contour_values.append((rho,radial,dK,tsum,agg,cols))
        print('radius',str(rho),'radial',show(radial)['decimal_display'],'row-input aggregate',show(agg)['decimal_display'],flush=True)
    choices=[];minbounds=[]
    for m in range(1,split+1):
        candidates=[(up(item[4]/item[0]**m),j) for j,item in enumerate(contour_values[:-1])]
        value,j=min(candidates)
        choices.append({'frequency':m,'contour_index':j,'radius':show(contour_values[j][0]),'complete_column_sum_coefficient_upper':show(value)})
        minbounds.append(value)
    highagg=contour_values[-1][4];res=[]
    for i,p in enumerate(row_coefs):
        lowpart=up(sum(abs(p[m-1])*minbounds[m-1] for m in range(1,split+1)))
        highpart=up(sh(sum(x*x for x in p[split:]))*highagg);total=up(lowpart+highpart)
        old=fq(prev['stationary_center_channel_rows'][i]['total_inner_background_channel'])
        res.append({'row':i,'low_frequency_continuous_integral_upper':show(lowpart),'remaining_all_rows_l2_upper':show(highpart),
                    'outer_radial_background_center_upper':show(total),'inherited_inner_radial_and_amplitude_upper':show(old),
                    'joint_two_wall_radial_center_upper':show(up(total+old))})
    outer=max(fq(r['outer_radial_background_center_upper']) for r in res)
    joint=max(fq(r['joint_two_wall_radial_center_upper']) for r in res)
    lt('all_259_outer_radial_center_channel',outer,F('0.045'))
    lt('all_259_joint_radial_background_quarter',joint,F(1,4))
    # Whole high-block perturbation from replacing both radial backgrounds ONLY.
    piL,piH=helper.pi_interval();bm,bo=ab['wall_bounds']['inner'],ab['wall_bounds']['outer']
    cm=up(1/sl(piL*(1-A**-2)));co=up((aH/bL)/sl(piL*(1-(A*bL/aH)**-2)))
    Tm=up(cm*(hi(bm['reference_full_angular_norm'])+hi(bm['complete_normalized_real_trace_error'])+hi(bm['complete_normalized_imaginary_trace_bound'])))
    Tr=up(co*(hi(bo['reference_full_angular_norm'])+hi(bo['complete_normalized_real_trace_error'])))
    Ti=up(co*hi(bo['complete_normalized_imaginary_trace_bound']))
    PvH=up((Tr+(u/v+8*cc*cc/v)*Ti)/alow)
    dbm=fq(prev['density_jet']['complete_radial_correction_upper'])
    delta_inner=up(dbm/v*Tm*(1+8*cc)/8);delta_outer=up(contour_values[-1][2]*PvH)
    deltaD=max(delta_inner,delta_outer);Dinv=F('22.318');neumann=up(Dinv*deltaD);shadowD=up(Dinv/(1-neumann))
    lt('whole_high_block_radial_transfer_defect',neumann,F('0.00001'))
    lt('radial_shadow_complete_high_inverse',shadowD,F('22.319'))
    record={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':2,'version':'outer_radial_transfer_v001',
       'scope':'Only replacement of b_minus and b_plus by the SAME finite representation radial jets at the SAME true geometry/source/root; m,g,chi and moving terms remain true. Not full Schur/zero acceptance.',
       'arithmetic':'exact integer array combinations; outward 512-bit dyadic rational intervals; complete finite polynomials and kernel integrals; no PDE nodes',
       'input_sha256':hashes,'source_intervals':src,
       'fixed_constants':{k:show(x) for k,x in {'height':height,'W_complete_outer_disk':M_W,'radial_disk':disk,'g_A_norm':g_norm,'Hc_filled_lower':Hc_min,'true_m_upper':m_bound,'P_operator_bound':cp,'whole_outer_radial_composition_upper':radial_high,'phase_annulus_Lipschitz':phase_lip,'finite_v_radial_variation':radial_variation}.items()},
       'all_256_exact_reference_radial_ratios':radial_records,'all_259_exact_exterior_rows':rows,
       'contour_certificates':contour_records,'selected_continuous_coefficients':choices,'stationary_center_rows':res,
       'outer_radial_background_channel_upper':show(outer),'combined_radial_background_channel_upper':show(joint),
       'complete_high_block_transfer':{k:show(x) for k,x in {'inner_realness_block_change':delta_inner,'outer_phase_block_change':delta_outer,'complete_block_change_norm8':deltaD,'old_inverse_times_change':neumann,'radial_shadow_high_inverse_bound':shadowD}.items()},
       'strict_gates':gates,'all_gates_pass':True,
       'true_endpoint_replaced_by_midpoint':False,'current_physical_point_updated':False,
       'true_zero_order_residual_m_and_g_replaced':False,'new_outer_root_constructed':False,
       'full_eta_center':None,'full_eta_feedback':None,'physical_Schur_inverse':False,'new_F_zero':False,
       'all_c_fin_zero':False,'nonlinear_contraction':False,'original_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    out.mkdir(parents=True,exist_ok=True)
    (out/'outer_radial_certificate.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print('OUTER_RADIAL_CENTER',show(outer)['decimal_display']);print('COMBINED_RADIAL_CENTER',show(joint)['decimal_display'])
    print('RADIAL_SHADOW_HIGH_INVERSE',show(shadowD)['decimal_display'])
    print('RADIAL_DATA_CHANNEL_ONLY; FULL_SCHUR_RHS_NONLINEAR_AND_PLANE_WAVE_NOT_CERTIFIED')

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--inputs',type=Path,default=Path(__file__).resolve().parents[1]/'INPUT_FILES.json')
    a=ap.parse_args();run(a.web_root.resolve(),a.inputs.resolve(),a.out.resolve())
