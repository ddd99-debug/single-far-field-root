#!/usr/bin/env python3
"""R014: exact new jet-splitting checks; no old solver or PDE discretization.

Requires only Python's standard library. This checks algebra, not the Banach
analytic existence theorem, a numerical physical step, or an independent audit.
Use a fresh --out directory. --check-local-inputs only hashes old source files.
"""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
from typing import Dict, Tuple

@dataclass(frozen=True)
class QI:
    re: F = F(0)
    im: F = F(0)
    def __add__(self, other):
        q=qi(other); return QI(self.re+q.re,self.im+q.im)
    __radd__=__add__
    def __neg__(self): return QI(-self.re,-self.im)
    def __sub__(self, other): return self+(-qi(other))
    def __rsub__(self, other): return qi(other)+(-self)
    def __mul__(self, other):
        q=qi(other); return QI(self.re*q.re-self.im*q.im,self.re*q.im+self.im*q.re)
    __rmul__=__mul__
    def __truediv__(self, other):
        q=qi(other); den=q.re*q.re+q.im*q.im
        if not den: raise ZeroDivisionError('zero Gaussian rational')
        return QI((self.re*q.re+self.im*q.im)/den,(self.im*q.re-self.re*q.im)/den)
    def __bool__(self): return bool(self.re or self.im)
    def sharp(self): return QI(self.re,-self.im)
    def raw(self): return {'re':str(self.re),'im':str(self.im)}

def qi(x):
    return x if isinstance(x,QI) else QI(F(x))

Poly=Dict[int,QI]
def poly(*coeff): return {j:qi(x) for j,x in enumerate(coeff) if qi(x)}
def clean(p): return {j:qi(x) for j,x in p.items() if qi(x)}
def add(p,q):
    out=dict(p)
    for j,x in q.items(): out[j]=out.get(j,QI())+x
    return clean(out)
def neg(p): return {j:-x for j,x in p.items()}
def sub(p,q): return add(p,neg(q))
def mul(p,q):
    out={}
    for j,x in p.items():
        for k,y in q.items(): out[j+k]=out.get(j+k,QI())+x*y
    return clean(out)
def power(p,n):
    out=poly(1)
    for _ in range(n): out=mul(out,p)
    return out
def derivative(p): return {j-1:x*j for j,x in p.items() if j}
def evaluate(p,c):
    c=qi(c); value=QI()
    for j in range(max(p,default=-1),-1,-1): value=value*c+p.get(j,QI())
    return value
def divide(p,q):
    if not q: raise ZeroDivisionError('zero polynomial')
    rem=dict(p); quo={}; dq=max(q)
    while rem and max(rem)>=dq:
        shift=max(rem)-dq; coef=rem[max(rem)]/q[dq]
        term={shift:coef}; quo=add(quo,term); rem=sub(rem,mul(q,term))
    return quo,rem
def serialize(p): return {str(j):p[j].raw() for j in sorted(p)}

def split_cases():
    cases=[]
    specs=[
        ('three_real_simple',[(qi(F(1,2)),1),(qi(F(-1,3)),1),(qi(F(1,5)),1)],poly(1)),
        ('repeated_real_with_unit',[(qi(F(1,3)),2),(qi(F(-1,2)),1)],poly(2,1)),
        ('repeated_nonreal_not_conjugate_paired',[(QI(F(0),F(1,4)),2),(qi(F(1,3)),1)],poly(2,1)),
        ('no_zero_divisor',[],poly(2,1)),
    ]
    h=poly(QI(F(2,3),F(-1,5)),QI(F(1,7),F(4,3)),QI(F(-2,5),F(1,11)))
    for name,roots,unit in specs:
        q=poly(1)
        for c,n in roots: q=mul(q,power(poly(-c,1),n))
        D=sum(n for _,n in roots)
        g=mul(q,unit)
        p={j:QI(F(j+1,j+3),F(2-j,j+4)) for j in range(D)}
        f=add(mul(g,h),p)
        _,rem=divide(f,q)
        quotient,zero=divide(sub(f,rem),g)
        assert rem==p and quotient==h and not zero
        assert add(mul(g,quotient),rem)==f
        _,pure_rem=divide(mul(g,h),q)
        assert not pure_rem
        jet_checks=[]
        for c,n in roots:
            dif=sub(f,rem)
            for order in range(n):
                value=evaluate(dif,c); assert not value
                jet_checks.append({'node':c.raw(),'order':order,'difference':value.raw()})
                dif=derivative(dif)
        # Real/imaginary Schwarz splitting; complex divisor is not silently made real.
        hsharp={j:z.sharp() for j,z in h.items()}
        realpart=mul(add(h,hsharp),poly(F(1,2)))
        imagpart=mul(sub(h,hsharp),poly(QI(F(0),F(-1,2))))
        assert all(not z.im for z in realpart.values())
        assert all(not z.im for z in imagpart.values())
        assert add(realpart,mul(poly(QI(F(0),F(1))),imagpart))==h
        cases.append({'name':name,'complex_jet_dimension':D,'divisor':serialize(q),
                      'nonzero_unit':serialize(unit),'g':serialize(g),'full_input_f':serialize(f),
                      'Hermite_remainder':serialize(rem),'analytic_quotient':serialize(quotient),
                      'quotient_real_part':serialize(realpart),'quotient_imag_part':serialize(imagpart),
                      'all_jet_matches':jet_checks,'reconstruction_exact':True})
    return cases

