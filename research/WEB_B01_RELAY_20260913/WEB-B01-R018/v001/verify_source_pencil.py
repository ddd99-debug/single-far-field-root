#!/usr/bin/env python3
"""Exact NEW source-pencil identities for R018. No numerical PDE data.
Usage: python verify_source_pencil.py --out NEW_DIR [--check-local-inputs]
Standard library only. Existing output is never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

Z = (F(0), F(0))
ONE = (F(1), F(0))
II = (F(0), F(1))
NV = 12

def ga(a,b): return (a[0]+b[0],a[1]+b[1])
def gn(a): return (-a[0],-a[1])
def gc(a): return (a[0],-a[1])
def gm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gs(a,t): return (a[0]*t,a[1]*t)
def norm2(a): return a[0]*a[0]+a[1]*a[1]
def const(a): return {(0,)*NV:a} if a!=Z else {}
def var(j):
    k=[0]*NV;k[j]=1
    return {tuple(k):ONE}
def add(a,b):
    out=dict(a)
    for k,v in b.items():
        out[k]=ga(out.get(k,Z),v)
        if out[k]==Z: del out[k]
    return out
def scale(a,t): return {k:gs(v,t) for k,v in a.items() if gs(v,t)!=Z}
def conj(a): return {k:gc(v) for k,v in a.items()}
def mul(a,b):
    out={}
    for ka,va in a.items():
        for kb,vb in b.items():
            k=tuple(x+y for x,y in zip(ka,kb))
            out[k]=ga(out.get(k,Z),gm(va,vb))
    return {k:v for k,v in out.items() if v!=Z}
def times_i(a): return mul(const(II),a)
def total(items):
    out={}
    for a in items: out=add(out,a)
    return out

def quadratic(v,G):
    return sum((v[i]*G[i][j]*v[j] for i in range(len(v)) for j in range(len(v))),F(0))
def rank(rows):
    if not rows:return 0
    a=[list(row) for row in rows];r=0
    for col in range(len(a[0])):
        pivot=next((j for j in range(r,len(a)) if a[j][col]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r]
        q=a[r][col];a[r]=[x/q for x in a[r]]
        for j in range(len(a)):
            if j!=r and a[j][col]:
                q=a[j][col];a[j]=[x-q*y for x,y in zip(a[j],a[r])]
        r+=1
        if r==len(a):break
    return r

def compute(root:Path,check_inputs:bool):
    # The H entries are FORMAL coefficient-Hermitian variables, not PDE data.
    u,x,y=[var(j) for j in range(3)]
    h00,h11,h22,r01,i01,r02,i02,r12,i12=[var(j) for j in range(3,12)]
    h01=add(r01,times_i(i01));h02=add(r02,times_i(i02));h12=add(r12,times_i(i12))
    H=[[h00,h01,h02],[conj(h01),h11,h12],[conj(h02),conj(h12),h22]]
    v=F(1,10)
    c=[const(ONE),add(u,const((F(0),v))),add(x,times_i(y))]
    direct=total(mul(mul(conj(c[i]),H[i][j]),c[j]) for i in range(3) for j in range(3))
    features=[add(add(h00,scale(i01,-2*v)),scale(h11,v*v)),scale(r01,2),h11,
              add(scale(r02,2),scale(i12,2*v)),add(scale(i02,-2),scale(r12,2*v)),
              scale(r12,2),scale(i12,-2),h22]
    lift=[const(ONE),u,mul(u,u),x,y,mul(u,x),mul(u,y),add(mul(x,x),mul(y,y))]
    lifted=total(mul(a,b) for a,b in zip(features,lift))
    assert direct==lifted
    assert all(value[1]==0 for value in direct.values())

    # Exact Parseval on finite Laurent FUNCTIONS used solely as an identity test.
    coeff={n:[F(((i+2)*(n+6))%11-5,i+2) for i in range(8)] for n in range(-4,5)}
    r=F(3,2)
    G=[[sum((r**(2*n)*row[i]*row[j] for n,row in coeff.items()),F(0))
        for j in range(8)] for i in range(8)]
    gram_cases=[]
    for u0,x0,y0 in [(F(0),F(0),F(0)),(F(2,7),F(-3,5),F(4,9)),(F(-2),F(1),F(3))]:
        vec=[F(1),u0,u0*u0,x0,y0,u0*x0,u0*y0,x0*x0+y0*y0]
        directnorm=sum((r**(2*n)*sum((row[i]*vec[i] for i in range(8)),F(0))**2 for n,row in coeff.items()),F(0))
        assert quadratic(vec,G)==directnorm>=0
        tails=[]
        for N in range(5):
            GN=[[sum((r**(2*n)*row[i]*row[j] for n,row in coeff.items() if abs(n)<=N),F(0))
                 for j in range(8)] for i in range(8)]
            low=quadratic(vec,GN);assert low<=directnorm
            tails.append({'N':N,'partial_norm_square':str(low),'omitted_nonnegative':str(directnorm-low)})
        gram_cases.append({'lambda':[str(u0),str(x0),str(y0)],'full_norm_square':str(directnorm),'partial_bounds':tails})
    ranks=[{'N':N,'rank':rank([row for n,row in coeff.items() if abs(n)<=N])} for N in range(5)]

    # Full source-equation algebra. These numbers are NOT actual response data.
    alpha=(F(1),F(2)); beta=(F(-2),F(1))
    source_tests=[]
    for u0 in (F(-1),F(0),F(3,7)):
        z=gn(ga(alpha,gm((u0,v),beta)))
        residual=ga(ga(alpha,gm((u0,v),beta)),z)
        assert residual==Z
        wrong=ga(residual,(F(1,11),F(0)))
        assert norm2(wrong)==F(1,121)>0
        source_tests.append({'u':str(u0),'z':[str(a) for a in z],'full_linear_residual':[str(a) for a in residual],
                             'altered_z_residual_norm_square':str(norm2(wrong))})

    # Vector-valued polynomials: coefficients in basis (1,w,w^-1).
    examples=[('two_distinct',[[F(-2),F(-2),F(0)],[F(1),F(1),F(0)],[F(1),F(1),F(0)]],[-2,1]),
              ('one_double',[[F(1),F(2),F(0)],[F(-2),F(-4),F(0)],[F(1),F(2),F(0)]],[1]),
              ('one_simple_rank_two',[[F(-1),F(1),F(0)],[F(1),F(-2),F(0)],[F(0),F(1),F(0)]],[1]),
              ('none_rank_three',[[F(1),F(0),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(1)]],[]),
              ('identical_fiber',[[F(0)]*3 for _ in range(3)],[])]
    pencils=[]
    for name,ds,zeros in examples:
        out=[]
        for t0 in zeros:
            t=F(t0)
            assert all(ds[0][j]+t*ds[1][j]+t*t*ds[2][j]==0 for j in range(3))
            deriv=[ds[1][j]+2*t*ds[2][j] for j in range(3)]
            order=1 if any(deriv) else 2
            assert order==1 or any(ds[2])
            for eps in (F(1,13),F(-1,17)):
                left=[ds[0][j]+(t+eps)*ds[1][j]+(t+eps)**2*ds[2][j] for j in range(3)]
                right=[eps*(deriv[j]+eps*ds[2][j]) for j in range(3)] if order==1 else [eps**2*ds[2][j] for j in range(3)]
                assert left==right
            out.append({'tau':str(t),'order':order,'K_at_tau':[str(a) for a in (deriv if order==1 else ds[2])]})
        pencils.append({'name':name,'coefficients':[[str(a) for a in row] for row in ds],
                        'coefficient_rank':rank(ds),'prescribed_roots_and_factorization':out,
                        'is_actual_source_pencil':False})

    # Actual spherical FORMULA reused as a symbolic expression, no old sphere solve.
    uu,tt,alphaP,betaP,gammaP,P,Q=[var(j) for j in range(7)]
    zz=add(uu,times_i(tt))
    aa=mul(gammaP,add(const(ONE),mul(zz,P)))
    bb=add(alphaP,mul(betaP,mul(zz,Q)))
    detformula=mul(const((F(0),F(-1,2))),add(mul(conj(aa),bb),scale(mul(aa,conj(bb)),-1)))
    expected=mul(mul(gammaP,tt),add(mul(betaP,Q),scale(mul(alphaP,P),-1)))
    assert detformula==expected

    # The R018 tail majorant is a complete geometric series, not a PDE bound.
    q=F(1,4);N=3;Mi=F(5,2);Mj=F(7,3)
    bound=2*Mi*Mj*q**(N+1)/(1-q)
    finite=2*Mi*Mj*sum((q**n for n in range(N+1,20)),F(0))
    remainder=2*Mi*Mj*q**20/(1-q)
    assert finite+remainder==bound

    inputs=[]
    if check_inputs:
        spec=json.loads((Path(__file__).parent/'INPUT.json').read_text(encoding='utf-8'))
        for item in spec['local_byte_dependencies']:
            data=(root/item['path']).read_bytes()
            if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:
                raise ValueError('Input byte mismatch: '+item['path'])
            inputs.append({**item,'verified':True,'executed':False})
    return {'research_id':'WEB-B01-R018/v001',
            'scope':'New exact algebra only; no entries of the ACTUAL PDE Gram matrices T or G were computed',
            'eight_monomial_identity':{'lift':['1','u','u^2','x','y','u*x','u*y','x^2+y^2'],
                'formal_variables':12,'expanded_nonzero_terms':len(direct),'difference':{},
                'imaginary_part':{},'fixed_v':str(v)},
            'parseval_gram_model':{'circle_radius':str(r),'is_PDE_data':False,'ranks':ranks,'cases':gram_cases},
            'complete_source_line_model':{'is_PDE_data':False,'cases':source_tests},
            'vector_quadratic_cases':pencils,
            'same_circle_bound_model':{'K_tau':'5+w','r':2,'kappa_lower_bound':3,'K_variation':'(t-tau)/w',
                'delta':1,'K_lower_bound_on_delta':str(F(5,2)),
                'scalar_parameter_factor_circle_winding':0,'actual_circle_certified':False},
            'infinite_tail_identity':{'q_equals_exp_minus_2delta':str(q),'N':N,'bound':str(bound),
                                      'finite_part_plus_exact_tail':str(finite+remainder)},
            'reused_physical_formula':{'new_polynomial_difference':{},
                'formula':'D_t=gamma*t*(beta*P3(x_H)-alpha*P3(x_sigma))',
                'test_has_original_fixed_v':False,'test_has_nonzero_plane':False,
                'old_radial_or_symbol_solver_run':False},
            'local_input_hash_checks':inputs,'actual_T_or_G_values':None,
            'actual_original_affine_fiber_constructed':False,
            'universal_identity_symbol_exclusion':'NOT_PROVED',
            'matched_domain_at_unknown_limit':'NOT_PROVED',
            'old_solvers':'NOT_RUN','PDE_discretization':'NOT_RUN',
            'independent_audit':'NOT_RUN','local_rh_action':'NONE'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--check-local-inputs',action='store_true')
    a=p.parse_args(); dest=a.out/'source_pencil_checks.json'
    if dest.exists():raise FileExistsError(str(dest))
    result=compute(Path(__file__).resolve().parents[2],a.check_local_inputs)
    data=(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode()
    a.out.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
    print('R018 new exact structural checks: PASS')
    print('Complete eight-monomial formal expansion: EXACT')
    print('Parseval/source-line/vector-polynomial checks: EXACT MODELS, NOT PDE DATA')
    print('Actual PDE Gram computation / old solvers / independent audit / RH: NONE / NOT_RUN / NOT_RUN / NONE')
    print('raw_sha256 = '+hashlib.sha256(data).hexdigest())

if __name__=='__main__':main()
