#!/usr/bin/env python3
"""Validate stored exterior nodes against the exact round05 projected root.
Full finite Hankel formulas and full exponential/radial tails are enclosed.
Does not compute a physical double-zero, Schur inverse, or infinite quadrature.
"""
from __future__ import annotations
import argparse,hashlib,json,math,sys,importlib.util
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
from dyadic import R,C,I,S,BITS,expc,from_record,rat
sys.set_int_max_str_digits(0)
import os,faulthandler
if os.environ.get('TRACE_NODE_EVAL')=='1':faulthandler.dump_traceback_later(10,repeat=True)
VERSION='outer_continuous_nodes_v001'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def show(q):
    q=F(q)
    with localcontext() as c:c.prec=45;s=str(Decimal(q.numerator)/Decimal(q.denominator))
    return {'numerator':str(q.numerator),'denominator':str(q.denominator),'decimal_display':s}
def upper(q):return R(q).upper()
def cmat(path):
    t=path.read_text().split();m,n=map(int,t[:2]);a=[F(x) for x in t[2:]]
    if len(a)!=2*m*n:raise ValueError('complex matrix '+str(path))
    return [[C(a[2*(k*n+j)],a[2*(k*n+j)+1]) for j in range(n)] for k in range(m)]
def phi_coeff(l,b,J=10):
    f=[R(0),R(1)]
    for n in range(J-1):
        z=2*b*(n+1)**2*f[n+1]+(n*(n+1)+b*b-l*(l+1))*f[n]
        if n>=1:z=z+2*b*f[n-1]
        if n>=2:z=z+f[n-2]
        f.append(-z/(b*b*(n+2)*(n+1)))
    return f

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--start',type=int,default=0);ap.add_argument('--count',type=int,default=1024)
    ar=ap.parse_args();base=Path(__file__).resolve().parents[1];out=ar.out
    if out.exists() and any(out.iterdir()):raise ValueError('out must be empty')
    out.mkdir(parents=True,exist_ok=True)
    spec=json.loads((base/'INPUT_FILES.json').read_text());paths={};hashes={}
    for row in spec['files']:
        p=ar.web_root/row['web_relative_path']
        if not p.is_file() or p.stat().st_size!=row['bytes'] or sha(p)!=row['sha256']:raise ValueError('missing/changed input '+str(p))
        paths[row['alias']]=p;hashes[row['web_relative_path']]=row['sha256']
    hspec=importlib.util.spec_from_file_location('bound_primitives',paths['helper']);helper=importlib.util.module_from_spec(hspec);sys.modules[hspec.name]=helper;hspec.loader.exec_module(helper)
    b5=json.loads(paths['b5raw'].read_text());src=b5['source_intervals'];a,b,alpha,beta=[from_record(src[k]) for k in ['a','b','alpha','beta']]
    oldmanifest=json.loads(paths['old_manifest'].read_text())['files']
    for alias in ['generator','source192','old_nodes']:
        relative='inputs/'+paths[alias].name
        if sha(paths[alias])!=oldmanifest[relative]:raise ValueError('parent binding '+alias)
    if b5['input_sha256']['WEB-B01-R026/v031_goal20_schur_feedback/inputs/head128_source_outgoing.txt']!=sha(paths['source192']):raise ValueError('B5 coefficient binding')
    gen=[F(x) for x in paths['generator'].read_text().split()]
    if len(gen)!=519:raise ValueError('generator layout')
    ug,zr,zi=gen[4:7];v=R(F(1,10));u=R(ug);c=C(u,v);z=C(zr,zi);A=R('1.0003');K=A/a;H=F('9.92')
    ug_parent=rat(b5['exact_projected_background_root']['source_centre']['u'])
    if ug_parent!=ug:raise ValueError('root source identity')
    sc=cmat(paths['source192']);nodes=cmat(paths['old_nodes']);data=cmat(paths['old_data'])
    if len(sc)!=192 or len(sc[0])!=3 or len(nodes)!=1024 or len(data)!=1024:raise ValueError('shape')
    # Constants defining the analytic tube; no mathematical endpoint is changed.
    rad=F(3,10**10);disk=F(1,1000);h0=F('2.3704443992397601e-10');hg_bound=h0+F('2e-12')
    qold=rat(b5['exact_projected_background_root']['q'])
    cp=(R(1)+u/v)/(-alpha)
    # Full projected-background Cauchy bound on |r-b|<=disk, mu in E_H.
    tcoef=[r[0]+c*r[1]+z*r[2] for r in sc]
    mb=R(0);expB=expc(C(b+2*disk)).r
    for n,t in enumerate(tcoef):
        pre=R(F(2*n+1,2)).sqrt()*(a/(b-disk))*(a*R(H)/(A*(b-disk)))**n
        mb=mb+R(t.upperabs())*pre*expB
    # Entire plane: only the entire incident function uses E_10, not unknown geometry.
    plane=expc(C(b*F(99,20))).r*R(1+2*H/(10-H))*expc(C(disk*H)).r
    aux=b/(b-disk)*disk*expc(C(disk)).r
    Mproj=aux+cp*(mb+R(z.upperabs())*plane)
    psecond=2*Mproj/(disk-rad)**2
    qpoint=R(qold)+psecond*(rad+h0)
    cw=F(1,1000);B=A*b/a;phaseball=F(1,10**8)
    wmin=(B-R(phaseball)).lower();wmax=(B+R(phaseball)).upper()
    phaselip=(K*R(hg_bound)/cw*(1+R(wmin)**-2)/2).upper() # hg_mu <=2hg/(cw(1-w^-2)) could be used; use w derivative directly below.
    # d/dw hg(x(w)) <= hg_bound/cw by Laurent Cauchy (circle included in annulus).
    phaselip=(K*R(hg_bound)/cw).upper()
    gates=[]
    def lt(name,x,y):
        xx,yy=F(x),F(y);ok=xx<yy;gates.append({'name':name,'lhs':show(xx),'rhs':show(yy),'passed':ok})
        if not ok:raise ArithmeticError(name+': '+str(float(xx))+' >= '+str(float(yy)))
    lt('root_known_bound_inside_radial_tube',hg_bound,rad)
    lt('phase_Cauchy_circle_inside_outer_ellipse',wmax+cw,H)
    lt('phase_Cauchy_circle_outside_inverse_ellipse',1/H,wmin-cw)
    lt('phase_self_map', (K*hg_bound).upper(),phaseball)
    lt('point_radial_derivative_defect',qpoint.upper(),F('0.01'))
    lt('phase_contraction',phaselip,F('0.000001'))
    pa=[C(1),C(1)-I*a]
    for n in range(1,191):pa.append(pa[n]-a*a/F((2*n-1)*(2*n+1))*pa[n-1])
    roots=[R(F(2*n+1,2)).sqrt() for n in range(192)]
    pai=[1/p for p in pa]
    phi0=phi_coeff(0,b);phi3=phi_coeff(3,b)
    diff=[R(0) if j<=2 else beta*(phi3[j]-phi0[j]) for j in range(11)]
    phidisk=F(1,100);rlo=b.lower()-phidisk
    denphi=1-2*phidisk/rlo-phidisk**2*(1+12/rlo**2)
    lt('whole_radial_phi_tail_denominator',0,denphi)
    Mphi=phidisk/denphi
    def phi_eval(coeff,d):
        value=C(0);der=C(0)
        for j in range(10,-1,-1):
            value=value*d+coeff[j]
            if j:der=der*d+j*coeff[j]
        tau=d.upperabs()/phidisk
        tail=Mphi*tau**11/(1-tau);dtail=Mphi/phidisk*tau**10*(11-10*tau)/(1-tau)**2
        return value.widen(tail),der.widen(dtail)
    def evalbg(rr,ww):
        dd=rr-b;mu=(ww+1/ww)/2;invw=1/ww;w2=invw*invw;mw=(1+w2)/2
        plus=[C(1),C(1)-I*rr];minus=[C(1),C(1)+I*rr]
        lp=[C(1),mw];ld=[C(0),invw]
        for n in range(1,191):
            fac=rr*rr/F((2*n-1)*(2*n+1))
            plus.append(plus[n]-fac*plus[n-1]);minus.append(minus[n]-fac*minus[n-1])
            lp.append(F(2*n+1,n+1)*mw*lp[n]-F(n,n+1)*w2*lp[n-1])
            ld.append(F(2*n+1,n+1)*(invw*lp[n]+mw*ld[n])-F(n,n+1)*w2*ld[n-1])
        ee=expc(I*dd);em=expc(-I*dd);pow=C(1);step=a*ww/(A*rr);base=a/rr
        fp=C(0);fm=C(0);frp=C(0);frm=C(0);fmp=C(0);fmm=C(0)
        for n,t in enumerate(tcoef):
            pre=base*pow*roots[n];pp=pre*ee*pai[n];pm=pre*em*pai[n].conj()
            pv=pp*plus[n]*lp[n];mv=pm*minus[n]*lp[n]
            if n:dp=rr/F(2*n-1)*plus[n-1];dm=rr/F(2*n-1)*minus[n-1]
            else:dp=I;dm=-I
            drp=pp*(dp-(n+1)/rr*plus[n])*lp[n];drm=pm*(dm-(n+1)/rr*minus[n])*lp[n]
            dmp=pp*plus[n]*ld[n];dmm=pm*minus[n]*ld[n]
            fp=fp+t*pv;fm=fm+t.conj()*mv;frp=frp+t*drp;frm=frm+t.conj()*drm
            fmp=fmp+t*dmp;fmm=fmm+t.conj()*dmm;pow=pow*step
        pe=expc(I*rr*mu);me=expc(-I*rr*mu)
        fp=fp+z*pe;fm=fm+z.conj()*me
        frp=frp+z*I*mu*pe;frm=frm-z.conj()*I*mu*me
        fmp=fmp+z*I*rr*pe;fmm=fmm-z.conj()*I*rr*me
        def split(p,m):
            ir=(p-m)/(2*I*v);pr=((p+m)/2-u*ir)/alpha
            return pr,ir
        pr,ir=split(fp,fm);prr,irr=split(frp,frm);prm,irm=split(fmp,fmm)
        f0,f0r=phi_eval(phi0,dd)
        # The auxiliary Q cancellation is performed coefficientwise through order2.
        fq=C(0);fqr=C(0)
        for j in range(10,-1,-1):
            fq=fq*dd+diff[j]
            if j:fqr=fqr*dd+j*diff[j]
        tau=dd.upperabs()/phidisk;bt=beta.upperabs()
        fq=fq.widen(2*bt*Mphi*tau**11/(1-tau))
        fqr=fqr.widen(2*bt*Mphi/phidisk*tau**10*(11-10*tau)/(1-tau)**2)
        P3=(5*mu**3-3*mu)/2;P3m=(15*mu*mu-3)/2
        p=f0+pr;d=f0r+prr;pmu=prm
        q=fq*P3+ir-beta*P3*pr
        qr=fqr*P3+irr-beta*P3*prr
        qmu=fq*P3m+irm-beta*(P3m*pr+P3*prm)
        hm=-pmu/d;hc=alpha*v+beta*v*(R('1.545345')-u)*P3
        gp=beta*v*(R('1.545345')-u)*P3m*q+hc*(qmu+qr*hm)
        sm=(ww-1/ww)/2;chi=sm/(rr-sm*hm);tr=chi*gp;g=hc*q
        return {'projected_residual':p,'d':d,'m':q,'mr':qr,'hc':hc,'transport':tr,'g':g,'hm':hm,'chi':chi}
    pi0,pi1=helper.pi_interval();z1=expc(I*C(R(2*pi0/1024,2*pi1/1024)))
    zet=C(1);allz=[]
    for n in range(1024):allz.append(zet);zet=zet*z1
    records=[];maxres=F(0);maxphase=F(0);maxrw=F(0);maxrr=F(0);errmax={k:F(0) for k in ['m','d','hc','mr','transport','g']}
    for ix in range(ar.start,min(1024,ar.start+ar.count)):
        if os.environ.get('TRACE_NODE_EVAL')=='1':print('BEGIN_NODE',ix,flush=True)
        rr,ww=nodes[ix][:2]
        if rr.dump()!=data[ix][0].dump() or ww.dump()!=data[ix][1].dump():raise ValueError('saved centre rows not identical')
        lt('node_'+str(ix)+'_in_radial_tube',(rr-b).upperabs(),rad)
        lt('node_'+str(ix)+'_in_phase_ball',(ww-B*allz[ix]).upperabs(),phaseball)
        val=evalbg(rr,ww);eta=val['projected_residual'].upperabs()
        er=upper(eta/(1-qpoint.upper()));phase=(ww-K*allz[ix]*rr).upperabs()
        ew=upper((phase+K.upper()*er)/(1-phaselip))
        # Root radius = w_g/(K*zeta); avoid ordinary numerical reciprocal of a unit root.
        eR=upper((ew+phase)/K.lower())
        exact=evalbg(rr.widen(eR),ww.widen(ew))
        diffs={key:upper((exact[key]-data[ix][jj]).upperabs()) for key,jj in [('m',2),('d',3),('hc',4),('mr',5),('transport',6),('g',7)]}
        for key,eev in diffs.items():errmax[key]=max(errmax[key],eev)
        maxres=max(maxres,eta);maxphase=max(maxphase,phase);maxrw=max(maxrw,ew);maxrr=max(maxrr,eR)
        records.append({'node':ix,'exact_unit_phase_enclosure':allz[ix].dump(),'same_saved_node_projected_residual':val['projected_residual'].dump(),'projected_residual_upper':show(eta),'phase_equation_defect_upper':show(phase),'root_w_error_upper':show(ew),'root_radial_error_upper':show(eR),'exact_projected_root_data_enclosures':{k:v.dump() for k,v in exact.items()},'saved_background_data_error_upper':{k:show(v) for k,v in diffs.items()}})
        if (ix+1)%32==0:print('certified_nodes',ix+1,flush=True)
    result={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':6,'version':VERSION,'scope':'EXACT_OLD192_PROJECTED_ROOT_NODES_AND_BACKGROUND_DATA_ONLY_NOT_PHYSICAL_SCHUR','input_sha256':hashes,'arithmetic':'512-bit integer endpoints, complete elementary and radial remainders','node_range':[ar.start,min(1024,ar.start+ar.count)],'source_centre':{'u':show(ug),'x':show(zr),'y':show(zi)},'global_bounds':{'radial_tube':show(rad),'known_root_bound':show(hg_bound),'projected_Cauchy_radius':show(disk),'projected_Cauchy_bound':show(Mproj.upper()),'point_radial_derivative_defect':show(qpoint.upper()),'phase_ball':show(phaseball),'phase_lipschitz':show(phaselip),'radial_phi_tail_radius':show(phidisk),'radial_phi_tail_majorant':show(Mphi)},'all_nodes':records,'max_projected_residual':show(maxres),'max_phase_equation_defect':show(maxphase),'max_root_w_error':show(maxrw),'max_root_radial_error':show(maxrr),'max_saved_background_data_error':{k:show(v) for k,v in errmax.items()},'strict_gates':gates,'all_listed_gates_pass':True,'nodes_are_exact_zeros':False,'old_nodes_certified_near_exact_projected_root':True,'full_true_endpoint_to_comparison_root_Schur_transfer':False,'continuous_Fourier_quadrature_error_certified':False,'old_mixed_matrix_certified_as_physical':False,'full_physical_Schur_inverse':False,'new_physical_F_zero':False,'original_plane_wave_terminal':'UNRESOLVED','independent_audit':'NOT_RUN','local_RH_action':'NONE','publish_status':'PUBLISH_PENDING'}
    (out/'outer_node_certificate.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    for k in ['max_projected_residual','max_phase_equation_defect','max_root_w_error','max_root_radial_error']:print(k,result[k]['decimal_display'])
    for k,vv in errmax.items():print('data_error_'+k,show(vv)['decimal_display'])
    print('PROJECTED_ROOT_NODE_CHANNEL_ONLY; FULL_PHYSICAL_SCHUR_AND_ZERO_NOT_CERTIFIED')
if __name__=='__main__':main()
