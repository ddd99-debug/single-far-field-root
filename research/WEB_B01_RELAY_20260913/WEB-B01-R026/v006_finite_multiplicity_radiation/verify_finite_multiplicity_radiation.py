#!/usr/bin/env python3
"""Exact algebra for R026/v006. Not an actual PDE/spectrum/zero certificate.
Run: python verify_finite_multiplicity_radiation.py --out NEW_DIRECTORY
Only the Python standard library is required. Existing outputs are never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path

C = tuple[Q, Q]
ZERO: C = (Q(0), Q(0))
ONE: C = (Q(1), Q(0))
I: C = (Q(0), Q(1))

def ca(a: C, b: C) -> C: return a[0]+b[0], a[1]+b[1]
def neg(a: C) -> C: return -a[0], -a[1]
def cm(a: C, b: C) -> C: return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def cp(a: C, n: int) -> C:
    r = ONE
    for _ in range(n): r = cm(r,a)
    return r

def clean(p): return {n:c for n,c in p.items() if c != ZERO}
def add(p,q):
    r=dict(p)
    for n,c in q.items(): r[n]=ca(r.get(n,ZERO),c)
    return clean(r)
def scale(p,c): return clean({n:cm(v,c) for n,v in p.items()})
def deriv(p): return clean({n-1:(Q(n)*a,Q(n)*b) for n,(a,b) in p.items() if n})
def shift(p,c): return add(deriv(p),scale(p,c))
def pack(p): return {str(n):[str(a),str(b)] for n,(a,b) in sorted(p.items())}

# Polynomial coefficients in formal k,a,b0,...,b10. v has its own exponent.
NV=14

def constant(c: C): return {(0,)*NV:c} if c!=ZERO else {}
def variable(i: int):
    n=[0]*NV;n[i]=1;return {tuple(n):ONE}
def mul(p,q):
    r={}
    for n,a in p.items():
        for m,b in q.items():
            k=tuple(x+y for x,y in zip(n,m));r[k]=ca(r.get(k,ZERO),cm(a,b))
    return clean(r)
def power(p,n):
    r=constant(ONE)
    for _ in range(n): r=mul(r,p)
    return r

def vcoeff(p,n):
    return {tuple([0]+list(m[1:])):c for m,c in p.items() if m[0]==n}

def run(base: Path) -> dict:
    sources=[]
    for row in json.loads((base/'INPUT.json').read_text(encoding='utf-8'))['source_files']:
        data=(base/row['path']).read_bytes()
        sha=hashlib.sha256(data).hexdigest()
        git=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        if (len(data),sha,git)!=(row['bytes'],row['sha256'],row['git_blob']):
            raise ValueError('Source identity mismatch: '+row['path'])
        sources.append({**row,'verified':True,'old_script_executed':False})
    v,k,a=variable(0),variable(1),variable(2)
    bs=[variable(3+j) for j in range(11)]
    P3=add(scale(power(v,3),(Q(5,2),Q(0))),scale(v,(Q(-3,2),Q(0))))
    ikv=scale(mul(k,v),I)
    jets=[]
    for j in range(11):
        p={}
        for l in range(j+1):
            amplitude=mul(bs[l],P3)
            if l==0: amplitude=add(amplitude,a)
            term=mul(power(ikv,j-l),amplitude)
            p=add(p,scale(term,(Q(math.comb(j,l)),Q(0))))
        expected=scale(mul(bs[0],power(k,j)),cm((Q(5,2),Q(0)),cp(I,j)))
        assert vcoeff(p,j+3)==expected
        assert max(m[0] for m in p)==j+3
        jets.append({'j':j,'degree_in_v':j+3,'highest_coefficient':'(5/2)*b0*(i*k)^j',
                     'formal_source_jets_independent':True,'term_count':len(p)})
    # Exact exponential-polynomial annihilation for several distinct frequencies.
    configurations=[([-2,0,3],[1,2,3]),([-3,1],[4,2]),([0,2,5,7],[1,1,2,2])]
    annihilators=[]
    for frequencies,orders in configurations:
        alpha=[(Q(0),Q(t)) for t in frequencies]
        polynomials=[]
        for h,r in enumerate(orders):
            degree=r+2
            polynomials.append({n:(Q((h+1)*(n+1),n+2),Q((-1)**n,h+2)) for n in range(degree+1)})
        for chosen in range(len(alpha)):
            blocks=[dict(p) for p in polynomials]
            factor=ONE
            for other,r in enumerate(orders):
                if other==chosen: continue
                difference=ca(alpha[chosen],neg(alpha[other]))
                factor=cm(factor,cp(difference,r+3))
                for _ in range(r+3):
                    blocks=[shift(p,ca(frequency,neg(alpha[other]))) for p,frequency in zip(blocks,alpha)]
            assert all(not p for h,p in enumerate(blocks) if h!=chosen)
            degree=max(polynomials[chosen])
            assert blocks[chosen][degree]==cm(factor,polynomials[chosen][degree])
            assert factor!=ZERO
            annihilators.append({'frequencies':frequencies,'contact_orders':orders,'selected':chosen,
                                  'other_blocks_exactly_zero':True,'selected_degree_preserved':degree,
                                  'leading_multiplier':[str(x) for x in factor]})
    # H_l(z)=exp(i*z)*sum_s c[l,s]/z^s, exact recurrence, not asymptotic truncation.
    H=[{1:(Q(0),Q(-1))},{1:(Q(-1),Q(0)),2:(Q(0),Q(-1))}]
    for n in (1,2):
        raised={s+1:cm((Q(2*n+1),Q(0)),c) for s,c in H[n].items()}
        H.append(add(raised,scale(H[n-1],(Q(-1),Q(0)))))
    assert H[0][1]==(Q(0),Q(-1))
    assert H[3][1]==ONE and H[3][4]==(Q(0),Q(-15))
    multipoles=[]
    for l in (0,3):
        normalized=cm(cp(I,l+1),H[l][1])
        assert normalized==ONE
        multipoles.append({'ell':l,'complete_Hankel_polynomial':pack(H[l]),
                           'farfield_factor_after_k_i_power_normalization':[str(x) for x in normalized],
                           'highest_pole_order':max(H[l])})
    # Reparametrization changes contact order; the theorem is in displacement t.
    reparam=[{'displacement_order':j,'t_equals_s_power':r,'external_time_order':j*r}
             for j,r in ((1,3),(2,4),(5,2))]
    return {'research_id':'WEB-B01-R026/v006_finite_multiplicity_radiation',
            'source_files':sources,'formal_compensated_jet_checks':jets,
            'complete_annihilator_checks':annihilators,'multipole_normalization':multipoles,
            'nonregular_reparametrization':reparam,
            'actual_shell_multiplicity':None,'actual_contact_order':None,'new_physical_zero':None,
            'finite_algebra_verifies_general_PDE_theorem':False,
            'scope':'Formal finite jet identities, complete finite Hankel formulas and annihilator algebra only; continuum independence and physical zero counting are proved in RESULT.',
            'old_scripts_executed':False,'independent_audit':'NOT_RUN','local_RH_action':'NONE'}

def main() -> None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    args=p.parse_args();target=args.out/'finite_multiplicity_radiation_checks.json'
    if target.exists(): raise FileExistsError(target)
    report=run(Path(__file__).resolve().parent)
    raw=(json.dumps(report,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
    args.out.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    print('R026/v006 exact compensated jets, annihilators and multipole normalization: PASS')
    print('11 formal jets; 9 complete annihilator cases; exact l=0,3 Hankel formulas')
    print('No actual spectrum, new field values, PDE zero, old solver, RH or independent audit')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())
if __name__=='__main__':main()
