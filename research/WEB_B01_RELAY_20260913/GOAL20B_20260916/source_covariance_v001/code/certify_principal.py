#!/usr/bin/env python3
"""Exact continuous reference coefficients of the source-difference principal term.
Not a new PDE matrix, inverse, root, or full physical Schur certificate.
Uses original continuous row polynomials and finite-support [I;-X].
"""
from common import *
import argparse

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--web-root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    base=Path(__file__).resolve().parents[1];out=outdir(args.out)
    paths,hs,h,dy,ds=load(args.web_root,base);R=dy.R;S=dy.S;ceil=dy.ceildiv
    b2,b5=ds['b2'],ds['b5'];src=b5['source_intervals']
    a,b,u,alpha,beta,v=[f2r(dy,src[k]) for k in ['a','b','u','alpha','beta','v']]
    ug=f2r(dy,b5['exact_projected_background_root']['source_centre']['u']);uc=R('1.545345');A=R('1.0003');B=A*b/a;q=a/b
    du=rat(b5['source_gap']['du']);weights=[8]*128+[1]*128+[10**6,100,10]
    X=h.readmat(paths['X']);xf=h.readmat(paths['xf'])
    if (X.m,X.n,xf.m,xf.n)!=(256,259,256,1):raise ValueError('trial layout')
    pp=[]
    for row in b2['all_259_exact_exterior_rows']:
        vals=[rat(z) for z in row['coefficients']]
        if len(vals)!=258:raise ValueError('full exterior row missing')
        den=math.lcm(*(v.denominator for v in vals));p=[int(v*den) for v in vals];pp.append((p,den))
    aa=[F(math.comb(2*n,n),4**n) for n in range(256)]
    p3={-3:F(5,16),-1:F(3,16),1:F(3,16),3:F(5,16)};p32={}
    for j,x in p3.items():
        for k,y in p3.items():p32[j+k]=p32.get(j+k,F(0))+x*y
    Bpow={k:B**k for k in range(-255,7)}
    gxl=[];gxh=[];gyl=[];gyh=[]
    # arrays below are mode-major; entries have the common scale2^512.
    for n in range(256):
        poly={n-2*j:aa[j]*aa[n-j] for j in range(n+1)};prods=[]
        for fac in [{0:F(1)},p3,p32]:
            d={}
            for j,x in poly.items():
                for k,y in fac.items():
                    m=j+k
                    if 1<=m<=258:d[m]=d.get(m,F(0))+x*y
            prods.append(d)
        pref=q*R(F(2*n+1,2)).sqrt()
        qs=b2['all_256_exact_reference_radial_ratios'][n]
        vr=f2r(dy,qs['v_b_over_v_a_real']);vi=f2r(dy,qs['v_b_over_v_a_imag'])
        xx=[];yy=[]
        for m in range(1,259):
            z=[]
            for d in prods:
                z.append(pref*Bpow[m-n]*d[m] if m in d else R(0))
            z0,z1,z2=z
            fx=beta**2/alpha*z2*(v*vr+(uc-u-ug)*vi)
            cy=(uc-u)*(u+ug)-ug**2-v**2
            fy=-beta*v*z1*vr+(alpha*z0+beta*uc*z1+beta**2/alpha*cy*z2)*vi
            xx.append((fx.lo,fx.hi));yy.append((fy.lo,fy.hi))
        gxl.append([t[0] for t in xx]);gxh.append([t[1] for t in xx]);gyl.append([t[0] for t in yy]);gyh.append([t[1] for t in yy])
    print('continuous reference mode coefficients built; no node sampling',flush=True)
    def dotr(p,den,low,high):
        l=sum(c*(x if c>=0 else y) for c,x,y in zip(p,low,high));r=sum(c*(y if c>=0 else x) for c,x,y in zip(p,low,high))
        return (l//den,ceil(r,den))
    allL=[];allU=[];rows=[];xf_intervals=[]
    for i,(p,den) in enumerate(pp):
        rx=[dotr(p,den,l,r) for l,r in zip(gxl,gxh)];ry=[dotr(p,den,l,r) for l,r in zip(gyl,gyh)]
        ll=[];hh=[]
        for j in range(259):
            lo=hi=0
            if j<128:lo,hi=ry[j]
            elif j<256:lo,hi=rx[j-128]
            sl=sh=0
            for n in range(128):
                for coeff,interval in [(X.a[n][j],ry[n+128]),(X.a[n+128][j],rx[n+128])]:
                    l,r=interval
                    sl+=coeff*(l if coeff>=0 else r);sh+=coeff*(r if coeff>=0 else l)
            lo-=ceil(sh,X.den);hi-=sl//X.den
            ll.append(lo);hh.append(hi)
        fxlo=fxhi=0
        for n in range(128):
            for coeff,(l,r) in [(xf.a[n][0],ry[n+128]),(xf.a[n+128][0],rx[n+128])]:
                fxlo+=coeff*(l if coeff>=0 else r);fxhi+=coeff*(r if coeff>=0 else l)
        fxlo//=xf.den;fxhi=ceil(fxhi,xf.den)
        rownorm=h.up(du*F(sum(ww*max(abs(l),abs(r)) for ww,l,r in zip(weights,ll,hh)),S))
        rhs=h.up(du*F(max(abs(fxlo),abs(fxhi)),S))
        allL.append(list(map(str,ll)));allU.append(list(map(str,hh)));xf_intervals.append([str(fxlo),str(fxhi)])
        rows.append({'row':i,'continuous_reference_principal_source_channel_upper':h.show(rownorm),'stationary_xf_principal_source_channel_upper':h.show(rhs)})
        if i%64==0:print('verified reference rows',i+1,flush=True)
    val=max(rat(r['continuous_reference_principal_source_channel_upper']) for r in rows)
    gates={'complete_259_by_259_principal_arrays':len(allL)==259 and all(len(r)==259 for r in allL),'principal_budget_0_007':val<F('.007')}
    o={'campaign_id':CID,'campaign_round':7,'version':VERSION,'scope':'ONLY THE EXACT SOURCE DIFFERENCE OF THE AUXILIARY PRINCIPAL EXPRESSION, CONTINUOUS REFERENCE SPHERE; ALL GEOMETRIC/BACKGROUND/SOURCE PROBE REMAINDERS ARE SEPARATE','input_sha256':hs,'binary_scale':512,'coefficient_matrix_meaning':'intervals enclose Wfin^-1 Rhat Eout times (principal finite-source difference)/delta_u times [I;-X] field part; NOT a numerical PDE inverse; columns not yet multiplied by input weights','all_259_matrix_lower_integers':allL,'all_259_matrix_upper_integers':allU,'xf_principal_intervals':xf_intervals,'signed_source_gap_bound':b5['source_gap']['du'],'all259_rows':rows,'principal_channel_upper':h.show(val),'strict_gates':gates,'all_listed_gates_pass':all(gates.values()),'full_physical_Schur_certified':False,'root_transfer_included':False,'new_physical_zero':False,'local_RH_action':'NONE','independent_audit':'NOT_RUN','publish_status':'PUBLISH_PENDING'}
    (out/'principal_source_certificate.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
    print('PRINCIPAL_SOURCE_CHANNEL',h.show(val)['decimal_display']);print('GATES',gates)
    if not all(gates.values()):raise ArithmeticError('principal budget failed')
if __name__=='__main__':main()
