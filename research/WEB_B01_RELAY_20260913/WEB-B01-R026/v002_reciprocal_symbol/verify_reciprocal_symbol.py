#!/usr/bin/env python3
"""Exact local jet checks for R026/v002; NOT a physical field certification.
Run: python verify_reciprocal_symbol.py --out NEW_DIRECTORY
Uses only the Python standard library. Existing raw output is never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

ORDER = 7
Series = list[Q]

def zero() -> Series: return [Q(0)] * (ORDER + 1)
def const(c: Q | int) -> Series:
    p = zero(); p[0] = Q(c); return p
def variable() -> Series:
    p = zero(); p[1] = Q(1); return p
def add(a: Series, b: Series) -> Series: return [x+y for x,y in zip(a,b)]
def scale(a: Series, c: Q | int) -> Series: return [Q(c)*x for x in a]
def mul(a: Series, b: Series) -> Series:
    return [sum((a[j]*b[n-j] for j in range(n+1)), Q(0)) for n in range(ORDER+1)]
def power(a: Series, n: int) -> Series:
    r=const(1)
    for _ in range(n): r=mul(r,a)
    return r
def inv(a: Series) -> Series:
    if not a[0]: raise ZeroDivisionError('Only analytic units are divided.')
    b=zero(); b[0]=1/a[0]
    for n in range(1,ORDER+1):
        b[n]=-sum((a[j]*b[n-j] for j in range(1,n+1)),Q(0))/a[0]
    return b
def comp(a: Series,b: Series) -> Series:
    if b[0]: raise ValueError('Composition requires a zero-centered inner series.')
    r=zero()
    for x in reversed(a): r=add(mul(r,b),const(x))
    return r
def revert(a: Series) -> Series:
    if a[0] or not a[1]: raise ValueError('Inverse jet requires a simple zero.')
    b=zero()
    for n in range(1,ORDER+1):
        target=Q(1) if n==1 else Q(0)
        b[n]=(target-comp(a,b)[n])/a[1]
    assert comp(a,b)==variable()
    return b
def pack(a: Series) -> dict[str,str]: return {str(n):str(c) for n,c in enumerate(a) if c}
def valuation(a: Series) -> int | None:
    return next((n for n,x in enumerate(a) if x),None)

def run(base: Path) -> dict:
    source=[]
    for row in json.loads((base/'INPUT.json').read_text())['source_files']:
        b=(base/row['path']).read_bytes()
        sha=hashlib.sha256(b).hexdigest()
        git=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if (len(b),sha,git)!=(row['bytes'],row['sha256'],row['git_blob']):
            raise ValueError('Frozen source mismatch: '+row['path'])
        source.append({**row,'verified':True,'executed':False})
    cases=[]
    for eps in (-1,1):
        for r0 in (Q(1),Q(3,2),Q(7,3)):
            for r1 in (Q(-2,5),Q(0),Q(1,3)):
                # w=eps+t; mu=x(w), R expanded at mu=eps.
                w=add(const(eps),variable())
                mu=scale(add(w,inv(w)),Q(1,2))
                dm=add(mu,const(-eps))
                radial=add(add(const(r0),scale(dm,r1)),scale(power(dm,2),Q(2,7)))
                phi=mul(w,inv(radial))
                centered=add(phi,const(-Q(eps)/r0))
                wi=revert(centered)
                Psi=comp(mu,wi)
                C=3*(r1-eps*r0)
                assert Psi[0]==eps and Psi[1]==0
                assert 2*Psi[2]==eps*r0*r0
                assert 6*Psi[3]==3*r0*r0*(eps*r1-r0)
                assert 6*Psi[3]==C*2*Psi[2]
                # Geometric involution I(zeta)=Phi(1/w(zeta)).
                w_of=add(const(eps),wi)
                minus_sheet=add(inv(w_of),const(-eps))
                I=add(comp(phi,minus_sheet),const(-Q(eps)/r0))
                assert I[1]==-1 and I[2]==eps*r0-r1
                assert comp(I,I)==variable()
                assert comp(Psi,I)==Psi
                # Every analytic phase function of Psi has the required jet.
                U=add(Psi,const(-eps))
                H=add(add(const(1),scale(U,3)),scale(power(U,2),2))
                assert H[1]==0 and 6*H[3]-C*2*H[2]==0
                wrong=6*H[3]-(-3*eps*r0)*2*H[2]
                if r1: assert wrong != 0
                # First jet alone is not enough: abstract germ, NOT a PDE field.
                test=add(const(1),power(variable(),2))
                cubic_gap=6*test[3]-C*2*test[2]
                assert test[1]==0 and cubic_gap!=0
                cases.append({'epsilon':eps,'R_at_axis':str(r0),'Rprime_at_axis':str(r1),
                    'Psi_jet':pack(Psi),'involution_jet':pack(I),
                    'cubic_compatibility_coefficient':str(C),
                    'compatible_composed_phase_jet':pack(H),
                    'omitting_Rprime_term_error':str(wrong),
                    'first_jet_zero_formal_countertest_cubic_gap':str(cubic_gap),
                    'formal_countertest_is_physical':False})
    determinants=[]
    t=variable()
    for m in range(3):
        for n in range(3):
            for aligned in (False,True):
                # A(xi) has zero first derivative; B'(0) transverse to B(0).
                ar=add(const(1),power(t,2))
                ai=add(const(2 if aligned else 0),scale(power(t,2),3))
                br=add(const(1),scale(t,3))
                bi=add(const(2),scale(t,4))
                det=add(mul(ar,bi),scale(mul(ai,br),-1))
                full=mul(power(t,2*m+n),det)
                order=valuation(full)
                assert order==2*m+n+(1 if aligned else 0)
                determinants.append({'inner_common_order':m,'outer_common_order':n,
                    'leading_vectors_aligned':aligned,'Wronskian':str(Q(4)-Q(6)),
                    'exact_determinant_order':order,'bound':2*m+n+1})
    return {'research_id':'WEB-B01-R026/v002_reciprocal_symbol','frozen_sources':source,
       'exact_axis_inverse_and_involution_cases':cases,'deflated_determinant_cases':determinants,
       'source_and_physics':{'original_source_unchanged':True,'new_PDE_field_values':None,
           'unknown_record_jet_nonzero_certified':False,'new_physical_zero_point':None,
           'general_annulus_theorem_checked_by_script':False,
           'relative_index_verified_numerically':False},
       'symbolic_scope':'Finite exact jets verify algebra in RESULT §§4–5; global counting and PDE assertions require the complete proof.',
       'old_scripts_executed':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args(); target=args.out/'reciprocal_symbol_checks.json'
    if target.exists(): raise FileExistsError(target)
    data=run(Path(__file__).resolve().parent)
    raw=(json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    args.out.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    print('R026/v002 exact inverse-axis / involution / deflation algebra: PASS')
    print('Axis cases: 18; deflated determinant cases: 18; formal germs are NOT physical data')
    print('No old solver, no new PDE jet certificate, no independent audit, no local RH')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())
if __name__=='__main__': main()