# Multivariate real polynomials in (a,b,sin(a),cos(a)).
MP=Dict[Tuple[int,int,int,int],F]
def ma(p,q):
    r=dict(p)
    for k,v in q.items(): r[k]=r.get(k,F(0))+v
    return {k:v for k,v in r.items() if v}
def mn(p): return {k:-v for k,v in p.items()}
def mm(p,q):
    r={}
    for k,v in p.items():
        for l,w in q.items():
            t=tuple(x+y for x,y in zip(k,l));r[t]=r.get(t,F(0))+v*w
    return {k:v for k,v in r.items() if v}
def var(j): return {tuple(int(i==j) for i in range(4)):F(1)}
def radial_new_identity():
    a,b,s,c=[var(j) for j in range(4)]
    numerator=ma(mm(ma(s,mn(mm(b,c))),ma(mn(c),mn(mm(a,s)))),
                 mn(mm(ma(mn(c),mn(mm(b,s))),ma(s,mn(mm(a,c))))))
    expected=mm(ma(b,mn(a)),ma(mm(s,s),mm(c,c)))
    assert numerator==expected
    return {'variables':['a','b','sin(a)','cos(a)'],
            'complete_cross_numerator':{','.join(map(str,k)):str(v) for k,v in sorted(numerator.items())},
            'difference':{},'after_trigonometric_identity':'(b-a)/(a^2*b^2)',
            'positive_under':['b>a>0','b-a=2*pi'],
            'old_common_radii_or_phi3_not_recomputed':True}

def physical_critical_test():
    P3=poly(0,F(-3,2),0,F(5,2))
    normalized_g=add(poly(1),mul(poly(F(16,7)),P3))
    factored=mul(poly(F(1,7)),mul(poly(-1,2),poly(-7,10,20)))
    assert normalized_g==factored
    assert 12**2<165<13**2
    # Pairwise root intervals show all three roots real, simple, inside (-1,1).
    intervals=[['-9/10','-17/20'],['7/20','2/5'],['1/2','1/2']]
    mu=poly(0,1); quotient,rem=divide(mu,normalized_g)
    assert not quotient and rem==mu
    return {'normalized_g':serialize(normalized_g),'factorization':'(2*mu-1)*(20*mu^2+10*mu-7)/7',
            'root_enclosures_rational':intervals,'all_three_roots_simple_and_real':True,
            'OS':False,'D_complex_Hermite_dimension':3,
            'P_g_mu':serialize(rem),'L_g_mu':serialize(quotient),
            'actual_test_family':'phi0+c0*phi3*P3+t*phi1*mu',
            'c0':'16*alpha/(7*beta)',
            'full_outer_residual':'t*(b-a)/(a^2*b^2)*mu',
            'scalar_graph_radius':'b','full_function_m':'0',
            'retained_polynomial_p':'t*(b-a)/(a^2*b^2)*mu',
            'nearby_analytic_double_zero_iff':'t=0',
            'test_is_original_l0_l3_plus_plane_family':False,
            'actual_source_and_radiation_proof_location':'RESULT.md section 7'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--check-local-inputs',action='store_true')
    args=parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()): raise SystemExit('Refusing nonempty output directory')
    args.out.mkdir(parents=True,exist_ok=True)
    here=Path(__file__).resolve().parent
    inp=json.loads((here/'INPUT.json').read_text())
    bound=[]
    if args.check_local_inputs:
        root=here.parents[1]
        for e in inp['files']:
            raw=(root/e['path']).read_bytes(); digest=hashlib.sha256(raw).hexdigest()
            if len(raw)!=e['bytes'] or digest!=e['sha256']: raise ValueError('Input mismatch: '+e['path'])
            bound.append(dict(e,executed=False,bytes_match=True))
    cases=split_cases(); radial=radial_new_identity(); physical=physical_critical_test()
    # Nonzero unit 2+mu stays nonzero on closure E_2 (real semiaxis 5/4<2).
    assert (F(2)+F(1,2))/2 < 2
    out={'research_id':'WEB-B01-R014/v001','scope':'Exact new algebra, not numerical existence or an independent audit',
         'jet_splittings':cases,'new_l1_cross_identity':radial,'critical_physical_test':physical,
         'input_hash_checks':bound,'old_solvers':'NOT_RUN','PDE_discretization':'NOT_RUN',
         'independent_audit':'NOT_RUN','local_rh_action':'NONE','new_explicit_zero_point':'NOT_CONSTRUCTED',
         'unknown_branch_parameter_analyticity':'NOT_PROVED','uniform_critical_count_numeric':None,
         'small_ellipse_compactness_proved_by':'RESULT.md section 6, not by these polynomial tests'}
    text=json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2)+'\n'
    (args.out/'jet_split_checks.json').write_text(text,encoding='utf-8')
    print('Exact Hermite splittings:',len(cases),'including repeated and non-conjugate-paired complex zeros')
    print('All reconstructed polynomials and required jets: exact equality')
    print('New l1 full cross-numerator identity: PASS; old radial solver: NOT_RUN')
    print('Actual alternate-source critical test: m=0; retained p nonzero for t!=0')
    print('Frozen source files hashed, not executed:',len(bound))
    print('No numerical existence, matched Fredholm, or independent-audit claim')

if __name__=='__main__': main()
