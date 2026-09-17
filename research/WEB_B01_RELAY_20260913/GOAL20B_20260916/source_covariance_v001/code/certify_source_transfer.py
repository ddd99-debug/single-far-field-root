#!/usr/bin/env python3
"""All-row fixed-true-root exterior SOURCE transfer, with complete remainders.
The true root is NOT moved to the comparison background root in this program.
No old root/node calculation, field fit, high solve, inverse, or publication.
"""
from common import *
import argparse

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--principal',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    base=Path(__file__).resolve().parents[1];out=outdir(args.out)
    paths,hs,h,dy,ds=load(args.web_root,base);R=dy.R;up,down,sqrtup,show=h.up,h.down,h.sqrthi,h.show
    principal=json.loads(args.principal.read_text())
    if principal['input_sha256']!=hs or not principal['all_listed_gates_pass']:raise ValueError('principal input/scope binding')
    hs=dict(hs);hs['GENERATED/principal_source_certificate.json']=sha(args.principal)
    b2,b4,b5=ds['b2'],ds['b4'],ds['b5'];src=b5['source_intervals']
    a,b,u,alpha,beta,v=[f2r(dy,src[k]) for k in ['a','b','u','alpha','beta','v']]
    zl,zi=f2r(dy,src['z_real']),f2r(dy,src['z_imag']);al,ah=a.lower(),a.upper();bl,bh=b.lower(),b.upper()
    amin,amax=(-alpha).lower(),(-alpha).upper();bet=beta.upper();vv=v.upper();AA=F('1.0003');HH=F('9.92');uc=F('1.545345')
    ug=rat(b5['exact_projected_background_root']['source_centre']['u']);Umax=max(u.upperabs(),abs(ug));Cmax=sqrtup(Umax**2+vv**2)
    Zmax=sqrtup(zl.upperabs()**2+zi.upperabs()**2);du=rat(b5['source_gap']['du']);dz=rat(b5['source_gap']['dx'])+rat(b5['source_gap']['dy'])
    cp=up((1+Umax/vv)/amin);h0=rat(b2['fixed_constants']['height']);rlo=down(bl-h0)
    Bb=R(AA)*b/a;Bmin,Bmax=Bb.lower(),Bb.upper();cw=F(1,1000)
    dmin=rat(b4['filled_outer_192_Pu_radial_lower'])
    def expup(x):
        x=F(x);k=0
        if x<0:raise ValueError('negative exponential upper-bound argument')
        while x>1:x/=2;k+=1
        q=h.exphi(x)
        for _ in range(k):q=up(q*q)
        return q
    def usum(xs):
        y=F(0)
        for x in xs:y=up(y+x)
        return y
    def amod(z):return sqrtup(z[0]**2+z[1]**2)
    sc=complex_file(paths['source192'])
    if len(sc)!=192 or any(len(row)!=3 for row in sc):raise ValueError('source192 layout')
    mags=[[amod(z) for z in row] for row in sc]
    bcoR=[];bcoI=[]
    for row in sc:
        rr=R(row[0][0])+u*row[1][0]-v*row[1][1]+zl*row[2][0]-zi*row[2][1]
        ii=R(row[0][1])+u*row[1][1]+v*row[1][0]+zl*row[2][1]+zi*row[2][0]
        bcoR.append(rr.upperabs());bcoI.append(ii.upperabs())
    X=h.readmat(paths['X']);xf=h.readmat(paths['xf']);weights=[8]*128+[1]*128+[10**6,100,10]
    xs=[F(1)]*128+[F(sum(weights[j]*abs(X.a[128+n][j]) for j in range(259)),X.den) for n in range(128)]
    ys=[F(8)]*128+[F(sum(weights[j]*abs(X.a[n][j]) for j in range(259)),X.den) for n in range(128)]
    xsf=[F(0)]*128+[F(abs(xf.a[128+n][0]),xf.den) for n in range(128)]
    ysf=[F(0)]*128+[F(abs(xf.a[n][0]),xf.den) for n in range(128)]
    p=[[rat(z) for z in row['coefficients']] for row in b2['all_259_exact_exterior_rows']]
    qR=[];qI=[]
    for q in b2['all_256_exact_reference_radial_ratios']:
        qR.append(f2r(dy,q['v_b_over_v_a_real']).upperabs());qI.append(f2r(dy,q['v_b_over_v_a_imag']).upperabs())
    qmod=[up(x+y) for x,y in zip(qR,qI)]
    dv=up(2*expup(bh+2*h0)*h0);dvp=up(4*expup(bh+2*h0)*h0)
    ea=expup(ah);du_coef=R(uc)-u-R(ug);cy2=(R(uc)-u)*(u+ug)-R(ug)**2-v**2
    cxR=up(bet**2/amin*vv);cxI=up(bet**2/amin*du_coef.upperabs())
    cyR=up(bet*vv);cyI0=amax;cyI1=up(bet*abs(uc));cyI2=up(bet**2/amin*cy2.upperabs())
    sig=up(bet**2*vv*(R(uc)-u).upperabs()/amin);dsig=up(bet**2*vv*du/amin)
    gates=[]
    def lt(name,x,y):
        passed=F(x)<F(y);gates.append({'name':name,'lhs':show(x),'rhs':show(y),'passed':passed})
        if not passed:raise ArithmeticError(name)
    lt('positive_exact_alpha_modulus',0,amin);lt('original_complete_outer_denominator',F('.9999'),dmin)
    radii=[F(n,20) for n in range(4,15)]+[F(4,5),F(9,10),F(1)]
    contours=[]
    for rho in radii:
        slo=down(Bmin*rho*(1-h0/bl));s=up(Bmax*rho*(1+h0/bl));xm=up((s+1/slo)/2);ym=up((s-1/s)/2)
        lt('circle_above_unit_'+str(rho),1,slo);lt('Cauchy_disk_in_existing_A992_'+str(rho),s+cw,HH)
        P3=up(F(5,16)*(s**3+slo**-3)+F(3,16)*(s+slo**-1));Pd=up((15*xm*xm+3)/2)
        hp=up(2*h0/(cw*(1-slo**-2)));Smax=up((s+slo**-1)/2);chi_den=down(rlo-Smax*hp)
        lt('unchanged_true_phase_transport_denominator_'+str(rho),0,chi_den);chi=up(Smax/chi_den)
        muc=up((1+slo**-2)/2*(AA/al)*rho*h0)
        plane=expup((bh+h0)*ym+h0*xm);planeR=up(plane*xm);planeM=up(plane*(bh+h0))
        den3=down(1-2*h0/rlo-h0*h0*(1+12/rlo**2));den0=down(1-2*h0/rlo-h0*h0)
        lt('complete_auxiliary_ODE_denominator_'+str(rho),0,den3)
        J3=up(bet/den3);wprime=up(6/rlo**2*(1/den3)*h0*h0/den0)
        ar=[];ai=[];ard=[];aid=[];arm=[];aim=[];mode_records=[]
        for n in range(256):
            pref=(R(F(2*n+1,2)).sqrt()*(a/R(rlo))*(a*R(s)/(R(AA)*R(rlo)))**n).upper()
            vr=up(pref*(qR[n]+dv));vi=up(pref*(qI[n]+dv))
            der=up((F(1) if n==0 else bh*ea*qmod[n-1]/(2*n-1))+dvp)
            rr=up(pref*der+(n+1)/rlo*vr);ri=up(pref*der+(n+1)/rlo*vi)
            mr=up(vr*F(n*(n+1),2));mi=up(vi*F(n*(n+1),2))
            ar.append(vr);ai.append(vi);ard.append(rr);aid.append(ri);arm.append(mr);aim.append(mi)
            mode_records.append({'mode':n,'real_value_upper':show(vr),'imaginary_value_upper':show(vi),'real_radial_upper':show(rr),'imaginary_radial_upper':show(ri),'real_angular_upper':show(mr),'imaginary_angular_upper':show(mi)})
        def source_im(j,rr,ii):return usum(abs(sc[n][j][0])*ii[n]+abs(sc[n][j][1])*rr[n] for n in range(192))
        SI=[source_im(j,ar,ai) for j in range(3)];SIR=[source_im(j,ard,aid) for j in range(3)];SIM=[source_im(j,arm,aim) for j in range(3)]
        PP=up(usum(mags[n][2]*(ar[n]+ai[n]) for n in range(192))+plane)
        PPR=up(usum(mags[n][2]*(ard[n]+aid[n]) for n in range(192))+planeR)
        PPM=up(usum(mags[n][2]*(arm[n]+aim[n]) for n in range(192))+planeM)
        def base_im(rr,ii):return usum(bcoR[n]*ii[n]+bcoI[n]*rr[n] for n in range(192))
        restI=up(base_im(ar,ai)+Zmax*plane);restIR=up(base_im(ard,aid)+Zmax*planeR);restIM=up(base_im(arm,aim)+Zmax*planeM)
        restRad=up(usum((bcoR[n]+bcoI[n])*(ard[n]+aid[n]) for n in range(192))+Zmax*planeR)
        mb=up(J3*h0*P3+restI/vv);ib=up(J3*P3+restIR/vv)
        mp=up(J3*h0*Pd+restIM/vv+ib*hp)
        dm=up((du*SI[1]+dz*PP)/vv);dib=up((du*SIR[1]+dz*PPR)/vv)
        dmp=up((du*SIM[1]+dz*PPM)/vv+dib*hp)
        dd=up(du/(amin*vv)*(SIR[0]+(Umax+abs(ug))*SIR[1]+Zmax*PPR)+cp*dz*PPR)
        dgmin=down(dmin-dd);lt('source_shifted_projected_denominator_'+str(rho),F('.9999'),dgmin)
        Hc=up(amax*vv+bet*vv*(R(uc)-u).upperabs()*P3);Hp=up(bet*vv*(R(uc)-u).upperabs()*Pd)
        dH=up(bet*vv*du*P3);dHp=up(bet*vv*du*Pd)
        gp=up(Hp*mb+Hc*mp);dgp=up(dHp*mb+(Hp+dHp)*dm+dH*mp+(Hc+dH)*dmp)
        Qb=up(bet*P3*wprime+restIR/vv+bet*P3*cp*restRad)
        TT=up((Hc*Qb+chi*gp)/dmin);dQ=up(dib+bet*P3*dd)
        dTT=up((dH*Qb+(Hc+dH)*dQ+chi*dgp+TT*dd)/dgmin)
        def projection_arrays(xv,yv,original_sources):
            TP=usum(((ar[n]+Umax*ai[n]/vv)*xv[n]+Cmax**2*ai[n]/vv*yv[n])/amin for n in range(256))
            dTP=up(du/(amin*vv)*usum(ai[n]*(xv[n]+(Umax+abs(ug))*yv[n]) for n in range(256)))
            if original_sources:
                TP=up(TP+10**6*J3*h0*P3/amin+F(110,10**17)*cp*plane)
                dTP=up(dTP+du/(amin*vv)*F(110,10**17)*plane)
            return TP,dTP
        TP,dTP=projection_arrays(xs,ys,True);TPf,dTPf=projection_arrays(xsf,ysf,False)
        reg=up(dTT*TP+(TT+dTT)*dTP+10**6*((dTT/amin+dsig*P3**2)*mb+((TT+dTT)/amin+(sig+dsig)*P3**2)*dm))
        regf=up(dTT*TPf+(TT+dTT)*dTPf)
        def geometry_remainder(xv,yv):
            pr=usum((cxR*P3**2*ard[n]+cxI*P3**2*aid[n])*xv[n]+(cyR*P3*ard[n]+(cyI0+cyI1*P3+cyI2*P3**2)*aid[n])*yv[n] for n in range(256))
            pm=usum((cxR*(P3**2*arm[n]+2*P3*Pd*ar[n])+cxI*(P3**2*aim[n]+2*P3*Pd*ai[n]))*xv[n]+(cyR*(P3*arm[n]+Pd*ar[n])+(cyI0+cyI1*P3+cyI2*P3**2)*aim[n]+(cyI1+2*cyI2*P3)*Pd*ai[n])*yv[n] for n in range(256))
            return up(du*(h0*pr+muc*pm))
        geo=geometry_remainder(xs,ys);geof=geometry_remainder(xsf,ysf)
        probeu=up(du*bet**2/amin*vv*P3**3*J3*h0*10**6)
        probez=up(du*bet**2/amin*P3**2*(vv+du_coef.upperabs())*F(110,10**17)*plane)
        err=up(reg+geo+probeu+probez);rhs_zero=up(dH*mb+(Hc+dH)*dm);rhserr=up(rhs_zero+regf+geof)
        vals={'radius':rho,'w_lower':slo,'w_upper':s,'same_true_root_height_bound':h0,'h_mu_upper':hp,'chi_upper':chi,'reference_phase_angular_gap':muc,'source_m_difference':dm,'source_Ibr_difference':dib,'source_projected_radial_difference':dd,'source_m_angular_difference':dmp,'base_m_upper':mb,'base_Ibr_upper':ib,'base_m_angular_upper':mp,'Hc_upper':Hc,'Hc_difference':dH,'g_angular_difference':dgp,'base_Qbr_upper':Qb,'auxiliary_normalized_radial_difference_upper':wprime,'base_nonprincipal_coefficient':TT,'nonprincipal_coefficient_difference':dTT,'weighted_projected_trial_sum':TP,'weighted_projected_trial_change':dTP,'nonprincipal_background_remainder':reg,'principal_geometry_evaluation_remainder':geo,'entire_auxiliary_source_probe_remainder':probeu,'entire_plane_source_probe_remainder':probez,'whole_remainder_upper':err,'stationary_phase_rhs_source_difference':rhs_zero,'stationary_xf_nonprincipal_and_geometric_remainder':up(regf+geof),'whole_stationary_rhs_remainder_upper':rhserr,'full_plane_value_bound':plane,'source_plane_response_value_bound':PP,'source_plane_response_radial_bound':PPR,'shifted_projected_denominator_lower':dgmin}
        item={k:show(v) for k,v in vals.items()};item['all256_mode_bounds']=mode_records;contours.append(item)
        print('source contour',rho,'remaining',show(err)['decimal_display'],flush=True)
    # The new d_g must be zero-free THROUGHOUT the inherited annulus, not just at tested radii.
    # Its unit-circle estimate is a filled-ellipse/radial-product-domain majorant.
    global_lower=down(dmin-rat(contours[-1]['source_projected_radial_difference']))
    global_slo=rat(contours[0]['w_lower']);global_sup=rat(contours[-1]['w_upper'])
    global_hmu=up(2*h0/(cw*(1-global_slo**-2)))
    global_transport_lower=down(rlo-(global_sup+global_slo**-1)/2*global_hmu)
    lt('source_denominator_zero_free_on_entire_annulus',F('.9999'),global_lower)
    lt('unchanged_transport_zero_free_on_entire_annulus',0,global_transport_lower)
    # Split is in the testing functional only. Every1..258 Fourier coefficient remains.
    selected=[];rhsselected=[]
    for m in range(1,19):
        scores=[up(rat(t['whole_remainder_upper'])/rat(t['radius'])**m) for t in contours];j=min(range(len(scores)),key=scores.__getitem__)
        rscores=[up(rat(t['whole_stationary_rhs_remainder_upper'])/rat(t['radius'])**m) for t in contours];k=min(range(len(rscores)),key=rscores.__getitem__)
        selected.append({'frequency':m,'contour_index':j,'upper':show(scores[j])});rhsselected.append({'frequency':m,'contour_index':k,'upper':show(rscores[k])})
    rows=[]
    for i,pp in enumerate(p):
        l2=sqrtup(sum(x*x for x in pp[18:]));er=up(usum(abs(pp[m-1])*rat(selected[m-1]['upper']) for m in range(1,19))+l2*rat(contours[-1]['whole_remainder_upper']))
        rr=up(usum(abs(pp[m-1])*rat(rhsselected[m-1]['upper']) for m in range(1,19))+l2*rat(contours[-1]['whole_stationary_rhs_remainder_upper']))
        pp0=rat(principal['all259_rows'][i]['continuous_reference_principal_source_channel_upper']);rf0=rat(principal['all259_rows'][i]['stationary_xf_principal_source_channel_upper'])
        val=up(pp0+er);old=rat(b5['all_259_centre_and_rhs_rows'][i]['combined_centre_channels_upper']);total=up(old+val)
        rows.append({'row':i,'reference_principal_source_upper':show(pp0),'complete_geometric_background_and_probe_remainder_upper':show(er),'new_fixed_true_root_exterior_source_channel_upper':show(val),'previous_centre_channels_upper':show(old),'combined_centre_channels_upper':show(total),'new_stationary_rhs_source_channel_upper':show(up(rr+rf0))})
    new=max(rat(r['new_fixed_true_root_exterior_source_channel_upper']) for r in rows);total=max(rat(r['combined_centre_channels_upper']) for r in rows);rhs=max(rat(r['new_stationary_rhs_source_channel_upper']) for r in rows)
    lt('complete_fixed_true_root_source_channel_0_0074',new,F('.0074'));lt('combined_known_centre_channels_0_239',total,F('.239'))
    o={'campaign_id':CID,'campaign_round':7,'version':VERSION,'scope':'SOURCE_PARAMETERS_ONLY IN THE ENTIRE EXTERIOR FINITE-TRIAL STATIONARY CENTRE; THE ORIGINAL TRUE OUTER ROOT AND PHASE GEOMETRY ARE HELD FIXED; ALL NONPRINCIPAL AND ENTIRE-SOURCE TERMS INCLUDED','input_sha256':hs,'source_intervals':src,'source_centre':b5['exact_projected_background_root']['source_centre'],'source_gap':b5['source_gap'],'unchanged_true_root_height':show(h0),'unchanged_A992_width':show(HH),'whole_annulus_source_denominator_lower':show(global_lower),'whole_annulus_transport_denominator_lower':show(global_transport_lower),'full_circles':contours,'selected_continuous_coefficients':selected,'selected_rhs_continuous_coefficients':rhsselected,'all259_rows':rows,'new_source_centre_channel_upper':show(new),'combined_known_centre_channels_upper':show(total),'new_stationary_rhs_source_channel_upper':show(rhs),'strict_gates':gates,'all_listed_gates_pass':all(g['passed'] for g in gates),'old_source_covariance_crude_majorant':'diagnostic only; no new accepted old finite matrix inverse','actual_root_changed':False,'actual_source_changed':False,'source_gap_is_algebraic_comparison_not_physical_step':True,'true_root_to_comparison_root_transfer_certified':False,'old_machine_array_error_certified':False,'whole_continuous_feedback_certified':False,'full_physical_Schur_inverse':False,'nonlinear_physical_closure':False,'new_F_zero':False,'all_c_fin_zero':False,'original_terminal':'UNRESOLVED','previous_rhs_allocation_1e_minus9':'UNCHANGED_NOT_MET_BY_PREVIOUS_BOUND','local_RH_action':'NONE','independent_audit':'NOT_RUN','publish_status':'PUBLISH_PENDING'}
    (out/'source_transfer_certificate.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
    print('SOURCE_TRANSFER',show(new)['decimal_display']);print('COMBINED_KNOWN_CENTRE',show(total)['decimal_display']);print('NEW_STATIONARY_RHS_SOURCE',show(rhs)['decimal_display']);print('STRICT_GATES',len(gates))
    print('SOURCE_COMPARISON_ONLY; TRUE_ROOT_BRIDGE_FULL_SCHUR_NONLINEAR_AND_PLANE_WAVE_NOT_CERTIFIED')
if __name__=='__main__':main()
