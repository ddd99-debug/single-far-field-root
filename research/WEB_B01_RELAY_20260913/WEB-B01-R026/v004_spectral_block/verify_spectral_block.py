#!/usr/bin/env python3
"""Exact R026/v004 Green-block, rank, and orientation algebra. Not a PDE certificate.
Run: python verify_spectral_block.py --out NEW_DIRECTORY
Only the standard library is used; existing raw output is never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

Matrix = list[list[Q]]
def mat(rows): return [[Q(x) for x in row] for row in rows]
def tr(a): return [list(x) for x in zip(*a)]
def mm(a,b): return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*b)] for row in a]
def eye(n): return mat([[int(i==j) for j in range(n)] for i in range(n)])
def det(a):
    a=[r[:] for r in a]; n=len(a); d=Q(1)
    for j in range(n):
        p=next((i for i in range(j,n) if a[i][j]),None)
        if p is None: return Q(0)
        if p!=j: a[p],a[j]=a[j],a[p]; d=-d
        q=a[j][j]; d*=q
        for i in range(j+1,n):
            t=a[i][j]/q
            for k in range(j+1,n): a[i][k]-=t*a[j][k]
    return d
def inverse(a):
    n=len(a); a=[a[i][:]+eye(n)[i] for i in range(n)]
    for j in range(n):
        p=next((i for i in range(j,n) if a[i][j]),None)
        if p is None: raise ValueError('singular matrix')
        a[p],a[j]=a[j],a[p]; q=a[j][j]; a[j]=[x/q for x in a[j]]
        for i in range(n):
            if i!=j:
                q=a[i][j]; a[i]=[x-q*y for x,y in zip(a[i],a[j])]
    return [r[n:] for r in a]
def pack(a): return [[str(x) for x in r] for r in a]
def norm2(v): return sum((x*x for x in v),Q(0))

# Sparse polynomials in a,b,c,d, used for the entire determinant identity.
def pc(x): return {(0,0,0,0):Q(x)} if x else {}
def pv(i):
    n=[0]*4;n[i]=1;return {tuple(n):Q(1)}
def pa(a,b):
    r=dict(a)
    for n,c in b.items():r[n]=r.get(n,Q(0))+c
    return {n:c for n,c in r.items() if c}
def ps(a,c):return {n:v*c for n,v in a.items() if v*c}
def pm(a,b):
    r={}
    for n,c in a.items():
        for m,d in b.items():
            k=tuple(x+y for x,y in zip(n,m));r[k]=r.get(k,Q(0))+c*d
    return {n:c for n,c in r.items() if c}
def pd(a):
    n=len(a);r={}
    for p in itertools.permutations(range(n)):
        sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        t=pc(sign)
        for i,j in enumerate(p):t=pm(t,a[i][j])
        r=pa(r,t)
    return r

def run(base):
    frozen=[]
    for r in json.loads((base/'INPUT.json').read_text())['source_files']:
        b=(base/r['path']).read_bytes()
        h=hashlib.sha256(b).hexdigest();g=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if (len(b),h,g)!=(r['bytes'],r['sha256'],r['git_blob']):raise ValueError(r['path'])
        frozen.append({**r,'verified':True,'executed':False})
    # alpha=(a,b), beta=(c,d); unnormalised positive normal=(-beta,alpha).
    a,b,c,d=[pv(i) for i in range(4)];z={}
    polmat=[[ps(c,-1),a,b,z],[ps(d,-1),z,a,b],[a,c,d,z],[b,z,c,d]]
    lhs=pd(polmat)
    rhs=pm(pa(pm(a,d),ps(pm(b,c),-1)),pa(pa(pm(a,a),pm(b,b)),pa(pm(c,c),pm(d,d))))
    assert lhs==rhs
    # Nonzero-residual splitting in a finite algebra model Y=C^3, B=(first two rows).
    B=mat([[1,0,0],[0,1,0]]);J=mat([[1,0],[0,1],[2,-1]])
    QB=mm(J,B);Qproj=[[eye(3)[i][j]-QB[i][j] for j in range(3)] for i in range(3)]
    assert mm(B,J)==eye(2) and mm(Qproj,Qproj)==Qproj
    Cs=[mat(x) for x in [[[1,0],[0,1]],[[2,1],[1,3]],[[Q(3,2),Q(1,3)],[Q(1,3),2]],[[1,2],[0,1]]]]
    Ss=[mat(x) for x in [[[0,0],[0,0]],[[1,0],[0,0]],[[0,1],[1,0]],[[2,-1],[-1,3]],[[Q(1,7),Q(2,5)],[Q(2,5),Q(-3,4)]]]]
    cases=[]
    for C in Cs:
        assert det(C)>0
        for S in Ss:
            v=mm(S,C) # columns are real and imaginary parts of S*m
            r=mat([[0,0],[0,0],[Q(2,7),Q(-1,5)]])
            f=[[x+y for x,y in zip(row,rr)] for row,rr in zip(mm(J,v),r)]
            got=mm(mm(B,f),inverse(C));rem=mm(Qproj,f)
            assert got==S and rem==r
            al=[C[0][0],C[1][0]];be=[C[0][1],C[1][1]]
            ell=sum((al[i]*v[i][1]-be[i]*v[i][0] for i in range(2)),Q(0))
            assert ell==0
            # Arbitrary v: symmetry is equivalent to the single real flux constraint.
            vv=mat([[Q(1,3),2],[-1,Q(2,3)]])
            A=mm(vv,inverse(C));el=sum((al[i]*vv[i][1]-be[i]*vv[i][0] for i in range(2)),Q(0))
            assert el==det(C)*(A[0][1]-A[1][0])
            cases.append({'C':pack(C),'S':pack(S),'B_F_real_imag':pack(v),
                          'recovered_S':pack(got),'whole_remainder':pack(rem),'flux':'0'})
    # Exact integral Gram of 1,t,t^2; not a physical eigenbasis.
    G=[[Q(2,i+j+1) if (i+j)%2==0 else Q(0) for j in range(3)] for i in range(3)]
    minors=[det([r[:n] for r in G[:n]]) for n in (1,2,3)]
    assert minors==[Q(2),Q(4,3),Q(32,135)]
    # One-sided interval Green identity, independently checking its sign.
    green=[]
    for h in (1,3,5):
        k=Q(h,2);s=(-1)**((h-1)//2)
        for n in (1,2,4):
            integral=Q(s*((-1)**n),2)/(k-n)-Q(s*((-1)**n),2)/(k+n)
            BF=Q(s*((-1)**n)*n)
            assert (k*k-n*n)*integral==BF
            green.append({'k':str(k),'mode':n,'integral_U_e':str(integral),'B_F':str(BF)})
    # Full triangular block equality, not merely equality of its determinant.
    L=mat([[2,1],[0,3]]);K=mat([[1,2,-1],[Q(1,2),0,4]])
    block=[L[i]+K[i] for i in range(2)]+[mat([[0,0]])[0]+eye(3)[i] for i in range(3)]
    elim=[eye(2)[i]+[-x for x in K[i]] for i in range(2)]+[mat([[0,0]])[0]+eye(3)[i] for i in range(3)]
    target=[L[i]+[Q(0)]*3 for i in range(2)]+[[Q(0)]*2+eye(3)[i] for i in range(3)]
    assert mm(elim,block)==target and det(elim)==1
    # Missing hypothesis attacks: m has only one real direction; or cluster dimension exceeds two.
    rankone_C=mat([[1,1],[0,0]]);nonzero_S=mat([[0,0],[0,1]])
    assert mm(nonzero_S,rankone_C)==mat([[0,0],[0,0]])
    three_C=mat([[1,0],[0,1],[0,0]]);three_S=mat([[0,0,0],[0,0,0],[0,0,1]])
    assert mm(three_S,three_C)==mat([[0,0],[0,0],[0,0]])
    return dict(research_id='WEB-B01-R026/v004_spectral_block',frozen_sources=frozen,
        orientation_polynomial_identity='det[-beta,alpha; M(E11),M(E12+E21),M(E22)] = det(C)*|m|^2',
        orientation_entire_polynomial_verified=True,orientation_nonzero_terms=len(lhs),
        exact_off_zero_cases=cases,polynomial_Gram=pack(G),Gram_leading_minors=[str(x) for x in minors],
        interval_Green_sign_checks=green,triangular_block_exact=True,
        hypothesis_counterchecks={'rank_one_m_does_not_detect_S':True,'higher_cluster_does_not_detect_S':True,
                                  'S_zero_does_not_delete_remaining_residual':True,'models_are_target_PDE_records':False},
        scope='Exact algebra and sign tests only. No unknown spectrum, field, zero or inverse norm is computed.',
        actual_spectral_matrix=None,actual_Gram_bound=None,new_physical_zero=None,
        general_operator_proof_certified_by_script=False,old_scripts_executed=False,
        independent_audit='NOT_RUN',local_RH_action='NONE')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    target=a.out/'spectral_block_checks.json'
    if target.exists():raise FileExistsError(target)
    data=run(Path(__file__).resolve().parent)
    raw=(json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+'\n').encode()
    a.out.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    print('R026/v004 full Green-block/reconstruction/orientation algebra: PASS')
    print('20 off-zero algebra cases; exact multivariate determinant; 9 interval Green sign checks')
    print('No actual spectral computation, physical zero, old solver, independent audit, or local RH')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())
if __name__=='__main__':main()
