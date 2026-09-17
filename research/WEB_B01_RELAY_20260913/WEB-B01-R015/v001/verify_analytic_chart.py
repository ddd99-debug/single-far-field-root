#!/usr/bin/env python3
"""Exact structural checks for R015; not a PDE solver or an analytic theorem validator.

Usage: python verify_analytic_chart.py --out NEW_DIRECTORY [--check-local-inputs]
Only Python's standard library is used. Existing outputs are never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

G = tuple[F, F]
def add(a:G,b:G)->G:return (a[0]+b[0],a[1]+b[1])
def neg(a:G)->G:return (-a[0],-a[1])
def sub(a:G,b:G)->G:return add(a,neg(b))
def mul(a:G,b:G)->G:return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a:G)->G:return (a[0],-a[1])
def scale(a:G,t:F)->G:return (a[0]*t,a[1]*t)
def pack(a:G)->dict[str,str]:return {"real":str(a[0]),"imag":str(a[1])}
I:G=(F(0),F(1)); ZERO:G=(F(0),F(0))

def source(lam:tuple[G,G,G], reflected:bool)->G:
    a:G=(F(1),F(2)); b:G=(F(-2),F(1)); p:G=(F(2),F(-3))
    u,x,y=lam
    if reflected:
        return add(add(conj(a),mul(sub(u,scale(I,F(1,10))),conj(b))),mul(sub(x,mul(I,y)),conj(p)))
    return add(add(a,mul(add(u,scale(I,F(1,10))),b)),mul(add(x,mul(I,y)),p))

def checks(root:Path,check_inputs:bool)->dict:
    paired=[]
    cases=[((F(2),F(0)),(F(3),F(0)),(F(1),F(0))),
           ((F(2),F(1)),(F(3),F(-2)),(F(1),F(3)))]
    for lam in cases:
        plus=source(lam,False); minus=source(lam,True)
        assert minus==conj(source(tuple(conj(x) for x in lam),False))
        # For complexified parameters, minus is a reflected analytic function,
        # not pointwise conjugation of the same plus value.
        is_real=all(x[1]==0 for x in lam)
        assert (minus==conj(plus))==is_real
        vr=scale(add(plus,minus),F(1,2))
        vi=mul(scale(sub(plus,minus),F(1,2)),neg(I))
        assert add(vr,mul(I,vi))==plus
        assert sub(vr,mul(I,vi))==minus
        paired.append({"lambda":[pack(x) for x in lam],"plus":pack(plus),"minus":pack(minus),
                       "real_parameters":is_real,"ordinary_same_point_conjugate":minus==conj(plus),
                       "Schwarz_parameter_reflection":True,"recovered_components":[pack(vr),pack(vi)]})

    hankel=[]; total_coefficients=0
    for ell in (1,2,3,6,12,24):
        a=F(1); rows=[]
        for j in range(ell+1):
            if j:
                t=j-1; a*=F(2*(ell-t),2*ell-t)
            factorial_form=F((2**j)*math.factorial(ell)*math.factorial(2*ell-j),
                             math.factorial(ell-j)*math.factorial(2*ell))
            bound=F(j*(j-1),2*(ell+1))
            assert a==factorial_form
            assert F(0)<=a<=F(1) and F(0)<=1-a<=bound
            # Complete reverse finite polynomial coefficient, before exp(i*r).
            phase:G=((F(1),F(0)),(F(0),F(-1)),(F(-1),F(0)),(F(0),F(1)))[j%4]
            coeff=scale(phase,a/F(math.factorial(j)))
            rows.append({"j":j,"a_lj":str(a),"one_minus_a":str(1-a),
                         "product_defect_upper_bound":str(bound),"reverse_polynomial_coefficient":pack(coeff)})
            total_coefficients+=1
        hankel.append({"ell":ell,"all_reverse_coefficients":rows})

    weights=[]
    for v in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
        a=1-v
        for n in (0,1,7,32):
            e1=n*a-n*a; e2=n*a+n*a
            assert e1==0 and e2==2*n*(1-v)
            weights.append({"v":str(v),"mode":n,"fixed_boundary_Q_exponent":str(e1),
                            "other_boundary_Q_exponent":str(e2)})

    # Dyadic constants here are a symbolic-example normalization. They are NOT
    # certified constants of any physical geometry or parameter box.
    s,d0,c0,k0,beta=34,4,0,0,8
    a0=c0+2*s*d0+4*s; a1=4*s
    bn=lambda n:beta*2**n+a1*n+a0+a1
    majorants=[]
    for n in range(17):
        prod=(n+1)*(n+2)
        assert prod<=2**(2*n+2)
        assert bn(n+1)==2*bn(n)-(a0+a1*n)
        high_exp_lower=bn(n)-k0-s*d0-2*s*(n+1)
        assert high_exp_lower==beta*2**n+2*s*n+c0+s*d0+6*s-k0
        majorants.append({"n":n,"delta_fraction":str(F(1,2**d0*prod)),
                          "B_n":bn(n),"B_next":bn(n+1),"log2_factor_upper_bound":a0+a1*n,
                          "high_increment_negative_log2_lower_bound":high_exp_lower})
    N=17
    partial=sum((F(1,(n+1)*(n+2)) for n in range(N)),F(0))
    assert partial==1-F(1,N+1)
    power=k0-c0-s*d0-6*s-beta
    pref=F(2**power) if power>=0 else F(1,2**(-power))
    total_high_bound=pref/(1-F(1,2**(2*s)))

    inputs=[]
    if check_inputs:
        manifest=json.loads((Path(__file__).resolve().parent/'INPUT.json').read_text(encoding='utf-8'))
        for spec in manifest['local_dependency_files']:
            path=root/spec['path']; data=path.read_bytes()
            digest=hashlib.sha256(data).hexdigest()
            if digest!=spec['sha256'] or len(data)!=spec['bytes']:
                raise ValueError('Input byte mismatch: '+spec['path'])
            inputs.append({**spec,"verified":True,"executed":False})

    return {"research_id":"WEB-B01-R015/v001",
            "scope":"New exact structural identities and recurrence only; no verification of general PDE/holomorphic-scale theorem by finite tests",
            "paired_real_complexification":paired,
            "real_linear_dimension_diagnostic":{"T":"R -> C, h -> h", "real_domain_dimension":1,"real_target_dimension":2,
                  "complexified_map":"C -> C^2, h -> (h,h)","complex_rank":1,"complex_cokernel_dimension":1,
                  "incorrect_single_sector_cokernel_dimension":0},
            "hankel_reverse_coefficients":hankel,"coefficients_checked":total_coefficients,
            "uniform_complex_radial_bound_proof":"RESULT.md (6)-(9), for all modes; finite coefficients above are not a truncation proof",
            "matched_Q_exponent_identities":weights,
            "scale_majorant":{"constants_are_physical":False,"s":s,"d0":d0,"c0":c0,"k0":k0,"beta":beta,
                    "A0":a0,"A1":a1,"records":majorants,
                    "sum_first_17_unit_width_losses":str(partial),"unit_tail":str(F(1,18)),
                    "infinite_high_increment_bound":str(total_high_bound),"all_n_proof":"RESULT.md (17)-(19)"},
            "local_input_hash_checks":inputs,"complex_chart_radius_numeric":None,
            "new_explicit_physical_zero_point":"NOT_CONSTRUCTED","old_solvers_executed":False,
            "PDE_discretization":"NOT_RUN","independent_audit":"NOT_RUN","local_rh_action":"NONE"}

def main()->None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--check-local-inputs',action='store_true')
    args=parser.parse_args()
    dest=args.out/'analytic_chart_checks.json'
    if dest.exists():raise FileExistsError(str(dest))
    root=Path(__file__).resolve().parents[2]
    result=checks(root,args.check_local_inputs)
    args.out.mkdir(parents=True,exist_ok=True)
    data=(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode('utf-8')
    dest.write_bytes(data)
    print('R015 new exact structural checks: PASS')
    print('Hankel reverse coefficients checked: '+str(result['coefficients_checked']))
    print('Matched-Q mode identities: '+str(len(result['matched_Q_exponent_identities'])))
    print('Dyadic recurrence instances: '+str(len(result['scale_majorant']['records'])))
    print('Physical numerical parameter box: NOT_CONSTRUCTED')
    print('Old solvers / independent audit / local RH: NOT_RUN / NOT_RUN / NONE')
    print('raw_sha256 = '+hashlib.sha256(data).hexdigest())
if __name__=='__main__':main()
