#!/usr/bin/env python3
"""Self-contained rational replay of every coupled high-block bound.

CORE_INPUTS.json is an outward hull of inherited author PDE certificates.
This program does NOT independently prove those parent estimates, compute the
finite physical Schur block, or construct a physical zero.
"""
import argparse, hashlib, json
from fractions import Fraction as F
from pathlib import Path
R=Path(__file__).resolve().parents[1]
D=10**60

def up(x):
    x=F(x);return F(-((-x.numerator*D)//x.denominator),D)

def low(x):
    x=F(x);return F((x.numerator*D)//x.denominator,D)

def text(x):
    x=F(x);n=x*D
    if n.denominator!=1: raise ValueError('Non-grid output')
    n=n.numerator
    return ('-' if n<0 else '')+str(abs(n)//D)+'.'+str(abs(n)%D).zfill(60)

def m3(w):return up(F(5,16)*(w**3+w**-3)+F(3,16)*(w+w**-1))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    raw=(R/'CORE_INPUTS.json').read_bytes();p=json.loads(raw)
    assert p['N']==65536 and p['round']==16
    s={k:list(map(F,v)) for k,v in p['source'].items()}
    alL,alU=-s['alpha'][1],-s['alpha'][0];sL,sU=-s['s0'][1],-s['s0'][0]
    aL,aU=s['a'];bL,bU=s['b'];beL,beU=s['beta'];U=max(map(abs,s['u']))
    assert min(aL,alL,sL,beL)>0
    v=F(1,10);A=F('1.0003');B=up(A*bU/aL);d0=low(sL/alU)
    ki=up(alU*m3(A));ko=up(beU*m3(B));d3=low(F(p['cubic_lower'])/(sU*v))
    nu0=up(F(p['cubic_rest'])/F(p['cubic_lower']));ld=up(1/(1-nu0))
    dd=F(p['dplus']);dH=F(p['dH']);sh={};walls={}
    assert 0<nu0<1 and 0<dd<1
    for side,ref in [('inner',A),('outer',B)]:
        w={k:F(x) for k,x in p['walls'][side].items()}
        rho=up(w['dr']/w['ref_lower']);whi=up(ref*(1+rho));mu=up((whi+1/whi)/2)
        assert w['wmin']>1 and w['Rmin']>0
        dmu=up((1+w['wmin']**-2)*ref*rho/2)
        sh[side]=up((F(15,2)*mu**2+F(3,2))*dmu)
        # Includes imaginary part of the even quotient and the full odd tail.
        w['epsI']=up((aU/w['Rmin'])*(w['even']+1)/F(2**512))
        walls[side]=w
    di=up((1+U/v)*F(p['bi'])/sL)
    mi=up(F(p['bi'])/(v*d0)+alU*sh['inner']);assert di<1
    dm=up(F(p['bo'])/v+beU*sh['outer'])
    tr=up(F(p['chi'])*F(p['gprime'])/(alL*v))
    mo=up((dH*ko+(1+dH)*dm+tr+ko*dd)/(1-dd))
    errors={};details={}
    for side,k,dD,dM in [('inner',ki,di,mi),('outer',ko,dH,mo)]:
        w=walls[side];nu,C,e,j=w['nu'],w['C'],w['eps'],w['epsI']
        db=up(1+dD);mb=up(k+dM)
        mx=up(nu*k+(1+nu)*dM);my=up(nu+(1+nu)*dD)
        tx=up(C*(mb*e+(db*alU/v+mb*U/v)*j))
        ty=up(C*(db*e+(db*U/v+mb*(U*U+v*v)/(alL*v))*j))
        ex,ey=up(mx+tx),up(my+ty);errors[side]=(ex,ey)
        details[side]={name:text(x) for name,x in [('D_error',dD),('M_error',dM),
          ('main_X',mx),('main_Y',my),('tail_X',tx),('tail_Y',ty),('full_X',ex),
          ('full_Y',ey),('imaginary_trace_tail',j),('P3_coordinate_shift',sh[side])]}
    ix,iy=errors['inner'];ox,oy=errors['outer']
    ex=up((ix+ox)/d3);ey=up((iy+oy)/d3)
    mat=[[up(ld*ex),up(ld*ey)],[up(ix+ki*ld*ex),up(iy+ki*ld*ey)]]
    th=up(max(map(sum,mat)));base=up(max(ld,1+ki*ld));inv=up(base/(1-th))
    assert th<F('.762') and inv<F('5.05')
    out={'campaign_round':16,'N':65536,'arithmetic':'exact Fraction, outward 60-decimal grid',
      'core_input_sha256':hashlib.sha256(raw).hexdigest(),'rows':details,
      'D3_lower':text(d3),'reference_scalar_error_upper':text(nu0),
      'reference_scalar_inverse_upper':text(ld),'reference_block_inverse_upper':text(base),
      'transport_upper':text(tr),'preconditioned_majorant':[[text(x) for x in r] for r in mat],
      'theta_upper':text(th),'coupled_high_inverse_upper':text(inv),
      'inverse_truncation_tail':{str(n):text(up(inv*th**(n+1))) for n in [0,8,32,64,128]},
      'both_acceptance_gates':True,'scope':'complete real coupled high block, stated p=0 product norm',
      'parent_evidence':'inherited author certificates; not independently reviewed',
      'finite_physical_Schur_computed':False,'original_reduced_D_HH_cutoff_certified':False,
      'new_F_zero':False,'independent_audit':'NOT_RUN'}
    (a.out/'core_full_bounds.json').write_text(json.dumps(out,indent=2)+'\n')
    print('theta <',text(th));print('coupled inverse <',text(inv))
    print('PASS. Full finite Schur, reduced geometry high block, and F=0 NOT certified.')
if __name__=='__main__':main()
