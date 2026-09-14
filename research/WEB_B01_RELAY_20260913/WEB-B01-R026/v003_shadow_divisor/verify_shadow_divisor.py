#!/usr/bin/env python3
"""Exact R026/v003 phase-count and common-factor checks, NOT a PDE certificate.
Usage: python verify_shadow_divisor.py --out NEW_DIRECTORY
Python standard library only. Existing outputs are never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

C = tuple[F, F]
Poly = dict[int, C]
Z: C = (F(0), F(0))
ONE: C = (F(1), F(0))
I: C = (F(0), F(1))

def ca(a: C, b: C) -> C: return a[0] + b[0], a[1] + b[1]
def cn(a: C) -> C: return -a[0], -a[1]
def cm(a: C, b: C) -> C: return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def ci(a: C) -> C:
    d=a[0]*a[0]+a[1]*a[1]
    if not d: raise ZeroDivisionError('zero Gaussian rational')
    return a[0]/d, -a[1]/d

def clean(p: Poly) -> Poly: return {n:c for n,c in p.items() if c != Z}
def add(a: Poly,b: Poly) -> Poly:
    p=dict(a)
    for n,c in b.items(): p[n]=ca(p.get(n,Z),c)
    return clean(p)
def scale(p: Poly,c: C) -> Poly: return clean({n:cm(v,c) for n,v in p.items()})
def sub(a: Poly,b: Poly) -> Poly: return add(a,scale(b,(-F(1),F(0))))
def mul(a: Poly,b: Poly) -> Poly:
    p: Poly={}
    for n,c in a.items():
        for m,d in b.items(): p[n+m]=ca(p.get(n+m,Z),cm(c,d))
    return clean(p)
def der(p: Poly) -> Poly: return clean({n-1:(F(n)*a,F(n)*b) for n,(a,b) in p.items() if n})
def sharp(p: Poly) -> Poly: return {n:(a,-b) for n,(a,b) in p.items()}
def powp(p: Poly,n: int) -> Poly:
    r={0:ONE}
    for _ in range(n): r=mul(r,p)
    return r
def evaluate(p: Poly,z: C) -> C:
    out=Z
    for n in range(max(p,default=0),-1,-1): out=ca(cm(out,z),p.get(n,Z))
    return out
def divide(a: Poly,b: Poly) -> tuple[Poly,Poly]:
    if not b: raise ZeroDivisionError('zero polynomial')
    q: Poly={}; r=dict(a); nb=max(b)
    while r and max(r)>=nb:
        nr=max(r); c=cm(r[nr],ci(b[nb])); t={nr-nb:c}
        q=add(q,t); r=sub(r,mul(t,b))
    return q,r
def gcd(a: Poly,b: Poly) -> Poly:
    while b: _,r=divide(a,b);a,b=b,r
    return scale(a,ci(a[max(a)])) if a else {}
def pack(p: Poly) -> dict[str,list[str]]: return {str(n):[str(a),str(b)] for n,(a,b) in sorted(p.items())}
def dn(p: Poly,q: Poly) -> Poly: return sub(mul(der(p),q),mul(p,der(q)))

def run(base: Path) -> dict:
    frozen=[]
    for row in json.loads((base/'INPUT.json').read_text(encoding='utf-8'))['source_files']:
        raw=(base/row['path']).read_bytes()
        sh=hashlib.sha256(raw).hexdigest()
        git=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        if (len(raw),sh,git)!=(row['bytes'],row['sha256'],row['git_blob']):
            raise ValueError('Frozen source mismatch: '+row['path'])
        frozen.append({**row,'verified':True,'executed':False})
    v={1:ONE}; one={0:ONE}
    cases=[]
    data=[
        ('one_positive_excess_zero',{0:ONE,1:I},{0:I,1:(F(2),F(0)),2:I},1,0),
        ('two_positive_excess_zeros',{0:(F(1,4),F(0)),1:(F(0),F(1,2)),2:ONE},
          {0:ONE,1:I,2:(F(3),F(0)),3:I,4:ONE},2,2)]
    for name,a,P,nu,r in data:
        Q=sharp(P); degree=max(P)
        assert gcd(P,Q)==one
        assert P=={degree-n:c for n,c in P.items()}
        # Evaluate the exact composition a(x(z)), cleared by (2z)^deg(a).
        da=max(a); xnum=add(powp(v,2),one); xden=scale(v,(F(2),F(0)))
        composition: Poly={}
        for n,c in a.items():
            composition=add(composition,scale(mul(powp(xnum,n),powp(xden,da-n)),c))
        rat=cm(composition[max(composition)],ci(P[max(P)]))
        assert composition==scale(P,rat)
        derivative=dn(P,Q)
        factor=sub(powp(v,2),one)
        if nu==2: factor=mul(factor,add(add(powp(v,4),powp(v,2)),one))
        mult=cm(derivative[max(derivative)],ci(factor[max(factor)]))
        assert derivative==scale(factor,mult)
        assert gcd(factor,der(factor))==one
        assert max(derivative)==4*nu-2==2*r+2
        W=scale(sub(mul(sharp(a),der(a)),mul(a,der(sharp(a)))),(F(0),F(-1,2)))
        if nu==1: assert W==one
        else:
            assert W=={0:(F(1,8),F(0)),2:(F(-1,2),F(0))}
            assert evaluate(W,(F(1,2),F(0)))==Z==evaluate(W,(F(-1,2),F(0)))
            assert evaluate(P,I)!=Z and evaluate(P,cn(I))!=Z
        cases.append({'name':name,'inner_test_function':pack(a),'P':pack(P),'Q':pack(Q),
            'gcd_P_Q':pack(gcd(P,Q)),'composition_clearance_factor':[str(t) for t in rat],
            'complete_derivative_numerator':pack(derivative),'derivative_factor':pack(factor),
            'factor_multiplier':[str(t) for t in mult],'inner_Wronskian':pack(W),
            'nu':nu,'r_inner':r,'boundary_critical_count':2*r+2,
            'bound_4nu_minus_2':4*nu-2,'equality_in_r_le_2nu_minus_2':True,
            'unit_circle_root_count_is_from_exact_factorization':True,
            'inside_zero_count_requires_analytic_argument_in_RESULT':True,
            'is_a_physical_Helmholtz_record':False})
    common=[]; a={0:ONE,1:I}
    for m in (1,2,3,5):
        h=powp(v,m);b=mul(h,a)
        assert dn(b,sharp(b))==mul(powp(h,2),dn(a,sharp(a)))
        assert gcd(b,sharp(b))==h
        common.append({'real_common_order':m,'raw_Wronskian_spurious_zero_order':2*m,
            'reduced_phase_stationary_order_at_zero':0,'full_identity_verified':True})
    return {'research_id':'WEB-B01-R026/v003_shadow_divisor','frozen_sources':frozen,
        'exact_rational_boundary_models':cases,'common_real_factor_checks':common,
        'scope':'Only exact polynomial identities and source bytes. Global shadow/PDE assertions are in RESULT.',
        'new_actual_field_values':None,'actual_divisor_certificate':None,
        'actual_inner_phase_count':None,'new_physical_zero':None,
        'general_theorem_certified_by_script':False,'old_scripts_executed':False,
        'independent_audit':'NOT_RUN','local_RH_action':'NONE'}

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args(); target=args.out/'shadow_divisor_checks.json'
    if target.exists(): raise FileExistsError(target)
    data=run(Path(__file__).resolve().parent)
    raw=(json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    args.out.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    print('R026/v003 exact boundary phase degrees and common-zero cancellation: PASS')
    print('Two sharp rational models; four common-factor checks; no physical model claimed')
    print('No PDE value/zero certification, old solver, independent audit, or local RH')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())
if __name__=='__main__':main()
