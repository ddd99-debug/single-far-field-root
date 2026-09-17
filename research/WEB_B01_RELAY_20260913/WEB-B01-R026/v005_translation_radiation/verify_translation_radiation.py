#!/usr/bin/env python3
"""Exact R026/v005 source-density and translation algebra, NOT a PDE solver.
Run: python verify_translation_radiation.py --out NEW_DIRECTORY
Standard library only. Existing raw output is never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path

# Gaussian-rational multivariate polynomials. mu,A,B,B0,k,t,du,C are independent.
NAMES = ('mu','A','B','B0','k','t','du','C')
N = len(NAMES)
Cpx = tuple[Q,Q]
Poly = dict[tuple[int,...],Cpx]
ZERO: Cpx=(Q(0),Q(0))
ONE: Cpx=(Q(1),Q(0))
II: Cpx=(Q(0),Q(1))
def ca(a:Cpx,b:Cpx)->Cpx:return a[0]+b[0],a[1]+b[1]
def cm(a:Cpx,b:Cpx)->Cpx:return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cpower(a:Cpx,n:int)->Cpx:
    r=ONE
    for _ in range(n):r=cm(r,a)
    return r
def clean(p:Poly)->Poly:return {m:a for m,a in p.items() if a!=ZERO}
def constant(q:int|Q)->Poly:return {(0,)*N:(Q(q),Q(0))} if q else {}
def var(n:int)->Poly:
    m=[0]*N;m[n]=1;return {tuple(m):ONE}
def add(a:Poly,b:Poly)->Poly:
    p=dict(a)
    for m,c in b.items():p[m]=ca(p.get(m,ZERO),c)
    return clean(p)
def scale(a:Poly,c:Cpx)->Poly:return clean({m:cm(v,c) for m,v in a.items()})
def neg(a:Poly)->Poly:return scale(a,(Q(-1),Q(0)))
def sub(a:Poly,b:Poly)->Poly:return add(a,neg(b))
def mul(a:Poly,b:Poly)->Poly:
    p:Poly={}
    for m,c in a.items():
        for n,d in b.items():
            j=tuple(x+y for x,y in zip(m,n));p[j]=ca(p.get(j,ZERO),cm(c,d))
    return clean(p)
def power(a:Poly,n:int)->Poly:
    r=constant(1)
    for _ in range(n):r=mul(r,a)
    return r
def der(a:Poly,index:int=0)->Poly:
    p:Poly={}
    for m,c in a.items():
        if m[index]:
            n=list(m);n[index]-=1;p[tuple(n)]=(m[index]*c[0],m[index]*c[1])
    return clean(p)
def coeff_mu(a:Poly,n:int)->Poly:
    return {tuple([0]+list(m[1:])):c for m,c in a.items() if m[0]==n}
def pack(a:Poly)->list[dict]:
    return [{'powers':dict(zip(NAMES,m)),'coefficient':[str(c[0]),str(c[1])]} for m,c in sorted(a.items())]
def integral_mu(a:Poly)->Cpx:
    r=ZERO
    for m,c in a.items():
        if any(m[1:]):raise ValueError('Integration is only for numeric univariate polynomials')
        if m[0]%2==0:r=ca(r,(c[0]*Q(2,m[0]+1),c[1]*Q(2,m[0]+1)))
    return r

def mm(a,b):return [[sum((x*y for x,y in zip(r,c)),Q(0)) for c in zip(*b)] for r in a]
def transpose(a):return [list(r) for r in zip(*a)]
def eye(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
def inv(a):
    n=len(a);r=[list(a[i])+eye(n)[i] for i in range(n)]
    for j in range(n):
        p=next((i for i in range(j,n) if r[i][j]),None)
        if p is None:raise ValueError('Singular matrix')
        r[j],r[p]=r[p],r[j];v=r[j][j];r[j]=[x/v for x in r[j]]
        for i in range(n):
            if i!=j:
                v=r[i][j];r[i]=[x-v*y for x,y in zip(r[i],r[j])]
    return [r[n:] for r in r]
def det(a):
    r=[list(row) for row in a];out=Q(1)
    for j in range(len(r)):
        p=next((i for i in range(j,len(r)) if r[i][j]),None)
        if p is None:return Q(0)
        if p!=j:r[j],r[p]=r[p],r[j];out=-out
        d=r[j][j];out*=d
        for i in range(j+1,len(r)):
            t=r[i][j]/d
            for l in range(j+1,len(r)):r[i][l]-=t*r[j][l]
    return out

def run(base:Path)->dict:
    frozen=[]
    for row in json.loads((base/'INPUT.json').read_text())['source_files']:
        b=(base/row['path']).read_bytes()
        sha=hashlib.sha256(b).hexdigest()
        git=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if (len(b),sha,git)!=(row['bytes'],row['sha256'],row['git_blob']):
            raise ValueError('Source identity mismatch: '+row['path'])
        frozen.append({**row,'verified':True,'executed':False})
    mu,A,B,B0,k,t,du,C=[var(i) for i in range(N)]
    p3=scale(sub(scale(power(mu,3),(Q(5),Q(0))),scale(mu,(Q(3),Q(0)))),(Q(1,2),Q(0)))
    p2=scale(sub(scale(power(mu,2),(Q(3),Q(0))),constant(1)),(Q(1,2),Q(0)))
    p4=scale(add(sub(scale(power(mu,4),(Q(35),Q(0))),scale(power(mu,2),(Q(30),Q(0)))),constant(3)),(Q(1,8),Q(0)))
    assert mul(mu,p3)==add(scale(p4,(Q(4,7),Q(0))),scale(p2,(Q(3,7),Q(0))))
    p=add(A,mul(B,p3));p0=add(A,mul(B0,p3))
    wr=sub(mul(der(p0),p),mul(p0,der(p)))
    expected=mul(mul(A,sub(B0,B)),der(p3))
    assert wr==expected
    rhs=scale(mul(mul(mul(k,t),p0),p),II)
    lead6=scale(mul(mul(mul(k,t),B0),B),(Q(0),Q(25,4)))
    assert coeff_mu(rhs,6)==lead6 and not coeff_mu(wr,6)
    # du stands here for the change in the P3 density coefficient.
    linear=sub(add(scale(mul(mul(mul(k,t),mu),p0),II),mul(du,p3)),mul(C,p0))
    lead4=scale(mul(mul(k,t),B0),(Q(0),Q(5,2)))
    assert coeff_mu(linear,4)==lead4
    # Once translation vanishes, the constant and P3 coefficients fix C and du.
    linear_without_t=sub(mul(du,p3),mul(C,p0))
    assert coeff_mu(linear_without_t,0)==neg(mul(C,A))
    # Check the integral convention of DLMF 10.54.2 in finitely many coefficients.
    moments=[]
    for l,pl in ((0,constant(1)),(3,p3)):
        for m in range(13):
            integ=integral_mu(mul(power(mu,m),pl));assert integ[1]==0
            phase=cm(cpower((Q(0),Q(-1)),l),cpower(II,m))
            got=(phase[0]*integ[0]/(2*math.factorial(m)),phase[1]*integ[0]/(2*math.factorial(m)))
            wanted=Q(0)
            if m>=l and (m-l)%2==0:
                q=(m-l)//2;odd=math.prod(range(1,2*l+2*q+2,2))
                wanted=Q((-1)**q,2**q*math.factorial(q)*odd)
            assert got==(wanted,Q(0))
            moments.append({'l':l,'power':m,'coefficient':str(wanted)})
    # Exact radial-translation volume/centroid formulas. No PDE geometry is asserted.
    samples=[constant(2),add(constant(2),scale(mu,(Q(1,3),Q(0)))),
             add(constant(2),scale(power(mu,2),(Q(1,5),Q(0)))),
             add(add(constant(3),scale(mu,(Q(1,4),Q(0)))),scale(power(mu,3),(Q(1,7),Q(0))))]
    centroid=[];one_minus=sub(constant(1),power(mu,2))
    for R in samples:
        Rp=der(R)
        dvol=scale(sub(mul(mu,power(R,2)),mul(mul(one_minus,R),Rp)),(Q(3),Q(0)))
        dmom=scale(sub(mul(power(mu,2),power(R,3)),mul(mul(mul(mu,one_minus),power(R,2)),Rp)),(Q(4),Q(0)))
        V=integral_mu(power(R,3))[0]
        iv=integral_mu(dvol)[0];im=integral_mu(dmom)[0]
        assert iv==0 and im==Q(4,3)*V
        assert Q(3,4)*im/V==1
        centroid.append({'R':pack(R),'volume_derivative':'0','integral_R_cubed':str(V),'moment_derivative':str(im),'centroid_derivative':'1','physical_zero_claimed':False})
    # Finite test algebra only; the actual positive Gram is proved in RESULT.
    V=[[Q(x) for x in r] for r in [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[1,2,-1,0],[0,1,2,3]]]
    G=mm(transpose(V),V);ell=mm(inv(G),transpose(V));Pi=[[eye(6)[i][j]-mm(V,ell)[i][j] for j in range(6)] for i in range(6)]
    assert mm(ell,V)==eye(4) and mm(Pi,Pi)==Pi and mm(Pi,V)==[[Q(0)]*4 for _ in range(6)]
    assert det(G)>0
    return {'research_id':'WEB-B01-R026/v005_translation_radiation','frozen_sources':frozen,
            'universal_density_cross_derivative':pack(wr),'degree_six_translation_term':pack(lead6),
            'degree_four_infinitesimal_term':pack(lead4),'Legendre_mu_P3_identity':True,
            'integral_normalization_coefficients':moments,'centroid_checks':centroid,
            'finite_left_inverse_projection_exact':True,'model_Gram_determinant':str(det(G)),
            'model_Gram_is_actual_field_Gram':False,
            'scope':'Exact universal polynomial identities, finite coefficient checks and geometric integral identities only. The full physical theorem is proved in RESULT.',
            'actual_field_Gram':None,'actual_new_PDE_values':None,'new_original_source_zero':None,
            'general_theorem_certified_by_script':False,'old_scripts_executed':False,
            'independent_audit':'NOT_RUN','local_RH_action':'NONE'}

def main()->None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    args=parser.parse_args();target=args.out/'translation_radiation_checks.json'
    if target.exists():raise FileExistsError(target)
    data=run(Path(__file__).resolve().parent)
    b=(json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    args.out.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
    print('R026/v005 exact translated-source polynomial and radial-centroid identities: PASS')
    print('Universal degree-six and degree-four identities; 26 normalization coefficients; four centroid checks')
    print('No actual PDE solve, field Gram, new zero, old solver, independent audit or local RH')
    print('raw_sha256 = '+hashlib.sha256(b).hexdigest())
if __name__=='__main__':main()
