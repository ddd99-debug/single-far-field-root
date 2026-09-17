#!/usr/bin/env python3
"""GOAL20B round08: exact rank-one root transport plus certified remainder.

No previous main, field fit, root-node calculation, inverse, RH, or publication.
Only inherited actual files, integer/Fraction arithmetic and outward dyadic
bounds are used. The rank-one column is DEFINED, NOT numerically evaluated.
Its norm majorant is not promoted to a physical error lower bound.
"""
from __future__ import annotations
import argparse,hashlib,importlib.util,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)
CID='WEB-B01-GOAL20B-20260916'; VERSION='root_transport_rankone_v001'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rat(o):return F(int(o['numerator']),int(o['denominator']))
def imp(n,p):
    spec=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(spec);sys.modules[n]=m;spec.loader.exec_module(m);return m

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',required=True,type=Path);ap.add_argument('--out',required=True,type=Path);args=ap.parse_args()
    base=Path(__file__).resolve().parents[1];out=args.out.resolve()
    if out.exists() and any(out.iterdir()):raise ValueError('output directory must be empty')
    out.mkdir(parents=True,exist_ok=True);web=args.web_root.resolve();paths={};hashes={}
    spec=json.loads((base/'INPUT_FILES.json').read_text())
    for rec in spec['files']:
        p=web/rec['web_relative_path']
        if not p.is_file() or p.stat().st_size!=rec['bytes'] or sha(p)!=rec['sha256']:raise ValueError('input changed/missing '+rec['web_relative_path'])
        paths[rec['alias']]=p;hashes[rec['web_relative_path']]=rec['sha256']
    hp=imp('r08_inherited_scalar_primitives_only',paths['helper']);dy=imp('r08_inherited_interval_primitives_only',paths['dyadic'])
    up,down,sqrthi,show,R=hp.up,hp.down,hp.sqrthi,hp.show,dy.R
    dat={k:json.loads(paths[k].read_text()) for k in ['b2','b3','b4','b5','b6','b6quad','b7','finite']}
    b2,b3,b4,b5,b6,b6q,b7=[dat[k] for k in ['b2','b3','b4','b5','b6','b6quad','b7']]
    src=b5['source_intervals'];bindings=[]
    def bind(name,test):
        if not test:raise ValueError('binding '+name)
        bindings.append(name)
    for key in ['b2','b3','b4','b7']:bind('same_actual_source_'+key,dat[key]['source_intervals']==src)
    for a,n in [('X','schur_X.txt'),('xf','schur_xf.txt')]:bind('finite_'+a,sha(paths[a])==dat['finite']['input_sha256'][n])
    for n in ['schur_inverse.txt','schur_X.txt','schur_Y.txt']:bind('continuous_row_identity_'+n,dat['finite']['input_sha256'][n] in b2['input_sha256'].values())
    for old,new in [('b2','b7'),('b3','b4'),('b4','b5'),('b5','b6'),('b5','b7')]:bind(old+'_in_'+new,sha(paths[old]) in dat[new]['input_sha256'].values())
    bind('old192_in_b5',sha(paths['source192']) in b5['input_sha256'].values())
    bind('old192_in_b7',sha(paths['source192']) in b7['input_sha256'].values())
    bind('old192_in_b6',sha(paths['source192']) in b6['input_sha256'].values())
    bind('same_comparison_source_as_b7',b7['source_centre']==b5['exact_projected_background_root']['source_centre'])
    bind('b5_root_is_constructed',b5['exact_projected_background_root']['exact_projected_root_constructed'] is True)
    def val(o):
        if 'binary_scale'in o:return dy.from_record(o)
        if 'lower'in o:return R(rat(o['lower']),rat(o['upper']))
        return R(rat(o))
    a,b,alpha,beta,us,vs=[val(src[k]) for k in ['a','b','alpha','beta','u','v']]
    al,ah,bl,bh=a.lower(),a.upper(),b.lower(),b.upper();amin,amax=(-alpha).lower(),(-alpha).upper();be=beta.upper();v=F(1,10)
    bind('original_v_is_one_tenth',vs.lower()<=v<=vs.upper())
    centre=b5['exact_projected_background_root']['source_centre'];ug=rat(centre['u']);zgR=rat(centre['z_real']);zgI=rat(centre['z_imag'])
    U=max(abs(ug),us.upperabs());c2=ug*ug+v*v;uc=F('1.545345');AA=F('1.0003');HH=F('9.92');CP=up((1+U/v)/amin)
    du=rat(b5['source_gap']['du']);dz=rat(b5['source_gap']['dx'])+rat(b5['source_gap']['dy'])
    Z=sqrthi(val(src['z_real']).upperabs()**2+val(src['z_imag']).upperabs()**2);Zg=sqrthi(zgR**2+zgI**2)
    B0=rat(b3['reference_contour_B']);BI=R(AA)*b/a;h0=rat(b2['fixed_constants']['height']);gap_global=rat(b5['exact_projected_background_root']['radius_about_true_root']);height=up(h0+gap_global);rlo=down(bl-height)
    q_point=rat(b6['global_bounds']['point_radial_derivative_defect']);den_lower=F('.99967')
    gates=[]
    def lt(name,x,y):
        ok=F(x)<F(y);gates.append(dict(name=name,lhs=show(x),rhs=show(y),passed=ok))
        if not ok:raise ArithmeticError(name)
    lt('joint_root_radial_tube',height,F('3e-10'));lt('inherited_point_denominator',q_point,1-den_lower)
    lt('reference_circle_scalar_identity',max(abs(B0-BI.lower()),abs(B0-BI.upper())),F('1e-23'))
    lt('fixed_reference_circle_inside_true_A992',B0,HH);lt('minimum_fixed_circle_outside_unit',1,B0/5)
    lt('amplitude_source_coordinate_unchanged',0,amin)
    # Entire h_t is in the inherited A_H ball. These estimates cover all phase curves, not samples.
    ball=F('1e-10');cw=F('.001');wmin=down(BI.lower()/5*(1-ball));wmax=up(BI.upper()*(1+ball))
    phaseL=up(wmax*height/(cw*bl*(1-ball)))
    lt('phase_ball_self_map',height/bl,ball);lt('all_phase_branches_contract',phaseL,F('.001'))
    lt('all_w_Cauchy_disks_inside_original_domain',wmax+cw,HH);lt('all_phase_curves_above_unit',1,wmin-cw)
    hmu=up(2*height/(cw*(1-wmin**-2)));Smax=up((wmax+1/wmin)/2)
    lt('whole_path_transport_denominator',Smax*hmu,rlo)
    def expup(x):
        x=F(x);k=0
        if x<0:raise ValueError('positive exponential argument required')
        while x>1:x/=2;k+=1
        t=hp.exphi(x)
        for _ in range(k):t=up(t*t)
        return t
    def sm(xs):
        y=F(0)
        for x in xs:y=up(y+x)
        return y
    def cm(z):return sqrthi(z[0]**2+z[1]**2)
    text=paths['source192'].read_text().split();nr,nc=map(int,text[:2]);tokens=[F(x) for x in text[2:]]
    if (nr,nc)!=(192,3) or len(tokens)!=1152:raise ValueError('old192 shape')
    sc=[[(tokens[6*n+2*j],tokens[6*n+2*j+1]) for j in range(3)] for n in range(192)]
    coeff=[(z[0][0]+ug*z[1][0]-v*z[1][1]+zgR*z[2][0]-zgI*z[2][1],z[0][1]+ug*z[1][1]+v*z[1][0]+zgR*z[2][1]+zgI*z[2][0]) for z in sc]
    coR=[abs(z[0]) for z in coeff];coI=[abs(z[1]) for z in coeff];coM=[cm(z) for z in coeff];scM=[[cm(z) for z in row] for row in sc]
    X=hp.readmat(paths['X']);xf=hp.readmat(paths['xf']);weights=[8]*128+[1]*128+[10**6,100,10]
    if (X.m,X.n,xf.m,xf.n)!=(256,259,256,1):raise ValueError('trial layout')
    xs=[F(1)]*128+[F(sum(weights[j]*abs(X.a[128+n][j]) for j in range(259)),X.den) for n in range(128)]
    ys=[F(8)]*128+[F(sum(weights[j]*abs(X.a[n][j]) for j in range(259)),X.den) for n in range(128)]
    xsf=[F(0)]*128+[F(abs(xf.a[128+n][0]),xf.den) for n in range(128)]
    ysf=[F(0)]*128+[F(abs(xf.a[n][0]),xf.den) for n in range(128)]
    pp=[[rat(z) for z in row['coefficients']] for row in b2['all_259_exact_exterior_rows']]
    if len(pp)!=259 or any(len(row)!=258 for row in pp):raise ValueError('all continuous tests required')
    qr=[val(z['v_b_over_v_a_real']).upperabs() for z in b2['all_256_exact_reference_radial_ratios']]
    qi=[val(z['v_b_over_v_a_imag']).upperabs() for z in b2['all_256_exact_reference_radial_ratios']]
    qm=[up(x+y) for x,y in zip(qr,qi)];ea=expup(ah);dv=up(2*expup(bh+2*height)*height);dvp=up(4*expup(bh+2*height)*height)
    delta_value=rat(b4['outer_A992_value_upper']);circles=[]
    # Paths are exact h_t=(1-t)h_star+t h_g, not a new physical continuation path.
    for old in b3['complete_trace_kernel_contours']:
        rho=rat(old['radius']);s=B0*rho;xm=up((s+1/s)/2);Sm=xm
        lt('W_kernel_covers_fixed_w_lower_'+str(rho),rat(old['w_lower']),s)
        lt('W_kernel_covers_fixed_w_upper_'+str(rho),s,rat(old['w_upper']))
        P3=up(F(5,16)*(s**3+s**-3)+F(3,16)*(s+s**-1));Pd=up((15*xm*xm+3)/2)
        H=up(amax*v+be*v*abs(uc-ug)*P3);Hp=up(be*v*abs(uc-ug)*Pd);Hd=up(be*v*P3);Hdp=up(be*v*Pd)
        ar=[];ai=[];ar1=[];ai1=[];ar2=[];ai2=[];arM=[];aiM=[];ar1M=[];ai1M=[];modes=[]
        for n in range(256):
            pref=(R(F(2*n+1,2)).sqrt()*(a/R(rlo))*(a*s/(R(AA)*rlo))**n).upper()
            vr=up(pref*(qr[n]+dv));vi=up(pref*(qi[n]+dv));der=up((F(1) if n==0 else bh*ea*qm[n-1]/(2*n-1))+dvp)
            rr=up(pref*der+(n+1)*vr/rlo);ri=up(pref*der+(n+1)*vi/rlo)
            sr=up(2*rr/rlo+(1+F(n*(n+1))/rlo**2)*vr);si=up(2*ri/rlo+(1+F(n*(n+1))/rlo**2)*vi)
            an=F(n*(n+1),2);mr=up(an*vr);mi=up(an*vi);rrm=up(an*rr);rim=up(an*ri)
            for lst,x in [(ar,vr),(ai,vi),(ar1,rr),(ai1,ri),(ar2,sr),(ai2,si),(arM,mr),(aiM,mi),(ar1M,rrm),(ai1M,rim)]:lst.append(x)
            modes.append(dict(mode=n,real_value=show(vr),imag_value=show(vi),real_r=show(rr),imag_r=show(ri),real_rr=show(sr),imag_rr=show(si),real_mu=show(mr),imag_mu=show(mi),real_rmu=show(rrm),imag_rmu=show(rim)))
        plane=expup((bh+height)*(s-1/s)/2+height*xm);plr=up(xm*plane);plrr=up(xm*xm*plane);plm=up((bh+height)*plane);plrm=up((1+(bh+height)*xm)*plane)
        def rest_im(rr,ii,p):return up(sm(coR[n]*ii[n]+coI[n]*rr[n] for n in range(192))+Zg*p)
        def rest_mod(rr,ii,p):return up(sm(coM[n]*(rr[n]+ii[n]) for n in range(192))+Zg*p)
        RI=rest_im(ar,ai,plane);RIR=rest_im(ar1,ai1,plr);RIRR=rest_im(ar2,ai2,plrr);RIM=rest_im(arM,aiM,plm);RIRM=rest_im(ar1M,ai1M,plrm)
        RA1=rest_mod(ar1,ai1,plr);RA2=rest_mod(ar2,ai2,plrr)
        denaux=down(1-2*height/rlo-height**2*(1+12/rlo**2));den0=down(1-2*height/rlo-height**2)
        lt('complete_radial_ODE_'+str(rho),0,denaux);Jaux=up(1/denaux);f3v=up(Jaux*height);f3rr=up((2/rlo+height*(1+12/rlo**2))*Jaux)
        M=up(be*f3v*P3+RI/v);Mr=up(be*Jaux*P3+RIR/v);Mmu=up(be*f3v*Pd+RIM/v);Mrmu=up(be*Jaux*Pd+RIRM/v)
        dr=up((2/rlo+height)*Jaux+CP*RA2)
        wprime=up(6*Jaux*height**2/(rlo**2*den0));w2=up((2/rlo+height)*wprime+12*f3v/rlo**2)
        qb=up(be*P3*wprime+RIR/v+be*P3*CP*RA1);qbr=up(be*P3*w2+RIRR/v+be*P3*CP*RA2)
        cc=up(H*(be*P3+qb/den_lower));ccr=up(H*(qbr/den_lower+qb*dr/den_lower**2))
        ee=up((Hp*M+H*Mmu)/den_lower);eer=up((Hp*Mr+H*Mrmu)/den_lower+(Hp*M+H*Mmu)*dr/den_lower**2)
        def trial(rr,ii,p,x,y,with_source):
            ll=sm(x[n]*ii[n]/v+y[n]*(rr[n]+abs(ug)*ii[n]/v) for n in range(256))
            pp0=sm((x[n]*(rr[n]+abs(ug)*ii[n]/v)+y[n]*c2*ii[n]/v)/amin for n in range(256))
            if with_source:ll=up(ll+F(110,10**17)*p/v);pp0=up(pp0+F(110,10**17)*CP*p)
            return ll,pp0
        def kernel_sums(x,y,with_source):
            wu=F(10**6) if with_source else F(0)
            LL,PP=trial(ar,ai,plane,x,y,with_source);LLr,PPr=trial(ar1,ai1,plr,x,y,with_source);LLm,_=trial(arM,aiM,plm,x,y,with_source)
            # For dotu, p-m/alpha cancels the entire real auxiliary phi3 P3.
            JJ=up(PP+wu*RI/(amin*v));JJr=up(PPr+wu*RIR/(amin*v))
            v0r_full=up(H*LLr+wu*Hd*Mr)
            # Exact extracted rank-one density: -beta^2 v P3^2 dotu.
            v0r_remainder=up(H*LLr+wu*Hd*(be*f3rr*height*P3+RIR/v))
            v0mu=up(Hp*LL+H*LLm+wu*(Hdp*M+Hd*Mmu))
            other=up(ccr*JJ+cc*JJr+Sm/rlo*(v0mu+eer*JJ+ee*JJr))
            # |m-1|<=m for m>=1; no additional fictitious zero row.
            k0=up(v0r_remainder+other);k1=up(cc*JJ/rlo+Sm*ee*JJ/rlo**2)
            kfull0=up(v0r_full+other)
            return dict(trial_I=LL,trial_Ir=LLr,trial_Imu=LLm,trial_J=JJ,trial_Jr=JJr,kernel_remainder_constant=k0,kernel_linear_frequency=k1,kernel_unsplit_constant=kfull0)
        ks=kernel_sums(xs,ys,True);kf=kernel_sums(xsf,ysf,False)
        def source_im(j):return sm(abs(sc[n][j][0])*ai[n]+abs(sc[n][j][1])*ar[n] for n in range(192))
        plane_response=up(sm(scM[n][2]*(ar[n]+ai[n]) for n in range(192))+plane)
        source_defect=up(du/(amin*v)*(source_im(0)+(U+abs(ug))*source_im(1)+Z*plane_response)+CP*dz*plane_response)
        W0=rat(old['complete_W_value_upper']);root_residual=up(CP*(W0+delta_value)+source_defect)
        gap=min(gap_global,up(root_residual/den_lower))
        gamma=up((AA/al)*(bh+height)/s);powers=[(R(gamma)**m).upper() for m in range(1,259)]
        gkernel=up(H*Mr+Sm/rlo*(Hp*M+H*Mmu))
        rem=[up(gap*powers[m-1]*(ks['kernel_remainder_constant']+m*ks['kernel_linear_frequency'])) for m in range(1,259)]
        full=[up(gap*powers[m-1]*(ks['kernel_unsplit_constant']+m*ks['kernel_linear_frequency'])) for m in range(1,259)]
        rank=[up(10**6*be**2*v*P3**2*gap*powers[m-1]) for m in range(1,259)]
        rhs=[up(gap*powers[m-1]*(gkernel+kf['kernel_remainder_constant']+m*kf['kernel_linear_frequency'])) for m in range(1,259)]
        item={k:show(x) for k,x in dict(radius=rho,fixed_w_radius=s,root_gap_upper=gap,root_projected_defect_bound=root_residual,whole_W_value_bound=W0,Delta_value_bound=delta_value,source_projection_defect=source_defect,radial_denominator_lower=den_lower,radial_denominator_derivative=dr,background_m=M,background_m_r=Mr,background_m_mu=Mmu,background_m_rmu=Mrmu,Qb=qb,Qb_r=qbr,coefficient_c=cc,coefficient_c_r=ccr,coefficient_e=ee,coefficient_e_r=eer,auxiliary_f3prime_minus_one=up(f3rr*height),geometric_power_base=gamma,phase_rhs_kernel=gkernel,full_plane_value=plane).items()}
        item['all256_modes']=modes;item['weighted_all259_trial_kernel']={k:show(x) for k,x in ks.items()};item['fixed_xf_trial_kernel']={k:show(x) for k,x in kf.items()}
        item['all258_continuous_remainder_bounds']=[show(x) for x in rem];item['all258_unsplit_bounds']=[show(x) for x in full];item['all258_rankone_coefficient_bounds']=[show(x) for x in rank];item['all258_stationary_rhs_bounds']=[show(x) for x in rhs]
        circles.append(item);print('ROOT_CIRCLE',rho,'GAP',show(gap)['decimal_display'],'REMAINDER_KERNEL',show(ks['kernel_remainder_constant'])['decimal_display'],flush=True)
    def select(key):
        ans=[]
        for m in range(258):
            vs0=[rat(x[key][m]) for x in circles];j=min(range(len(vs0)),key=vs0.__getitem__);ans.append(dict(frequency=m+1,contour_index=j,upper=show(vs0[j])))
        return ans
    selections={k:select(key) for k,key in [('remainder','all258_continuous_remainder_bounds'),('unsplit','all258_unsplit_bounds'),('rankone','all258_rankone_coefficient_bounds'),('rhs','all258_stationary_rhs_bounds')]}
    def rownorm(i,kind):return sm(abs(pp[i][m])*rat(selections[kind][m]['upper']) for m in range(258))
    evalupper=rat(b6q['root_and_table_and_quadrature_channel_upper']);rows=[]
    for i in range(259):
        rr=rownorm(i,'remainder');un=rownorm(i,'unsplit');nu=rownorm(i,'rankone');rhs=rownorm(i,'rhs');old=rat(b7['all259_rows'][i]['combined_centre_channels_upper'])
        rows.append(dict(row=i,root_transfer_remainder=show(rr),rankone_column_absolute_bound=show(nu),unsplit_root_transfer_majorant=show(un),old_known_centre=show(old),rankone_adjusted_connected_centre_to_Bg=show(up(old+rr)),rankone_adjusted_known_centre_to_exact_outer_table=show(up(old+rr+evalupper)),stationary_rhs_root_transfer=show(rhs)))
    remainder=max(rat(r['root_transfer_remainder']) for r in rows);connected=max(rat(r['rankone_adjusted_known_centre_to_exact_outer_table']) for r in rows);rhsmax=max(rat(r['stationary_rhs_root_transfer']) for r in rows);unsplit=max(rat(r['unsplit_root_transfer_majorant']) for r in rows)
    lt('whole_root_remainder_reserved_0_12',remainder,F('.12'));lt('rankone_adjusted_connected_known_channels_0_36',connected,F('.36'))
    # Budget statuses are not claims about actual operator lower bounds.
    budget=F('.5');alloc=unsplit<budget;nu_u=rat(rows[256]['rankone_column_absolute_bound'])
    data=dict(campaign_id=CID,campaign_round=8,version=VERSION,arithmetic='exact fractions and512-bit outward dyadic bounds',scope='ENTIRE SAME-SOURCE ROOT TRANSFER = EXACT ORIGINAL_DOTU_RANK_ONE + ALL259_ROW CERTIFIED REMAINDER; NO FULL SCHUR OR ZERO ACCEPTANCE',input_sha256=hashes,binding_checks=bindings,source_intervals=src,source_centre=centre,global_root_difference_A992=show(gap_global),whole_interpolating_height=show(height),inherited_point_radial_derivative_defect=show(q_point),whole_path_denominator_lower=show(den_lower),fixed_w_reference=show(B0),whole_path_phase_lipschitz=show(phaseL),all_circles=circles,selected_continuous_coefficients=selections,all259_preconditioned_rows=rows,root_transfer_remainder_upper=show(remainder),rankone_adjusted_connected_known_centre_upper=show(connected),stationary_rhs_root_transfer_upper=show(rhsmax),unsplit_root_transfer_majorant=show(unsplit),unsplit_trial_allocation=show(budget),unsplit_trial_allocation_met=alloc,rankone_original_source_column=256,rankone_column_continuous_values_computed=False,rankone_diagonal_interval={'lower':show(-nu_u),'upper':show(nu_u)},one_minus_rankone_diagonal_certified_nonzero=nu_u<1,rankone_dropped=False,exact_rankone_identity='nu_i=-10^6 beta^2 v sum_m p_i,m K^m/(m+1) [w^m]{P3(x(w))^2 (R_g(x(w))^(m+1)-R_star(x(w))^(m+1))}',rankone_adjusted_sign='|| Rhat_scaled(S_phys-S_table)_scaled + nu e_256^T || bounded only for the connected channels named in RESULT; other array and feedback errors are not included',strict_gates=gates,all_required_gates_pass=all(x['passed'] for x in gates),whole_root_transfer_small_perturbation_accepted=False,full_stationary_centre_to_machine_array=False,full_feedback_certified=False,physical_Schur_inverse=False,nonlinear_closure=False,new_F_zero=False,all_c_fin_zero=False,current_physical_endpoint_updated=False,rankone_is_new_incident_control=False,source_or_root_nodes_refitted=False,infinite_input_sampling_used=False,independent_audit='NOT_RUN',local_RH_action='NONE',publish_status='PUBLISH_PENDING')
    (out/'root_transport_certificate.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('ROOT_TRANSFER_REMAINDER',show(remainder)['decimal_display']);print('RANKONE_ADJUSTED_CONNECTED_KNOWN_CENTRE',show(connected)['decimal_display']);print('STATIONARY_RHS_ROOT_TRANSFER',show(rhsmax)['decimal_display']);print('UNSPLIT_MAJORANT_NOT_ERROR_LOWER_BOUND',show(unsplit)['decimal_display']);print('UNSPLIT_TRIAL_ALLOCATION_MET',alloc);print('RANKONE_DIAGONAL_UNIT_TEST',nu_u<1);print('STRICT_GATES',len(gates));print('EXACT_RANKONE_RETAINED; FULL_SCHUR_AND_PLANE_WAVE_NOT_CERTIFIED')
if __name__=='__main__':main()
