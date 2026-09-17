#!/usr/bin/env python3
"""Rigorous fixed-node full-function evaluation for the physical amplitude row.
The stored Gauss abscissas are never moved/iterated/refitted. Their true roots
and weights are enclosed by exact polynomial residual and derivative inequalities.
All515 basis integrals use complete outgoing Hankel functions and radial tails.
"""
from common import *
import argparse

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--bounds',type=Path,required=True);ap.add_argument('--start',type=int,required=True);ap.add_argument('--count',type=int,required=True)
    ar=ap.parse_args();outdir(ar.out)
    if not 0<=ar.start<ar.start+ar.count<=512:raise ValueError('node range')
    p,hs=inputs(ar.web_root,['generator','source192','gauss','b5']);bd=load(ar.bounds)
    for rel,h in hs.items():
        if rel in bd['input_sha256'] and bd['input_sha256'][rel]!=h:raise ValueError('bound identity')
    if bd['version']!=VERSION or not bd['all_listed_gates_pass']:raise ValueError('unaccepted bounds')
    b5=load(p['b5']);src=b5['source_intervals'];a,alpha=[from_record(src[k]) for k in ['a','alpha']]
    g=list(map(F,p['generator'].read_text().split()));kap=[R(q) for q in g[7:]]
    ug,zr,zi=g[4:7];u=R(ug);v=R(F(1,10));c=C(u,v);z=C(zr,zi);A=R('1.0003')
    s0=-1/a.sq();sc=[[C(*v) for v in row] for row in cmat(p['source192'])]
    coef=[row[0]+c*row[1]+z*row[2] for row in sc]
    nodes=cmat(p['gauss'])
    if len(nodes)!=512 or any(len(r)!=3 for r in nodes):raise ValueError('quadrature table shape')
    for row in nodes:
        if any(y for x,y in row):raise ValueError('physical Gauss data are not real')
    pa=[C(1),C(1)-I*a]
    for n in range(1,255):pa.append(pa[n]-a.sq()/((2*n-1)*(2*n+1))*pa[n-1])
    pinv=[1/t for t in pa];root=[R(F(2*n+1,2)).sqrt() for n in range(256)]
    co0=phi_coeff(0,a,25);co3=phi_coeff(3,a,25)
    phirad=F(1,100);rl=a.lower()-phirad
    den=1-2*phirad/rl-phirad**2*(1+12/rl**2)
    if den<=0:raise ValueError('auxiliary Cauchy disk denominator')
    phib=R(phirad/den)
    e=rat(bd['root_isolation_radius']);M2=rat(bd['Legendre512_second_derivative_real_sup'])
    integ=[R(0) for _ in range(515)]; records=[];gates=[]
    def lt(name,x,y):
        x,y=F(x),F(y);ok=x<y;gates.append({'name':name,'lhs':show(x),'rhs':show(y),'passed':ok})
        if not ok:raise ArithmeticError(name)
    lt('valid_phi_complex_Cauchy_disk',0,den)
    for ix in range(ar.start,ar.start+ar.count):
        xn,wn,dold=[q[0] for q in nodes[ix]];mu=R(xn)
        lt('node_'+str(ix)+'_inside_real_interval',abs(xn)+e,1)
        lp=[R(1),mu]
        for n in range(1,512):lp.append(((2*n+1)*mu*lp[n]-n*lp[n-1])/(n+1))
        dp=512*(mu*lp[512]-lp[511])/(mu.sq()-1)
        if dp.lo<=0<=dp.hi:raise ArithmeticError('P512 derivative zero at stored point')
        dl=min(abs(dp.lower()),abs(dp.upper()))
        lt('node_'+str(ix)+'_derivative_preserves_sign',M2*e,dl)
        lt('node_'+str(ix)+'_root_bracket',lp[512].upperabs()+M2*e*e/2,dl*e)
        truex=R(xn-e,xn+e);truedp=dp.widen(M2*e)
        truewt=2/((1-truex.sq())*truedp.sq())
        lt('node_'+str(ix)+'_exact_weight_positive',0,truewt.lower())
        werr=(truewt-R(wn)).upperabs()
        kk=R(0)
        for k,pol in zip(kap,lp):kk=kk+k*pol
        lt('node_'+str(ix)+'_height_below_Cauchy_radius',kk.upperabs(),phirad)
        rr=a+kk;f0,f0r=evalphi(co0,kk,phirad,phib);f3,f3r=evalphi(co3,kk,phirad,phib)
        pr=[C(1),C(1)-I*rr]
        for n in range(1,255):pr.append(pr[n]-rr.sq()/((2*n-1)*(2*n+1))*pr[n-1])
        ephase=expc(I*kk);pref=a/rr;step=a/(A*rr);modes=[];remdr=C(0)
        for n in range(256):
            fac=pref*root[n]*ephase*pinv[n]*lp[n]
            q=fac*pr[n];modes.append(q)
            if n<192:
                srder=rr/(2*n-1)*pr[n-1] if n else I
                dr=fac*(srder-(n+1)/rr*pr[n]);remdr=remdr+coef[n]*dr
            pref=pref*step
        plane=expc(I*rr*mu);remdr=remdr+z*I*mu*plane
        # The full auxiliary c*phi3 contribution vanishes under P_ug exactly.
        dg=(s0*f0r+remdr.r-u*remdr.i/v)/alpha
        lt('node_'+str(ix)+'_full_projected_background_unit',1,dg.lower())
        arr=[]
        # Base ordering: y0..255,x0..255,dotu,dotxi,doteta.
        for q in modes:arr.append((u.sq()+v.sq())*q.i/(v*alpha*dg))
        for q in modes:arr.append(-(q.r-u*q.i/v)/(alpha*dg))
        arr.append(-s0*f3*lp[3]/(alpha*dg))
        arr.append(-F(1,10**17)*(plane.r-u*plane.i/v)/(alpha*dg))
        arr.append(-F(1,10**17)*(-plane.i-u*plane.r/v)/(alpha*dg))
        fac=F(73,2)*wn*lp[36]
        for n,q in enumerate(arr):integ[n]=integ[n]+fac*q
        records.append({'node':ix,'stored_mu_exact':show(xn),'stored_weight_exact':show(wn),
            'P512_at_stored_point':lp[512].dump(),'P512_prime_at_stored_point':dp.dump(),
            'certified_root_interval':truex.dump(),'root_radius':show(e),
            'exact_Gauss_weight_interval':truewt.dump(),'recorded_weight_error_upper':show(werr),
            'computed_height_at_recorded_mu':kk.dump(),'full_projected_radial_denominator':dg.dump(),
            'stored_denominator_difference':(dg-R(dold)).dump(),
            'phi25_value_tail_rule':'M t^26/(1-t)','phi25_derivative_tail_rule':'M/radius*t^25*(26-25*t)/(1-t)^2'})
        if (ix+1)%8==0:print('COMPLETED_GAUSS_LABEL',ix+1,flush=True)
    out={'campaign_id':'WEB-B01-GOAL20B-20260916','campaign_round':10,'version':VERSION,
      'scope':'FULL_AMPLITUDE_FIXED_NODE_FUNCTION_EVALUATION_AND_ROOT_WEIGHT_ENCLOSURE',
      'input_sha256':hs,'bounds_sha256':sha(ar.bounds),'node_range':[ar.start,ar.start+ar.count],
      'precision_bits':BITS,'all_node_records':records,
      'basis_order':'y0..255,x0..255,dotu,dotxi,doteta; source xi/eta scaled1e-17',
      'full_stored_node_quadrature_partial_row':[x.dump() for x in integ],
      'auxiliary_radial_Cauchy_radius':show(phirad),'auxiliary_full_tail_majorant':show(phib.upper()),
      'strict_gates':gates,'all_listed_gates_pass':True,
      'old_Gauss_nodes_iterated':False,'density_or_field_refitted':False,'physical_zero_claimed':False}
    (ar.out/'amplitude_nodes.json').write_text(json.dumps(out,indent=2)+'\n')
    print('ALL_NODE_GATES',len(gates),'PASSED')
if __name__=='__main__':main()
