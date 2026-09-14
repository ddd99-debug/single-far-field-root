#!/usr/bin/env python3
"""Exact R026/v010 algebra. Not a PDE solver or a numerical limsup certificate.
Run with --out NEW_DIRECTORY. Standard library only; raw files are not overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path


def add(p: dict[int,Q],q: dict[int,Q]) -> dict[int,Q]:
    r=dict(p)
    for n,a in q.items(): r[n]=r.get(n,Q(0))+a
    return {n:a for n,a in r.items() if a}


def scale(p: dict[int,Q],a: Q) -> dict[int,Q]:
    return {n:a*b for n,b in p.items() if a*b}


def integral_shift(p: dict[int,Q],m: int) -> Q:
    return sum((a*Q(2,n+m+1) for n,a in p.items() if (n+m)%2==0),Q(0))


def compositions(n: int):
    if n==0:
        yield ()
    else:
        for j in range(1,n+1):
            for tail in compositions(n-j): yield (j,)+tail


def budget(sig: list[Q]) -> list[Q]:
    b=[Q(0)]
    for n in range(1,len(sig)+1):
        b.append(max(sig[j-1]+b[n-j] for j in range(1,n+1)))
    return b


def run(base: Path) -> dict:
    frozen=[]
    for row in json.loads((base/'INPUT.json').read_text(encoding='utf-8'))['source_files']:
        data=(base/row['path']).read_bytes()
        got=(len(data),hashlib.sha256(data).hexdigest(),
             hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
        expected=(row['bytes'],row['sha256'],row['git_blob'])
        if got!=expected: raise ValueError('Source identity mismatch: '+row['path'])
        frozen.append({**row,'verified':True,'old_script_executed':False})

    # Complete polynomial coefficients, not sampled quadrature.
    ps=[{0:Q(1)},{1:Q(1)}]
    for l in range(1,12):
        raised={n+1:a for n,a in ps[l].items()}
        ps.append(scale(add(scale(raised,Q(2*l+1)),scale(ps[l-1],Q(-l))),Q(1,l+1)))
    moments=[]
    for l,p in enumerate(ps):
        for j in range(5):
            m=l+2*j
            exact=integral_shift(p,m)
            wanted=Q(2**(l+1)*factorial(m)*factorial(l+j),
                     factorial(j)*factorial(2*l+2*j+1))
            assert exact==wanted
            exponential_coefficient=Q(2*l+1,2)*exact/factorial(m)
            moments.append({'ell':l,'power':m,'moment':str(exact),
                            'exp_source_coefficient':str(exponential_coefficient)})
        lead=Q(2*l+1,2)*integral_shift(p,l)/factorial(l)
        assert lead==Q(2**l*factorial(l),factorial(2*l))

    configs=[[Q(0)]*8,[Q(j,3) for j in range(1,9)],
             [Q(1,2),Q(0),Q(5,2),Q(1),Q(0),Q(4),Q(2),Q(1,4)]]
    reports=[]
    inner_cases=outer_cases=0
    for sig in configs:
        b=budget(sig)
        for n in range(1,len(sig)+1):
            brute=max(sum((sig[j-1] for j in comp),Q(0)) for comp in compositions(n))
            assert b[n]==brute
            for m in range(n):
                for comp in compositions(n-m):
                    assert b[m]+sum((sig[j-1] for j in comp),Q(0))<=b[n]
                    inner_cases+=1
                    assert b[m]+sum((b[j] for j in comp),Q(0))<=b[n]
                    outer_cases+=1
        slope=max(sig[j-1]/j for j in range(1,len(sig)+1))
        assert all(b[n]<=n*slope for n in range(len(b)))
        reports.append({'sigma':[str(x) for x in sig],
                        'B':[str(x) for x in b],'max_sigma_over_degree':str(slope)})

    paired=[]
    for a,c,b in ((Q(1),Q(1,2),Q(3)),(Q(2),Q(3,2),Q(5)),(Q(3,4),Q(1,3),Q(2))):
        assert (a/c)*(c/b)==a/b
        assert (a/b)*(b*b/a)==b
        paired.append({'a':str(a),'c':str(c),'b':str(b),
                       'paired_type_multiplier':str(a/b),
                       'necessary_budget':str(b*b/a),'actual_auxiliary_radii':False})

    zero_type=[]
    for n in range(41):
        assert comb(2*n,n)<=4**n
        lhs=Q(1,factorial(n)**2)
        rhs=Q(4**n,factorial(2*n))
        assert lhs<=rhs
        zero_type.append({'n':n,'Taylor_coefficient':str(lhs),'cosh_majorant':str(rhs)})

    return {'research_id':'WEB-B01-R026/v010_entire_type_radiation',
            'source_files':frozen,'exact_Legendre_moments':moments,
            'type_partition_budgets':reports,
            'inner_chain_budget_terms_checked':inner_cases,
            'outer_chain_budget_terms_checked':outer_cases,
            'paired_radius_algebra':paired,'zero_type_series_comparison':zero_type,
            'actual_tail_limsup_computed':False,'actual_new_PDE_values':None,
            'new_physical_zero':None,'complete_nonlinear_continuation_constructed':False,
            'general_theorem_certified_by_finite_checks':False,
            'scope':'Exact normalization and finite combinatorial checks only; all-mode propagation and nonlinear exclusion are proved in RESULT.',
            'old_scripts_executed':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}


def main() -> None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args()
    target=args.out/'type_budget_checks.json'
    if target.exists(): raise FileExistsError(target)
    result=run(Path(__file__).resolve().parent)
    data=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    args.out.mkdir(parents=True,exist_ok=True)
    target.write_bytes(data)
    print('R026/v010 exact Legendre normalization, full finite-order type budgets and zero-type comparison: PASS')
    print('No numerical limsup, actual PDE solve, new zero, old root/second-order solver, RH or independent audit')
    print('raw_sha256 = '+hashlib.sha256(data).hexdigest())

if __name__=='__main__': main()
