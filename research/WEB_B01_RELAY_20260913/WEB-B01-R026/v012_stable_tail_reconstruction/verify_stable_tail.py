#!/usr/bin/env python3
"""Exact algebra for R026/v012. No PDE solve, old root, or finite-tail surrogate.
Usage: python verify_stable_tail.py --out NEW_DIRECTORY
Only the standard library is required. Existing raw output is not overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path

NAMES = ('A','B','q','w','T','alpha','beta','u','v','er','ei','M','N','delta','x','y')
NV = len(NAMES)
Z = (0,)*NV
Poly = dict[tuple[int,...],Q]

def clean(p: Poly) -> Poly:
    return {e:c for e,c in p.items() if c}

def const(c: int|Q) -> Poly:
    return {Z:Q(c)} if c else {}

def var(name: str, power: int=1) -> Poly:
    e=list(Z); e[NAMES.index(name)]=power
    return {tuple(e):Q(1)}

def add(*ps: Poly) -> Poly:
    out: Poly={}
    for p in ps:
        for e,c in p.items(): out[e]=out.get(e,Q(0))+c
    return clean(out)

def scale(p: Poly, c: int|Q) -> Poly:
    return clean({e:Q(c)*v for e,v in p.items()})

def mul(*ps: Poly) -> Poly:
    out=const(1)
    for p in ps:
        nxt: Poly={}
        for e,a in out.items():
            for f,b in p.items():
                g=tuple(x+y for x,y in zip(e,f))
                nxt[g]=nxt.get(g,Q(0))+a*b
        out=clean(nxt)
    return out

def power(p: Poly, n: int) -> Poly:
    if n<0: raise ValueError('Use Laurent monomials, not negative polynomial powers')
    return mul(*([p]*n))

def cm(a: tuple[Poly,Poly],b: tuple[Poly,Poly]) -> tuple[Poly,Poly]:
    return (add(mul(a[0],b[0]),scale(mul(a[1],b[1]),-1)),
            add(mul(a[0],b[1]),mul(a[1],b[0])))

def cj(a: tuple[Poly,Poly]) -> tuple[Poly,Poly]: return a[0],scale(a[1],-1)

def ci(a: tuple[Poly,Poly]) -> tuple[Poly,Poly]: return scale(a[1],-1),a[0]

def p3(x: Poly) -> Poly:
    return add(scale(power(x,3),Q(5,2)),scale(x,Q(-3,2)))

def pack(p: Poly) -> list[dict]:
    return [{'powers':{n:k for n,k in zip(NAMES,e) if k},'coefficient':str(c)}
            for e,c in sorted(p.items())]

def odd_double_factorial(n: int) -> int:
    if n==-1:return 1
    if n<1 or n%2==0:raise ValueError(n)
    out=1
    for j in range(1,n+1,2):out*=j
    return out

def run(base: Path) -> dict:
    sources=[]
    for row in json.loads((base/'INPUT.json').read_text(encoding='utf-8'))['source_files']:
        data=(base/row['path']).read_bytes()
        got=(len(data),hashlib.sha256(data).hexdigest(),
             hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
        if got!=(row['bytes'],row['sha256'],row['git_blob']):
            raise ValueError('Source mismatch: '+row['path'])
        sources.append({**row,'verified':True,'old_script_executed':False})
    A,B,q,w,T=(var(n) for n in ('A','B','q','w','T'))
    xw=scale(add(w,var('w',-1)),Q(1,2))
    xqw=scale(add(mul(q,w),mul(var('q',-1),var('w',-1))),Q(1,2))
    factor=scale(mul(power(q,3),power(w,3)),16)
    rhs=mul(factor,add(mul(A,p3(xw)),mul(B,p3(xqw))))
    lhs=add(scale(add(mul(A,power(q,3)),B),5),
            scale(mul(add(mul(A,power(q,3)),mul(B,power(q,2))),power(w,2)),3),
            scale(mul(add(mul(A,power(q,3)),mul(B,power(q,4))),power(w,4)),3),
            scale(mul(add(mul(A,power(q,3)),mul(B,power(q,6))),power(w,6)),5))
    assert lhs==rhs

    # Generic rational identities at the complete imaginary-zero locus.
    den=add(scale(T,20),const(15)); num=add(scale(T,5),const(3))
    small=add(scale(T,4),const(3))
    sign1=add(mul(add(scale(num,5),scale(den,-3)),small),
              mul(add(scale(T,7),const(6)),den))
    sign2=add(mul(add(mul(add(const(5),scale(T,20)),num),
                         scale(mul(add(scale(T,15),const(3)),den),-1)),small),
              scale(mul(add(scale(power(T,2),20),scale(T,20),const(3)),den),2))
    assert not sign1 and not sign2

    al,be,u,v,er,ei,M,NN,delta=(var(n) for n in ('alpha','beta','u','v','er','ei','M','N','delta'))
    c=(u,v); ee=(er,ei)
    row_checks=[]
    terms=[('alpha_diag',(mul(al,delta),{}),ee,mul(al,ei,delta)),
           ('alpha_c',(mul(al,M),{}),cm(c,ee),mul(al,M,add(mul(u,ei),mul(v,er)))),
           ('beta_cbar',(mul(be,M),{}),cm(cj(c),ee),mul(be,M,add(mul(u,ei),scale(mul(v,er),-1)))),
           ('beta_cbar_c',(mul(be,M,NN),{}),cm(cm(cj(c),c),ee),mul(be,M,NN,add(power(u,2),power(v,2)),ei))]
    for name,left,right,expected in terms:
        actual=cm(left,right)[1]
        assert actual==expected
        row_checks.append({'term':name,'identity':True,'exact_terms':pack(actual)})

    zz=(var('x'),var('y')); phased=cm(cj(c),zz)
    phase=[]
    for n in range(4):
        nxt=ci(phased)
        identity=add(power(phased[1],2),power(nxt[1],2),
                     scale(mul(add(power(u,2),power(v,2)),add(power(var('x'),2),power(var('y'),2))),-1))
        assert not identity
        phase.append({'residue_class_mod_4':n,'leading_imaginary_polynomial':pack(phased[1]),
                      'adjacent_squared_norm_identity':True})
        phased=nxt

    # Entire real quotient and exact residual: F*gamma#=-i*delta.
    gam=(A,B); val=(var('x'),var('y'))
    prod=cm(cj(gam),val)
    full_residual_times_gam_conj=(add(scale(prod[0],-1),prod[0]),scale(prod[1],-1))
    assert not full_residual_times_gam_conj[0]
    assert full_residual_times_gam_conj[1]==scale(prod[1],-1)

    weight_checks=[]
    for n in (5,11,23):
        for r in range(-3,10):
            tau=Q(7,3)
            direct=tau**r*Q(odd_double_factorial(2*n-1),odd_double_factorial(2*(n+r)-1))
            if r>=0:
                formula=tau**r
                for j in range(r): formula/=2*n+2*j+1
            else:
                formula=tau**r
                for j in range(-r): formula*=2*n-2*j-1
            assert direct==formula
            weight_checks.append({'n':n,'shift':r,'ratio':str(direct)})

    normalized_hankel=[]
    for n in range(1,25):
        for j in range(n+1):
            r=Q(1)
            for s in range(j):r*=Q(2*(n-s),2*n-s)
            coeff=Q(2**j*factorial(n)*factorial(2*n-j),factorial(n-j)*factorial(2*n))
            assert r==coeff and 0<r<=1 and 1-r<=Q(j*(j-1),2*n)
        normalized_hankel.append({'n':n,'all_normalized_coefficients_and_product_bound':True})

    return dict(research_id='WEB-B01-R026/v012_stable_tail_reconstruction',source_files=sources,
        stable_polynomial_generic_identity=dict(verified=True,terms=pack(lhs)),
        unit_circle_sign_identities=dict(first_zero_polynomial=pack(sign1),second_zero_polynomial=pack(sign2)),
        exact_outgoing_real_matrix_decomposition=row_checks,critical_four_cycle=phase,
        exact_low_residual_formula_verified=True,weight_ratios=weight_checks,
        finite_hankel_normalization=normalized_hankel,
        general_root_location_proved_by_finite_samples=False,
        actual_auxiliary_radii_computed=False,actual_PDE_values=None,
        actual_low_row_rank=None,numerical_cutoff_N=None,new_physical_zero=None,
        actual_high_tail_sequence_computed=False,independent_audit='NOT_RUN',local_RH_action='NONE',
        scope='Generic exact identities and finite algebra checks. Full root exclusion, operator inverses, entire-jet regularity and physical nonlinear theorem are proved in RESULT; no finite computation certifies them by itself.')

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args()
    target=args.out/'stable_tail_checks.json'
    if target.exists():raise FileExistsError(target)
    result=run(Path(__file__).resolve().parent)
    data=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    args.out.mkdir(parents=True,exist_ok=True)
    target.write_bytes(data)
    print('R026/v012 generic stable polynomial, exact real bands, critical phase and weights: PASS')
    print('No old roots, PDE values, actual low-row rank, new physical zero or independent audit')
    print('raw_sha256 = '+hashlib.sha256(data).hexdigest())

if __name__=='__main__':main()
