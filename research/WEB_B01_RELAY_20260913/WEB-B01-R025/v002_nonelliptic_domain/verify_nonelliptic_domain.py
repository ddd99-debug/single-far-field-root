#!/usr/bin/env python3
"""Exact R025/v002 domain-separation checks; no PDE discretization.
Usage: python verify_nonelliptic_domain.py --out NEW_DIRECTORY
"""
from __future__ import annotations
import argparse, hashlib, json
from fractions import Fraction as F
from pathlib import Path

def clean(p): return {n:x for n,x in p.items() if x}
def add(*ps):
    r={}
    for p in ps:
        for n,x in p.items(): r[n]=r.get(n,F(0))+x
    return clean(r)
def scale(p,x): return clean({n:x*y for n,y in p.items()})
def mul(*ps):
    r={0:F(1)}
    for p in ps:
        s={}
        for i,x in r.items():
            for j,y in p.items(): s[i+j]=s.get(i+j,F(0))+x*y
        r=clean(s)
    return r
def der(p): return clean({n-1:n*x for n,x in p.items() if n})
def pa(a,b): return add(a[0],b[0]),add(a[1],b[1])
def ps(a,c): return scale(a[0],c),scale(a[1],c)
def pm(a,b,d): return add(mul(a[0],b[0]),mul(a[1],b[1],d)),add(mul(a[0],b[1]),mul(a[1],b[0]))
def scalar(p): return p,{}

def run(base):
    inputs=json.loads((base/'INPUT.json').read_text())
    bound=[]
    for x in inputs['source_files']:
        b=(base/x['path']).read_bytes()
        sha=hashlib.sha256(b).hexdigest()
        git=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        assert len(b)==x['bytes'] and sha==x['sha256'] and git==x['git_blob']
        bound.append({**x,'verified':True,'executed':False})
    one={0:F(1)}; z={1:F(1)}
    algebra=[]
    for e in (F(0),F(1,10),F(1,4),F(1,2)):
        disc={0:1-e*e,-1:2*e}
        numerator=z,z
        denominator=add(scale(one,2),scale(z,-e))
        residual=pa(pm(scalar(add(one,scale(z,-e/2))),pm(numerator,numerator,disc),disc),
                    ps(pm(scalar(mul(z,denominator)),numerator,disc),-1))
        residual=pa(residual,scalar(scale(mul(z,denominator,denominator),-e/2)))
        assert not residual[0] and not residual[1]
        # Exact rational F'(w) numerator.
        den=add(scale(mul(z,z),e),scale(z,2),scale(one,e))
        num=scale(mul(z,z),2)
        dnum=add(mul(der(num),den),scale(mul(num,der(den)),-1))
        assert dnum==scale(mul(z,add(z,scale(one,e))),4)
        # Full normal metric, variable z now represents mu.
        r=add(one,scale(z,e))
        metric=add(mul(r,r),scale(add(one,scale(mul(z,z),-1)),e*e))
        assert metric==add(scale(one,1+e*e),scale(z,2*e))
        algebra.append({'e':str(e),'quadratic_inverse_residual_real_part':{},
                        'quadratic_inverse_residual_sqrt_part':{},
                        'derivative_numerator':'4*w*(w+e)',
                        'normal_metric_over_A_squared':{str(n):str(x) for n,x in metric.items()}})
    c=F(2,5); exp_tau=F(6,5); e=F(1,2)
    cases=[]
    for A in (F(1),F(11,10)):
        K=A*exp_tau/c
        d=2-e*K
        rad=1-e*e-2*e/K
        assert d>=F(7,20)>0 and rad>=F(5,12)>0
        assert K>1/(1-e) and K<2/(e*(1-e*e))
        cases.append({'A':str(A),'K':str(K),'denominator_modulus_lower_bound':str(d),
                      'sqrt_argument_real_part_lower_bound':str(rad),
                      'unit_circle_image_gap':str(K-1/(1-e)),
                      'normal_metric_boundary_exclusion_gap':str(2/(e*(1-e*e))-K),
                      'auxiliary_sphere_gap':str(A*(1-e)-c)})
    # w=6+sqrt(39), its exact reciprocal and mu.
    qdisc={0:F(39)}
    w=({0:F(6)},{0:F(1)})
    iw=({0:F(-2)},{0:F(1,3)})
    assert pm(w,iw,qdisc)==(one,{})
    mu=ps(pa(w,iw),F(1,2))
    assert mu==({0:F(2)},{0:F(2,3)})
    assert F(39)>36 and F(3)<4
    gap=(F(11,10)-1)*(1-e)
    assert gap==F(1,20)
    return {'research_id':'WEB-B01-R025/v002_nonelliptic_domain','frozen_sources':bound,
            'exact_algebra_cases':algebra,'whole_circle_and_whole_path_budgets':cases,
            'physical_geometry':{'c':str(c),'exp_tau':str(exp_tau),'all_t_wall_gap':str(gap),
                'path':'R_j=A_j*(1+t*mu/2), 0<=t<=1',
                'inverse_branch':'z*(1+sqrt(1-e^2+2e/z))/(2-e*z)',
                'argument_principle_zero_count_R':0,
                'argument_principle_zero_count_normal_metric':0,
                'these_counts_are_justified_in_RESULT_not_numerical_sampling':True},
            'strict_elliptic_domain_obstruction':{
                'R_zero_mu':'-2','zero_free_standard_ellipse_requires':'cosh(H)<2',
                'maximum_inner_unit_phase':'2/A',
                'outer_phase_min_upper_bound':'(2+sqrt(3))/(2*A)<2/A',
                'last_strict_inequality_reduces_to':'3<4',
                'positive_Jordan_endpoint_mu':'2+2*sqrt(39)/3>6',
                'impossibility_is_for_all_standard_H_and_K':True},
            'numerical_PDE_inverse_bound':None,'new_original_source_double_zero_path':False,
            'concurrent_R024_duplicate_core_counted_as_new':False,
            'old_solver_executed':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args(); target=args.out/'nonelliptic_domain_checks.json'
    if target.exists(): raise FileExistsError(target)
    data=run(Path(__file__).resolve().parent)
    raw=(json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    args.out.mkdir(parents=True,exist_ok=True); target.write_bytes(raw)
    print('R025/v002 exact nonelliptic-domain identities and strict margins: PASS')
    print('All-circle budgets: 2 walls; all-path control is analytic monotonicity, not sampling')
    print('Standard ellipse G0/G2 obstruction: exact all-H/all-K proof in RESULT')
    print('No new physical zero, no old solver, no independent audit, no local RH')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())
if __name__=='__main__': main()
