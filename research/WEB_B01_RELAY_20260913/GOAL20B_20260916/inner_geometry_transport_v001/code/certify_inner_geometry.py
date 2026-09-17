#!/usr/bin/env python3
"""GOAL20B round05. Complete finite-trial inner geometry/source transfer.

No PDE fit, historical root search, matrix inversion, publication, or RH action.
The new exact projected-background root is defined by a certified contraction;
no array of its root values is generated or represented as an exact physical zero.
All accepted numerical operations are rational with outward dyadic rounding.
"""
from __future__ import annotations
import argparse, hashlib, importlib.util, json, sys
from fractions import Fraction as F
from pathlib import Path
sys.set_int_max_str_digits(0)
VERSION='inner_geometry_transport_v001'

def sha(p:Path)->str:return hashlib.sha256(p.read_bytes()).hexdigest()
def unpack(o):
    if 'numerator' in o:return F(int(o['numerator']),int(o['denominator']))
    raise ValueError('expected exact fraction, not a decimal display')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();web=args.web_root.resolve();out=args.out.resolve()
    if out.exists() and any(out.iterdir()):raise ValueError('output directory must be empty')
    out.mkdir(parents=True,exist_ok=True)
    base=Path(__file__).resolve().parents[1]
    spec=json.loads((base/'INPUT_FILES.json').read_text())
    paths={};hashes={}
    for row in spec['files']:
        p=web/row['web_relative_path']
        if not p.is_file() or p.stat().st_size!=row['bytes'] or sha(p)!=row['sha256']:
            raise ValueError('missing or changed input: '+row['web_relative_path'])
        paths[row['alias']]=p;hashes[row['web_relative_path']]=sha(p)
    sp=importlib.util.spec_from_file_location('round01_scalar_primitives',paths['helper'])
    helper=importlib.util.module_from_spec(sp);sys.modules[sp.name]=helper;sp.loader.exec_module(helper)
    up,down,sqrtup,sqrtlo=helper.up,helper.down,helper.sqrthi,helper.sqrtlo
    show,iv,hi,lo=helper.show,helper.interval,helper.hi,helper.lo
    def expup(x):
        x=F(x)
        if x<0:raise ValueError('positive exponential bound required')
        k=0
        while x>1:x/=2;k+=1
        v=helper.exphi(x)
        for _ in range(k):v=up(v*v)
        return v
    def usum(xs):
        v=F(0)
        for x in xs:v=up(v+x)
        return v
    def jread(alias):return json.loads(paths[alias].read_text())
    same,b1,b4,gap,phase,ep,finite=[jread(a) for a in ['same','b1raw','b4raw','gap','phase','endpoint','finite']]
    bind={
        'gap_to_generator':sha(paths['generator'])==gap['input_sha256']['inputs/generator_input.txt'],
        'gap_to_same_field':sha(paths['same'])==gap['input_sha256']['inputs/same_phase_certificate_original.json'],
        'phase_to_gap':sha(paths['gap'])==phase['input_sha256']['inputs/input_gap_certificate.json'],
        'phase_to_generator':sha(paths['generator'])==phase['input_sha256']['inputs/generator_input.txt'],
        'same_to_endpoint':sha(paths['endpoint'])==same['input_sha256']['inputs/true_endpoint_original.json'],
        'finite_to_X':sha(paths['X'])==finite['input_sha256']['schur_X.txt'],
        'finite_to_xf':sha(paths['xf'])==finite['input_sha256']['schur_xf.txt'],
        'same_source_as_round04':same['source']==b4['source_intervals'],
        'round04_to_same':sha(paths['same']) in b4['input_sha256'].values(),
        'round04_to_old192':sha(paths['source192']) in b4['input_sha256'].values(),
    }
    if not all(bind.values()):raise ValueError('binding failure '+repr(bind))
    src=same['source'];al,ah=iv(src['a']);bl,bh=iv(src['b']);alpha_lo,alpha_hi=iv(src['alpha'])
    if not alpha_hi<0:raise ValueError('alpha sign')
    alpha_min=-alpha_hi;alpha_max=-alpha_lo;beta=hi(src['beta']);v=F(1,10);A=F('1.0003');H=F('9.92')
    gen=[F(x) for x in paths['generator'].read_text().split()]
    if len(gen)!=519:raise ValueError('generator input is not the original 7+512 layout')
    ug,xg,yg=gen[4:7];ul,uh=iv(src['u']);xl,xh=iv(src['z_real']);yl,yh=iv(src['z_imag'])
    uL,uH=min(ul,ug),max(uh,ug);xL,xH=min(xl,xg),max(xh,xg);yL,yH=min(yl,yg),max(yh,yg)
    um=(uL+uH)/2;ur=(uH-uL)/2;xm=(xL+xH)/2;xr=(xH-xL)/2;ym=(yL+yH)/2;yr=(yH-yL)/2
    Umax=max(abs(uL),abs(uH));Cmax=sqrtup(Umax*Umax+v*v)
    Zmax=sqrtup(max(abs(xL),abs(xH))**2+max(abs(yL),abs(yH))**2)
    du=max(abs(ul-ug),abs(uh-ug));dx=max(abs(xl-xg),abs(xh-xg));dy=max(abs(yl-yg),abs(yh-yg));dz=dx+dy
    inherited_gaps=[hi(x) for x in gap['source_du_dx_dy_discrepancy_upper']]
    # Recompute this source discrepancy from the actual interval and exact decimal centre.
    # The inherited older source-gap record used its own rounded expression; do not assume numerical identity.
    source_gap_comparison=[{'recomputed':show(a),'old_gap_record':show(b),'signed_difference':show(a-b)} for a,b in zip([du,dx,dy],inherited_gaps)]
    eps0,eps1,eps2=[hi(o) for o in gap['value_first_second_weighted_sum_upper']]
    d0=hi(same['normal_correction']['d0']);d=up(d0+eps0);Rlo=down(al-d);Rhi=up(ah+d)
    cp=up((1+Umax/v)/alpha_min)
    # Centre geometry has same exact a; old rounded a/alpha/beta remain a separate array-evaluation channel.
    circle_radius=F(1,20000);wlo=A-circle_radius;whi=A+circle_radius;si=F('1.0006')
    phase_L=up((A/al)*(ah*hi(phase['epsilon_true_D_s'])+eps1)/wlo)
    phase_image=up(A/al*d)
    dr=up(eps0/(1-phase_L));dw=up(A/al*dr);dmu=up((1+wlo**-2)*dw/2)
    gates=[]
    def lt(name,x,y):
        ok=F(x)<F(y);gates.append({'name':name,'lhs':show(x),'rhs':show(y),'passed':ok})
        if not ok:raise ArithmeticError(name)
    lt('original_w_circle_above_one',1,wlo);lt('circle_in_endpoint_gap_ellipse',whi,F('1.001'))
    lt('circle_in_background_data_ellipse',whi,si);lt('centre_phase_map_self_mapping',phase_image,circle_radius)
    lt('both_phase_maps_contractive',phase_L,F('0.001'));lt('positive_inner_radius',0,Rlo)
    # Entire old 192x3 coefficients, not a generated replacement.
    tok=paths['source192'].read_text().split();m,n=map(int,tok[:2])
    if (m,n)!=(192,3) or len(tok)!=2+2*m*n:raise ValueError('complex192 format')
    raw=[F(x) for x in tok[2:]];sc=[[(raw[2*(i*n+j)],raw[2*(i*n+j)+1]) for j in range(n)] for i in range(m)]
    def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def cabs(a):return sqrtup(a[0]*a[0]+a[1]*a[1])
    mags=[[cabs(q) for q in row] for row in sc]
    bcoef=[]
    for row in sc:
        cb=cmul((um,v),row[1]);cz=cmul((xm,ym),row[2])
        mid=(row[0][0]+cb[0]+cz[0],row[0][1]+cb[1]+cz[1])
        bcoef.append(up(cabs(mid)+ur*cabs(row[1])+(xr+yr)*cabs(row[2])))
    X=helper.readmat(paths['X']);xf=helper.readmat(paths['xf'])
    if (X.m,X.n)!=(256,259) or (xf.m,xf.n)!=(256,1):raise ValueError('trial layout')
    weights=[F(8)]*128+[F(1)]*128+[F(10**6),F(100),F(10)]
    trials=[]
    for j in range(259):
        xx=[F(0)]*256;yy=xx.copy()
        if j<128:yy[j]=F(1)
        elif j<256:xx[j-128]=F(1)
        for h in range(128):yy[h+128]=-F(X.a[h][j],X.den);xx[h+128]=-F(X.a[h+128][j],X.den)
        trials.append((xx,yy))
    xx=[F(0)]*256;yy=xx.copy()
    for h in range(128):yy[h+128]=F(xf.a[h][0],xf.den);xx[h+128]=F(xf.a[h+128][0],xf.den)
    trials.append((xx,yy))
    coeff=[];ymag=[]
    for xx,yy in trials:
        coeff.append([up(sqrtup((x+um*y)**2+(v*y)**2)+ur*abs(y)) for x,y in zip(xx,yy)])
        ymag.append([abs(t) for t in yy])
    expa=expup(ah);expin=expup(ah+2*d)
    vv0=up(1+expa*(expup(2*d)-1));vv1=up(2*expin);vv2=up(4*expin)
    def inner_domain(s,radial_gap,mu_gap):
        modes=[];Q0=[];Q1=[];Q2=[];Qmu=[];Qrm=[]
        for k in range(256):
            pref=up(A**(-k)*sqrtup(F(2*k+1,2))*(ah/Rlo)**(k+1)*s**k)
            b0=up(pref*vv0);b1=up(pref*(vv1+(k+1)/Rlo*vv0))
            b2=up(pref*(vv2+2*(k+1)/Rlo*vv1+(k+1)*(k+2)/Rlo**2*vv0))
            bm=up(b0*F(k*(k+1),2));brm=up(b1*F(k*(k+1),2))
            Q0.append(b0);Q1.append(b1);Q2.append(b2);Qmu.append(bm);Qrm.append(brm)
            modes.append({'mode':k,'value':show(b0),'radial':show(b1),'radial2':show(b2),'angular':show(bm),'radial_angular':show(brm)})
        Xmu=(s+1/s)/2;P=F(5,16)*(s**3+s**-3)+F(3,16)*(s+1/s);Pd=(15*Xmu**2+3)/2
        den0=down(1-2*d/Rlo-d*d);den3=down(1-2*d/Rlo-d*d*(1+12/Rlo**2))
        lt('auxiliary_l0_ODE_denominator_s'+str(s),0,den0);lt('auxiliary_l3_ODE_denominator_s'+str(s),0,den3)
        J0=up(1/(al*al)/den0);J3=up(1/(al*al)/den3)
        H0=up((2/Rlo+d)*J0);H3=up((2/Rlo+d*(1+12/Rlo**2))*J3)
        plane=expup(Rhi*Xmu)
        bg=up(J0+Cmax*J3*P+Zmax*Xmu*plane+usum(bcoef[k]*Q1[k] for k in range(192)))
        brr=up(H0+Cmax*H3*P+Zmax*Xmu**2*plane+usum(bcoef[k]*Q2[k] for k in range(192)))
        brm=up(Cmax*J3*Pd+Zmax*(1+Rhi*Xmu)*plane+usum(bcoef[k]*Qrm[k] for k in range(192)))
        bu=up(J3*P+usum(mags[k][1]*Q1[k] for k in range(192)))
        bz=up(Xmu*plane+usum(mags[k][2]*Q1[k] for k in range(192)))
        db=up(radial_gap*brr+mu_gap*brm+du*bu+dz*bz)
        cols=[]
        for j in range(260):
            vv=usum(coeff[j][k]*Q0[k] for k in range(256));vr=usum(coeff[j][k]*Q1[k] for k in range(256))
            vm=usum(coeff[j][k]*Qmu[k] for k in range(256));yv=usum(ymag[j][k]*Q0[k] for k in range(256))
            if j==256:vv=up(vv+d*J3*P);vr=up(vr+J3*P);vm=up(vm+d*J3*Pd)
            if j in (257,258):vv=up(vv+plane/F(10**17));vr=up(vr+Xmu*plane/F(10**17));vm=up(vm+Rhi*plane/F(10**17))
            dv=up(radial_gap*vr+mu_gap*vm+du*yv)
            ii=up((db*vv+bg*dv)/v)
            cols.append({'column':j,'is_xf':j==259,'V':vv,'Vr':vr,'Vmu':vm,'y_trace':yv,'delta_V':dv,'delta_inner_phase':ii})
        return {'s':s,'background_radial':bg,'background_rr':brr,'background_rmu':brm,'background_u':bu,'background_z':bz,'delta_b':db,'modes':modes,'columns':cols}
    phasevals=inner_domain(si,dr,dmu);realvals=inner_domain(F(1),eps0,F(0))
    phase_sum=usum(weights[j]*phasevals['columns'][j]['delta_inner_phase'] for j in range(259))
    den_actual=unpack(b4['filled_inner_192_Pu_radial_lower'])
    dd=up(cp*realvals['delta_b']+du/(alpha_min*v)*realvals['background_radial'])
    den_centre=down(den_actual-dd);lt('continuous_centre_amplitude_denominator',9,den_centre)
    ampcols=[]
    for col in realvals['columns']:
        dn=up(cp*col['delta_V']+du/(alpha_min*v)*col['V'])
        ampcols.append(up(73*(dn/den_actual+cp*col['V']*dd/(den_actual*den_centre))))
    amp_sum=usum(weights[j]*ampcols[j] for j in range(259));rows=[]
    for i in range(259):
        row=b1['preconditioned_inner_phase_rows'][i]
        P=unpack(row['inner_phase_l2_upper']);aa=unpack(row['amplitude_coefficient_abs'])
        pp=up(P*phase_sum);am=up(aa*amp_sum);new=up(pp+am)
        inherited=unpack(b4['all_259_center_and_rhs_rows'][i]['combined_background_and_representation_upper'])
        rhs=up(P*phasevals['columns'][259]['delta_inner_phase']+aa*ampcols[259])
        rows.append({'row':i,'phase_upper':show(pp),'physical_amplitude_upper':show(am),'new_inner_geometry_and_source_channel_upper':show(new),'previous_background_and_representation_upper':show(inherited),'combined_centre_channels_upper':show(up(new+inherited)),'new_stationary_rhs_channel_upper':show(rhs)})
    maxnew=max(unpack(q['new_inner_geometry_and_source_channel_upper']) for q in rows)
    maxall=max(unpack(q['combined_centre_channels_upper']) for q in rows);maxrhs=max(unpack(q['new_stationary_rhs_channel_upper']) for q in rows)
    lt('new_inner_geometry_and_source_channel',maxnew,F('0.003180'))
    lt('cumulative_nonduplicated_centre_channels',maxall,F('0.232'))
    # A different, EXACT projected root for the old finite background, at the source centre.
    # The real physical point and its true outer root are NOT changed by this construction.
    h0=hi(ep['endpoint_actual_root_norm']);Mw=hi(ep['endpoint_current_complete_Dirichlet_correction'])
    parentq=hi(ep['endpoint_actual_root_lipschitz']);disk=F(1,10000);root_radius=F('2e-12')
    de=up(h0+root_radius);outerlo=down(bl-de);expout=expup(bh+2*de)
    omodes=[];O0=[];O1=[];O2=[]
    for k in range(192):
        pre=up(A**(-k)*sqrtup(F(2*k+1,2))*(ah/outerlo)**(k+1)*H**k)
        j0=expout;j1=2*expout;j2=4*expout
        m0=up(pre*j0);m1=up(pre*(j1+(k+1)/outerlo*j0));m2=up(pre*(j2+2*(k+1)/outerlo*j1+(k+1)*(k+2)/outerlo**2*j0))
        O0.append(m0);O1.append(m1);O2.append(m2)
        omodes.append({'mode':k,'AH_value':show(m0),'AH_radial':show(m1),'AH_radial2':show(m2)})
    ellipse=F(10);lt('plane_Cauchy_ellipse_exceeds_AH_weight',H,ellipse)
    plane=up(expup(bh*(ellipse-1/ellipse)/2)*(1+2*H/(ellipse-H))*expup(de*H))
    source0=[usum(mags[k][j]*O0[k] for k in range(192)) for j in range(3)];source0[2]=up(source0[2]+plane)
    source1=[usum(mags[k][j]*O1[k] for k in range(192)) for j in range(3)];source1[2]=up(source1[2]+H*plane)
    def pgap(vals):return up(du*(cp*vals[1]+(vals[0]+Cmax*vals[1]+Zmax*vals[2])/(alpha_min*v))+cp*dz*vals[2])
    es0,es1=pgap(source0),pgap(source1)
    ode0=down(1-2*de/outerlo-de**2);ode3=down(1-2*de/outerlo-de**2*(1+12/outerlo**2))
    lt('outer_l0_ODE_denominator',0,ode0);lt('outer_l3_ODE_denominator',0,ode3)
    J0=up(alpha_max/ode0);J3=up(beta/ode3)
    H0=up((2/outerlo+de)*J0);H3=up((2/outerlo+de*(1+12/outerlo**2))*J3)
    P3AH=F(5,8)*H**3+F(3,8)*H
    brr=up(H0+Cmax*H3*P3AH+usum(bcoef[k]*O2[k] for k in range(192))+Zmax*H*H*plane)
    wval=up(Mw/(1-h0/disk));wr=up(Mw/(disk*(1-h0/disk)**2))
    deta=unpack(b4['outer_A992_value_upper']);detar=unpack(b4['outer_A992_radial_upper'])
    eta=up(cp*(wval+deta)+es0)
    rootq=up(parentq+cp*(wr+detar)+es1+root_radius*cp*brr)
    selfb=up(eta+rootq*root_radius)
    lt('projected_background_root_radius_in_radial_disk',de,disk)
    lt('projected_background_root_contraction',rootq,F('0.00005'))
    lt('projected_background_root_ball_self_mapping',selfb,root_radius)
    lt('projected_background_root_radius_positive',0,root_radius)
    # Displayed radius is a certified containing ball; equality of roots is NOT asserted.
    rootdata={'source_centre':{'u':show(ug),'z_real':show(xg),'z_imag':show(yg)},'H':show(H),'radius_about_true_root':show(root_radius),'finite_background_defined_by_old_exact_coefficients':True,'original_exact_a_b_alpha_beta_retained':True,'node_values_numerically_evaluated':False,'plane_Cauchy_majorant':show(plane),'old192_all_mode_bounds':omodes,'source_remainder_value_bounds':[show(x) for x in source0],'source_remainder_radial_bounds':[show(x) for x in source1],'source_projection_shift_value':show(es0),'source_projection_shift_radial':show(es1),'background_radial2_AH':show(brr),'complete_W_value_AH':show(wval),'complete_W_radial_AH':show(wr),'eta':show(eta),'q':show(rootq),'eta_plus_q_r':show(selfb),'iteration_increment_bound': '||h_(j+1)-h_j|| <= eta*q^j; ||h_infty-h_j|| <= eta*q^j/(1-q)', 'exact_projected_root_constructed':True,'full_complex_zero_claimed':False,'old_stored_nodes_certified_as_this_root':False}
    def pdump(vals):
        return {k:([({kk:(show(vv) if isinstance(vv,F) else vv) for kk,vv in row.items()}) for row in val] if k=='columns' else val if k=='modes' else show(val)) for k,val in vals.items()}
    for i,col in enumerate(realvals['columns']):col['physical_amplitude_difference']=ampcols[i]
    result={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':5,'version':VERSION,'arithmetic':'exact Fractions with 512-bit directed dyadic rounding; no floating acceptance','scope':'INNER GEOMETRY/SOURCE TRANSFER AND EXACT FINITE-BACKGROUND PROJECTED ROOT ONLY; NOT FULL PHYSICAL SCHUR','input_sha256':hashes,'binding_checks':bind,'source_intervals':src,'source_hull':{'u':[show(uL),show(uH)],'z_real':[show(xL),show(xH)],'z_imag':[show(yL),show(yH)]},'source_gap':{'du':show(du),'dx':show(dx),'dy':show(dy)},'source_gap_old_record_comparison':source_gap_comparison,'inner_phase_transfer':{'epsilon0':show(eps0),'epsilon1':show(eps1),'epsilon2':show(eps2),'d_full':show(d),'L':show(phase_L),'map_image':show(phase_image),'phase_radial_difference':show(dr),'w_difference':show(dw),'mu_difference':show(dmu),'unchanged_phase_level_A':show(A)},'all_192_background_coefficient_moduli':[show(z) for z in bcoef],'phase_domain':pdump(phasevals),'real_amplitude_domain':pdump(realvals),'weighted_phase_difference_sum':show(phase_sum),'weighted_physical_amplitude_difference_sum':show(amp_sum),'actual_inner_denominator_lower':show(den_actual),'source_centre_inner_denominator_lower':show(den_centre),'denominator_difference_upper':show(dd),'all_259_centre_and_rhs_rows':rows,'new_inner_geometry_source_centre_upper':show(maxnew),'combined_centre_channels_upper':show(maxall),'new_stationary_rhs_channel_upper':show(maxrhs),'exact_projected_background_root':rootdata,'strict_gates':gates,'all_listed_gates_pass':all(g['passed'] for g in gates),'actual_physical_point_updated':False,'old192_coefficients_refitted':False,'old_saved_nodes_recomputed':False,'continuous_array_error_certified':False,'outer_root_transfer_into_schur_certified':False,'full_feedback_certified':False,'full_physical_schur_inverse':False,'new_F_zero':False,'all_c_fin_zero':False,'nonlinear_physical_closure':False,'original_terminal':'UNRESOLVED','prior_rhs_allocation_1e_minus9':'STILL_NOT_MET_BY_PREVIOUS_BOUND','independent_audit':'NOT_RUN','local_RH_action':'NONE','publish_status':'PUBLISH_PENDING'}
    (out/'inner_geometry_certificate.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    for label,val in [('INNER_GEOMETRY_SOURCE_CENTRE',maxnew),('COMBINED_CENTRE_CHANNELS',maxall),('NEW_STATIONARY_RHS_CHANNEL',maxrhs),('BACKGROUND_ROOT_ETA',eta),('BACKGROUND_ROOT_Q',rootq),('BACKGROUND_ROOT_SELF_IMAGE',selfb)]:print(label,show(val)['decimal_display'])
    print('STRICT_COMPARISONS',len(gates));print('INNER_TRANSFER_AND_PROJECTED_BACKGROUND_ROOT_ONLY; PHYSICAL_SCHUR_AND_F_ZERO_NOT_CERTIFIED')
if __name__=='__main__':main()
