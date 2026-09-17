#!/usr/bin/env python3
"""Exact sign, quotient, and source-recovery checks for R026/v007.
These are NOT an unknown-field, shape-inverse, or physical-zero certificate.
Standard library only. Run with --out NEW_DIRECTORY; outputs are never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

# Gaussian rationals; no floating point numbers enter these checks.
def z(a=0,b=0): return (Q(a),Q(b))
Z=z(); O=z(1); I=z(0,1)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def norm2(a): return a[0]*a[0]+a[1]*a[1]
def div(a,b):
    d=norm2(b)
    if not d: raise ZeroDivisionError('Gaussian rational zero')
    c=mul(a,conj(b)); return (c[0]/d,c[1]/d)
def enc(a): return [str(a[0]),str(a[1])]
def sumz(it):
    out=Z
    for a in it: out=add(out,a)
    return out

def mm(a,b):
    return [[sumz(mul(x,y) for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def eye(n): return [[z(int(i==j)) for j in range(n)] for i in range(n)]
def inv(a):
    n=len(a)
    if any(len(r)!=n for r in a): raise ValueError('Square matrix required')
    e=eye(n); r=[list(a[i])+e[i] for i in range(n)]
    for j in range(n):
        pivot=next((i for i in range(j,n) if r[i][j]!=Z),None)
        if pivot is None: raise ValueError('Singular matrix')
        r[j],r[pivot]=r[pivot],r[j]
        p=r[j][j];r[j]=[div(x,p) for x in r[j]]
        for i in range(n):
            if i!=j:
                p=r[i][j];r[i]=[sub(x,mul(p,y)) for x,y in zip(r[i],r[j])]
    return [row[n:] for row in r]
def pmatrix(a): return [[enc(x) for x in row] for row in a]

# Exact Hankel polynomial: h_l(x)=exp(i*x)*sum_s H_l[s]*x**(-s).
def padd(a,b):
    c=dict(a)
    for p,v in b.items(): c[p]=add(c.get(p,Z),v)
    return {p:v for p,v in c.items() if v!=Z}
def pscale(a,b): return {p:mul(v,b) for p,v in a.items() if mul(v,b)!=Z}
def hpolys(n):
    H=[{1:z(0,-1)},{1:z(-1),2:z(0,-1)}]
    for l in range(1,n):
        H.append(padd({s+1:mul(z(2*l+1),c) for s,c in H[l].items()},pscale(H[l-1],z(-1))))
    return H[:n+1]
def evalh(p,x): return sumz(mul(c,z(x**(-s))) for s,c in p.items())
def evaldh(p,x): return sumz(mul(c,z(-s*x**(-s-1))) for s,c in p.items())

# Formal exp(i*p*x) x**(-s) algebra verifies the entire Wronskian, not samples.
def gadd(a,b): return padd(a,b)
def gmul(a,b):
    c={}
    for (p,s),v in a.items():
        for (q,t),w in b.items():
            key=(p+q,s+t);c[key]=add(c.get(key,Z),mul(v,w))
    return {p:v for p,v in c.items() if v!=Z}
def gd(a):
    c={}
    for (p,s),v in a.items():
        for key,w in (((p,s),mul(z(0,p),v)),((p,s+1),mul(z(-s),v))):
            c[key]=add(c.get(key,Z),w)
    return {p:v for p,v in c.items() if v!=Z}

# Ordinary rational t polynomials used for complete moving-operator identities.
def radd(a,b):
    c=dict(a)
    for n,v in b.items(): c[n]=c.get(n,Q(0))+v
    return {n:v for n,v in c.items() if v}
def rneg(a): return {n:-v for n,v in a.items()}
def rmul(a,b):
    c={}
    for n,v in a.items():
        for m,w in b.items(): c[n+m]=c.get(n+m,Q(0))+v*w
    return {n:v for n,v in c.items() if v}
def rd(a): return {n-1:n*v for n,v in a.items() if n}
def rv(a): return {str(n):str(v) for n,v in sorted(a.items())}

def run(base):
    source_report=[]
    for row in json.loads((base/'INPUT.json').read_text(encoding='utf-8'))['source_files']:
        b=(base/row['path']).read_bytes()
        ident=(len(b),hashlib.sha256(b).hexdigest(),hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
        if ident!=(row['bytes'],row['sha256'],row['git_blob']): raise ValueError(row['path'])
        source_report.append({**row,'verified':True,'old_script_executed':False})
    flux=[];wronskians=[]
    for l,H in enumerate(hpolys(10)):
        hp={(1,s):c for s,c in H.items()};hm={(-1,s):conj(c) for s,c in H.items()}
        j=pscale(gadd(hp,hm),z(Q(1,2)))
        wr=gadd(gmul(gd(j),hp),pscale(gmul(j,gd(hp)),z(-1)))
        assert wr=={(0,2):z(0,-1)}
        wronskians.append({'ell':l,'entire_identity':'j_prime*h1-j*h1_prime=-i/x^2',
                           'nonzero_terms':len(wr),'sphere_mixed_reciprocity_sign':'+4*pi'})
        for x in (Q(1,2),Q(1),Q(3,2),Q(7,3),Q(4)):
            h=evalh(H,x); ratio=add(I,div(evaldh(H,x),h))
            want=1/(x*x*norm2(h))
            assert ratio[1]==want and want>0
            # k=1,b=x, angular harmonic L2 norm one: integral flux and far field flux.
            assert x*x*ratio[1]==1/norm2(h)
            flux.append({'ell':l,'k':'1','radius':str(x),'outgoing_DtN':enc(ratio),
                         'boundary_imaginary_flux':str(x*x*ratio[1]),
                         'k_farfield_norm_squared':str(1/norm2(h)),'equality':True})
    quot=[]
    for m in (0,1,2,3):
        n=m+2
        # N is real symmetric; Lambda has strictly positive imaginary part in this model.
        N=[[z(Q((i+1)*(j+1),i+j+2)) for j in range(n)] for i in range(n)]
        La=[[z(-int(i==j),int(i==j)*(i+1)) for j in range(n)] for i in range(n)]
        D=[[sub(N[i][j],La[i][j]) for j in range(n)] for i in range(n)]
        A=[r[m:] for r in D[m:]];Ai=inv(A)
        for case in range(4):
            g=[[z(Q(case+i+1,i+2),Q((-1)**i,case+2))] for i in range(n)]
            tail=mm(Ai,g[m:]);f=[[Z] for _ in range(m)]+tail
            Df=mm(D,f);missing=[[sub(g[i][0],Df[i][0])] for i in range(n)]
            assert all(row[0]==Z for row in missing[m:])
            assert all(row[0]==Z for row in f[:m])
            assert mm(A,tail)==g[m:]
            shifted=[r[:] for r in g]
            for i in range(m): shifted[i][0]=add(shifted[i][0],z(2-i,case+1))
            assert mm(Ai,shifted[m:])==tail
            pairing=sumz(mul(conj(tail[i][0]),mm(A,tail)[i][0]) for i in range(2))
            expected=-sum(Q(m+i+1)*norm2(tail[i][0]) for i in range(2))
            assert pairing[1]==expected<0
            quot.append({'multiplicity':m,'model_dimension':n,'case':case,
                         'trace':pmatrix(f),'neumann_eigenspace_remainder':pmatrix(missing[:m]),
                         'quotient_reconstruction_exact':True,'representative_independent':True,
                         'negative_imaginary_pairing':str(pairing[1])})
    # Full source affine recovery; the unsolved fourth component remains nonzero.
    recovery=[]
    for t in (Q(-1,4),Q(-1,5),Q(-1,10),Q(0),Q(1,10),Q(1,5),Q(1,4)):
        M=[[z(1+t),z(t*t),Z],[Z,z(1-t),z(t)],[z(t),Z,z(2+t*t)]]
        a=[[z(t)],[z(t*t)],[z(t/(1-t))]]
        P=M+[[z(1+t),z(2-t),z(1)]]
        f0=[[neg(v[0])] for v in mm(P,a)]
        f0[3][0]=add(f0[3][0],z(t*t))
        recovered=mm(inv(M),[[neg(v[0])] for v in f0[:3]])
        assert recovered==a
        remaining=[[add(f0[i][0],mm(P,recovered)[i][0])] for i in range(4)]
        assert remaining==[[Z],[Z],[Z],[z(t*t)]]
        recovery.append({'t':str(t),'recovered_source':pmatrix(recovered),
                         'whole_model_residual':pmatrix(remaining),
                         'solved_three_tests_does_not_mean_full_zero':bool(t)})
    Am=[[{0:Q(1),1:Q(1)},{2:Q(1)}],[{}, {0:Q(2),1:Q(-1)}]]
    fm=[{1:Q(1),2:Q(1)},{0:Q(1),1:Q(2)}]
    Km=[radd(rmul(row[0],fm[0]),rmul(row[1],fm[1])) for row in Am]
    lhs=[rd(p) for p in Km]
    Afp=[radd(rmul(row[0],rd(fm[0])),rmul(row[1],rd(fm[1]))) for row in Am]
    Apf=[radd(rmul(rd(row[0]),fm[0]),rmul(rd(row[1]),fm[1])) for row in Am]
    assert lhs==[radd(x,y) for x,y in zip(Afp,Apf)] and any(Apf)
    return dict(research_id='WEB-B01-R026/v007_resonant_radiation_gluing',
        frozen_sources=source_report,full_Wronskian_checks=wronskians,
        actual_spherical_outgoing_flux_checks=flux,finite_quotient_models=quot,
        affine_source_recovery_models=recovery,
        entire_moving_identity=dict(K_derivative=[rv(x) for x in lhs],A_F_derivative=[rv(x) for x in Afp],
                                   moving_A_term=[rv(x) for x in Apf],exact=True,moving_term_nonzero=True),
        scope='Exact full finite Hankel identities and rational quotient/source algebra. Not a numerical certification of the target PDE or a new zero.',
        matched_analytic_shape_inverse_certified=False,general_PDE_theorem_certified_by_script=False,
        new_actual_geometry_arc=None,new_physical_zero=None,actual_source_cokernel_rank=None,
        old_scripts_executed=False,independent_audit='NOT_RUN',local_RH_action='NONE')

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,required=True)
    out=ap.parse_args().out;path=out/'resonant_radiation_gluing_checks.json'
    if path.exists(): raise FileExistsError(path)
    data=run(Path(__file__).resolve().parent)
    b=(json.dumps(data,ensure_ascii=False,separators=(',',':'),sort_keys=True)+'\n').encode('utf-8')
    out.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
    print('R026/v007 exact radiation-gluing signs, quotient and source recovery: PASS')
    print('11 whole Wronskians; 55 outgoing sphere flux identities; 16 quotient models; 7 source models')
    print('No target spectrum, shape inverse, new physical zero, old solver, local RH or independent audit')
    print('raw_sha256 = '+hashlib.sha256(b).hexdigest())
if __name__=='__main__': main()
