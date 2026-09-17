#!/usr/bin/env python3
"""Exact algebra for R026/v011. This is not a scattering solver or a rank certificate.
Run with --out NEW_DIRECTORY. Python 3.10+ standard library only.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

C = tuple[Q, Q]
Poly = dict[int, C]  # Exact complex Laurent polynomial in a real parameter t.
ZERO: C = (Q(0), Q(0))
ONE: C = (Q(1), Q(0))
I: C = (Q(0), Q(1))

def ca(a: C, b: C) -> C: return a[0]+b[0], a[1]+b[1]
def cm(a: C, b: C) -> C: return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def cc(a: C) -> C: return a[0], -a[1]
def clean(p: Poly) -> Poly: return {n:c for n,c in p.items() if c != ZERO}
def mono(n: int=0, a: Q=Q(1), b: Q=Q(0)) -> Poly: return clean({n:(a,b)})
def add(p: Poly, q: Poly) -> Poly:
    ans=dict(p)
    for n,c in q.items(): ans[n]=ca(ans.get(n,ZERO),c)
    return clean(ans)
def scale(p: Poly, c: C) -> Poly: return clean({n:cm(a,c) for n,a in p.items()})
def neg(p: Poly) -> Poly: return scale(p,(-Q(1),Q(0)))
def mul(p: Poly, q: Poly) -> Poly:
    ans: Poly={}
    for n,a in p.items():
        for m,b in q.items(): ans[n+m]=ca(ans.get(n+m,ZERO),cm(a,b))
    return clean(ans)
def conj(p: Poly) -> Poly: return clean({n:cc(a) for n,a in p.items()})
def real(p: Poly) -> Poly: return clean({n:(a[0],Q(0)) for n,a in p.items()})
def psum(items) -> Poly:
    ans: Poly={}
    for p in items: ans=add(ans,p)
    return ans

def vadd(a: list[Poly],b: list[Poly]) -> list[Poly]:
    assert len(a)==len(b)
    return [add(x,y) for x,y in zip(a,b)]
def vmul(p: Poly,v: list[Poly]) -> list[Poly]: return [mul(p,x) for x in v]
def vdot(a: list[Poly],b: list[Poly]) -> Poly:
    return psum(mul(x,conj(y)) for x,y in zip(a,b))
def gram(cols: list[list[Poly]]) -> list[list[Poly]]:
    return [[real(vdot(x,y)) for y in cols] for x in cols]
def det(m: list[list[Poly]]) -> Poly:
    n=len(m); terms=[]
    for perm in itertools.permutations(range(n)):
        inversions=sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        t=mono(0,Q((-1)**inversions))
        for i in range(n): t=mul(t,m[i][perm[i]])
        terms.append(t)
    return psum(terms)
def pack(p: Poly) -> dict:
    return {str(n):[str(c[0]),str(c[1])] for n,c in sorted(p.items())}
def pole(p: Poly) -> int: return max(0,-min(p)) if p else 0

def run(base: Path) -> dict:
    identities=[]
    for row in json.loads((base/'INPUT.json').read_text(encoding='utf-8'))['source_files']:
        data=(base/row['path']).read_bytes()
        actual=(len(data),hashlib.sha256(data).hexdigest(),
                hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
        if actual != (row['bytes'],row['sha256'],row['git_blob']):
            raise ValueError('Frozen source mismatch: '+row['path'])
        identities.append({**row,'verified':True,'old_script_executed':False})

    homogeneous=[]
    for n in range(1,13):
        vcoords=[Q(n,50),Q(n+1,80),Q(n+2,90)]
        ss=sum(x*x for x in vcoords); alpha=(1-ss)/(1+ss)
        c=[alpha]+[2*x/(1+ss) for x in vcoords]
        assert alpha>0 and sum(x*x for x in c)==1
        A=[mono(0,Q(n+j,7),Q(1-j,11)) for j in range(3)]
        B=[mono(0,Q(2*j+1,9),Q(n-j,13)) for j in range(3)]
        W=[mono(0,Q(n+2*j,17),Q(j+1,19)) for j in range(3)]
        f=vadd(A,vmul(mono(0,Q(0),Q(1,10)),B))
        cols=[f,B,W,vmul(mono(0,Q(0),Q(1)),W)]
        kc=[{} for _ in range(3)]
        for cj,col in zip(c,cols): kc=vadd(kc,vmul(mono(0,cj),col))
        lam=[cj/alpha for cj in c[1:]]
        full=vadd(f,vadd(vmul(mono(0,lam[0]),B),vmul(mono(0,lam[1],lam[2]),W)))
        assert kc==vmul(mono(0,alpha),full)
        gg=gram(cols)
        quadratic=psum(scale(gg[i][j],(c[i]*c[j],Q(0))) for i in range(4) for j in range(4))
        assert quadratic==real(vdot(kc,kc))
        homogeneous.append({'case':n,'unit_vector':[str(x) for x in c],
                            'norm_square':pack(quadratic),'fixed_imaginary_ratio':'1/10'})

    diagonal=[]
    for k,m,a,b in ((0,0,0,0),(1,0,1,0),(2,1,1,0),(3,2,1,1),
                     (4,3,5,4),(2,4,0,1),(5,1,2,2),(1,3,0,0)):
        B=[mono(k),{}]; W=[{},mono(m)]
        f=[mono(a),mono(b,Q(1),Q(2))]
        u=mono(a-k,Q(-1)); z=mono(b-m,Q(-1),Q(-2))
        F=vadd(f,vadd(vmul(u,B),vmul(z,W)))
        assert all(not p for p in F)
        cols=[B,W,vmul(mono(0,Q(0),Q(1)),W)]
        gg=gram(cols); nus=sorted([k,m,m]); orders=[]
        for j in range(1,4):
            delta=psum(det([[gg[r][s] for s in inds] for r in inds])
                       for inds in itertools.combinations(range(3),j))
            order=min(delta); assert order==2*sum(nus[:j]);orders.append(order)
        forced=max(0,k-a,m-b)
        assert forced==max(pole(u),pole(z))
        diagonal.append({'column_orders':[k,m,m],'forcing_orders':[a,b,b],
                         'gram_exterior_orders':orders,'forced_pole_order':forced,
                         'u':pack(u),'z':pack(z),'complete_model_residual_zero':True})

    rank_two=[]
    configs=[(0,add(mono(),mono(1,Q(0),Q(1))),mono(0,Q(2))),
             (1,mono(-1,Q(1),Q(1)),mono(-1,Q(2))),
             (2,add(mono(-1),mono(1,Q(0),Q(1))),add(mono(-2),mono())),
             (3,mono(-2,Q(2),Q(-1)),mono(-3,Q(1),Q(2)))]
    ubar=Q(2,25)
    for m,beta,delta in configs:
        W=[mono(m),add(mono(m),mono(m+1))]
        B=vmul(beta,W); A=vmul(delta,W)
        assert all(not x or min(x)>=0 for x in A+B)
        z=neg(add(delta,scale(beta,(ubar,Q(1,10)))))
        F=vadd(A,vadd(vmul(mono(0,ubar,Q(1,10)),B),vmul(z,W)))
        assert all(not p for p in F)
        gg=gram([B,W,vmul(mono(0,Q(0),Q(1)),W)])
        assert not det(gg)
        if pole(z)>0: assert m>0 and all(0 not in p for p in W)
        rank_two.append({'plane_column_order':m,'ubar':str(ubar),'z':pack(z),
                         'z_pole_order':pole(z),'all_source_columns_analytic':True,
                         'complete_model_residual_zero':True})

    # A genuine order increase after analytic column subtraction; denominators cleared.
    p1=[mono(1),{}]; p2=[mono(),mono(1)]
    residual=vadd(vmul(add(mono(),mono(2)),p1),vmul(mono(1,Q(-1)),p2))
    assert residual==[mono(3),mono(2,Q(-1))]
    assert det(gram([p1,p2]))==mono(4)

    # Full normal equations can miss an entire orthogonal residual.
    B=[mono(),{}]; W=[{},mono()]; f=[mono(0,Q(0),Q(1)),{}]
    cols=[B,W,vmul(mono(0,Q(0),Q(1)),W)]
    assert det(gram(cols))==mono()
    assert all(not real(vdot(f,col)) for col in cols)
    assert real(vdot(f,f))==mono()

    # An endpoint zero does not make a punctured-arc source pole removable.
    u=mono(-1,Q(-1)); z0=mono(0,Q(1),Q(2))
    first=add(mono(1),mul(mono(2),u)); assert not first
    return {'research_id':'WEB-B01-R026/v011_source_compactification',
            'source_files':identities,'homogeneous_full_gram':homogeneous,
            'source_normal_form_models':diagonal,'rank_two_fixed_u_models':rank_two,
            'analytic_column_cancellation':{'cleared_residual':[pack(p) for p in residual],
                                           'gram_determinant':pack(mono(4)),'orders':[0,2]},
            'normal_equations_without_full_zero':{'gram_invertible':True,'normal_rhs_zero':True,
                                                  'complete_residual_norm_square':'1'},
            'endpoint_zero_with_forced_pole':{'u':pack(u),'z':pack(z0),
                                             'actual_scattering_realization_claimed':False},
            'actual_PDE_fields_computed':False,'actual_source_rank_computed':False,
            'actual_zero_sequence_supplied_or_constructed':False,
            'general_theorem_proved_by_finite_models':False,
            'scope':'Exact algebra and failure-mode checks only. Analytic geometry, full-field zero selection and source division proofs are in RESULT.',
            'old_scripts_executed':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();target=args.out/'source_compactification_checks.json'
    if target.exists(): raise FileExistsError(target)
    report=run(Path(__file__).resolve().parent)
    data=(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf-8')
    args.out.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    print('R026/v011 exact compactification, source pole and full-residual checks: PASS')
    print('No PDE values, actual source rank, new physical zeros, old solver, RH or independent review')
    print('raw_sha256 = '+hashlib.sha256(data).hexdigest())

if __name__=='__main__': main()
