#!/usr/bin/env python3
"""Entire finite-trial amplitude domain and complete Gaussian remainder.
No density/field fitting, root iterations, or old solver is run.
"""
from common import *
import argparse

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    aargs=ap.parse_args();outdir(aargs.out)
    p,hs=inputs(aargs.web_root,['generator','source192','X','xf','b5'])
    old=load(p['b5']);src=old['source_intervals'];a,b,alpha=[from_record(src[k]) for k in ['a','b','alpha']]
    al,ah=a.lower(),a.upper();am=(-alpha).lower();g=list(map(F,p['generator'].read_text().split()));kap=g[7:]
    if len(g)!=519:raise ValueError('generator count')
    if rat(old['exact_projected_background_root']['source_centre']['u'])!=g[4]:raise ValueError('comparison source mismatch')
    for rel,f in [('WEB-B01-R026/v031_goal20_schur_feedback/inputs/generator_input.txt',p['generator']),('WEB-B01-R026/v031_goal20_schur_feedback/inputs/head128_source_outgoing.txt',p['source192'])]:
        if old['input_sha256'][rel]!=sha(f):raise ValueError('round05 identity '+rel)
    ug,zr,zi=g[4:7];u=R(ug);v=R(F(1,10));c=C(u,v);z=C(zr,zi);A=R('1.0003');s=F(11,10)
    sc0=cmat(p['source192']);sc=[[C(*a) for a in row] for row in sc0]
    tot=[row[0]+c*row[1]+z*row[2] for row in sc]
    delta=sum((abs(vv)*s**n for n,vv in enumerate(kap)),F(0));delta=R(delta).upper();rl=al-delta
    modes=[];ee=expc(C(ah+2*delta)).r;V0=1+expc(C(ah)).r*(expc(C(2*delta)).r-1);V1=2*ee
    pref=a/R(rl);step=a*R(s)/(A*R(rl));sr=R(0);sv=R(0)
    for n in range(256):
        t=pref*R(F(2*n+1,2)).sqrt()
        m0=t*V0;m1=t*(V1+(n+1)/R(rl)*V0)
        modes.append({'mode':n,'value':show(m0.upper()),'radial':show(m1.upper())})
        if n<192:sr=sr+R(tot[n].upperabs())*m1;sv=sv+R(tot[n].upperabs())*m0
        pref=pref*step
    cp=(1+R(abs(ug))/v)/R(am)
    j0=1/(1-2*R(delta)/R(rl)-R(delta)**2)
    j3=1/(1-2*R(delta)/R(rl)-R(delta)**2*(1+12/R(rl)**2))
    s0abs=1/a.sq();auxerr=s0abs/R(am)*R(delta)*(2/R(rl)+R(delta))*j0
    Xgeom=R((s+1/s)/2);plane=expc(C((a+delta)*Xgeom)).r
    other=cp*(sr+R(z.upperabs())*Xgeom*plane)
    denlow=(b/a-auxerr-other).lower()
    gates=[]
    def lt(name,x,y):
        x,y=F(x),F(y);ok=x<y;gates.append({'name':name,'lhs':show(x),'rhs':show(y),'passed':ok})
        if not ok:raise ArithmeticError(name+': '+str(float(x))+' >= '+str(float(y)))
    lt('positive_ellipse_radius_gap',0,rl)
    lt('auxiliary_radial_denominator_l0',0,(1-2*R(delta)/R(rl)-R(delta)**2).lower())
    lt('auxiliary_radial_denominator_l3',0,(1-2*R(delta)/R(rl)-R(delta)**2*(1+12/R(rl)**2)).lower())
    print('S',s,'GEOMETRY_HEIGHT',show(delta)['decimal_display'],'DENLOW',show(denlow)['decimal_display'],flush=True)
    lt('whole_filled_ellipse_amplitude_denominator',1,denlow)
    disc=F(1,1000);ea=(s+1/s)/2;eb=(s-1/s)/2
    lt('common_Cauchy_disc_inside_filled_ellipse',(1+disc)**2/ea**2+disc**2/eb**2,1)
    # Total function integrand is P36 times the full amplitude, WITHOUT 73/2.
    fields=[]
    for channel in range(2):
        coeff=c.upperabs() if channel==0 else F(1)
        for n,rec in enumerate(modes):fields.append((cp*R(coeff)*R(rat(rec['value']))/denlow*R(s**36)).upper())
    phi3=(s0abs*R(delta)*j3).upper()
    fields+=[(R(phi3)*R(s**3)/(R(am)*denlow)*R(s**36)).upper(),(cp*plane*F(1,10**17)/denlow*R(s**36)).upper(),(cp*plane*F(1,10**17)/denlow*R(s**36)).upper()]
    X=rmat(p['X']);xf=[r[0] for r in rmat(p['xf'])]
    if (len(X),len(X[0]),len(xf))!=(256,259,256):raise ValueError('trial dimensions')
    high=fields[128:256]+fields[384:512]
    weights=[F(8)]*128+[F(1)]*128+[F(10**6),F(100),F(10)]
    trials=[]
    for j in range(259):
        idx=j if j<128 else j+128 if j<256 else j+256
        # Low x j=128...255 maps to base x j-128 ->256+j-128=j+128.
        sup=R(fields[idx])
        for n in range(256):sup=sup+R(abs(X[n][j]))*high[n]
        trials.append(sup.upper())
    sumsup=R(0)
    for ww,t in zip(weights,trials):sumsup=sumsup+ww*R(t)
    xfsup=R(0)
    for vv,t in zip(xf,high):xfsup=xfsup+R(abs(vv))*t
    gauss_factor=F(292)*s**(-1024)/(1-1/s) # includes73/2 times 8M*s^-2N/(1-s^-1)
    lt('complete_Gauss_512_fixed_trial_remainder',(R(gauss_factor)*sumsup).upper(),F('1e-15'))
    res={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':10,'version':VERSION,
      'scope':'SAVED_CENTRE_CONTINUOUS_PHYSICAL_LEGENDRE36_AMPLITUDE_ONLY',
      'arithmetic':'exact rationals with directed 1024-bit dyadic evaluation',
      'input_sha256':hs,'source_intervals':src,'source_centre':{'u':show(ug),'x':show(zr),'y':show(zi)},
      'ellipse':show(s),'geometry_height_majorant':show(delta),'radial_lower':show(rl),
      'auxiliary_projected_derivative_variation':show(auxerr.upper()),'finite_and_plane_projected_derivative_bound':show(other.upper()),
      'denominator_lower_on_entire_filled_ellipse':show(denlow),'common_Cauchy_disc_radius':show(disc),
      'all256_mode_bounds':modes,'all515_integrand_bounds':[show(q) for q in fields],
      'all259_trial_integrand_bounds':[show(q) for q in trials],
      'weighted_trial_integrand_sum':show(sumsup.upper()),'xf_integrand_upper':show(xfsup.upper()),
      'gauss_rule_degree':512,'gauss_exactness_degree':1023,'gauss_remainder_factor_including_amplitude_normalization':show(gauss_factor),
      'complete_weighted_Gauss_remainder_upper':show((R(gauss_factor)*sumsup).upper()),
      'complete_xf_Gauss_remainder_upper':show((R(gauss_factor)*xfsup).upper()),
      'root_isolation_radius':show(F('1e-30')),'Legendre512_second_derivative_real_sup':show(F(512*513*511*514,8)),
      'strict_gates':gates,'all_listed_gates_pass':True,
      'true_physical_geometry_domain_enlarged':False,'finite_comparison_geometry_only':True,
      'new_physical_F_zero':False,'full_Schur_inverse':False,'publish_status':'PUBLISH_PENDING','local_RH_action':'NONE'}
    (aargs.out/'amplitude_domain_certificate.json').write_text(json.dumps(res,indent=2)+'\n')
    print('GAUSS_REMAINDER',res['complete_weighted_Gauss_remainder_upper']['decimal_display'])
    print('WEIGHTED_M',res['weighted_trial_integrand_sum']['decimal_display'])
if __name__=='__main__':main()
