#!/usr/bin/env python3
"""R013 exact new algebra only; no old solver, no discretized PDE.

Run in a fresh output directory. Optional input checks hash old bytes but do
not import or execute any old module. General physical/analytic statements
are proved in RESULT.md, not by the finite cases below.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

# Five-variable polynomials in (alpha,beta,u,v,t), with rational coefficients.
Z = (0, 0, 0, 0, 0)
def add(*ps):
    out = {}
    for p in ps:
        for m, c in p.items():
            out[m] = out.get(m, F(0)) + c
    return {m: c for m, c in out.items() if c}
def scale(p, c):
    return {m: c*v for m, v in p.items() if c*v}
def mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            m = tuple(i+j for i,j in zip(a,b))
            out[m] = out.get(m,F(0)) + x*y
    return {m: c for m,c in out.items() if c}
def sq(p):
    return mul(p,p)
def var(j):
    a = [0]*5; a[j] = 1
    return {tuple(a): F(1)}
def phase_identity():
    alpha,beta,u,v,t = (var(i) for i in range(5))
    q = add(sq(u),sq(v))
    real = add(alpha,mul(mul(beta,u),t))
    imag = mul(mul(beta,v),t)
    left = mul(q,add(sq(real),sq(imag)))
    right = add(sq(add(mul(mul(beta,q),t),mul(alpha,u))),mul(sq(alpha),sq(v)))
    difference = add(left,scale(right,F(-1)))
    assert not difference
    return {'variables':['alpha','beta','u','v','t'],
            'expanded_polynomial_difference':{},
            'identity':'(u^2+v^2)|alpha+beta(u+iv)t|^2=(beta(u^2+v^2)t+alpha*u)^2+alpha^2*v^2',
            'lower_bound_requires':['alpha != 0','v != 0','all five variables real']}

def full_elimination_cases():
    cases = [tuple(map(F,x)) for x in [
        ('2','3','3/4','-2','5/7','1/3'),
        ('-3','1/2','5/4','7','-4/9','-2/5'),
        ('0','-2','1','1/8','0','-3/2')]]
    out=[]
    for gr,gi,A,C,eta,m in cases:
        assert A>F(1,2) and gr*gr+gi*gi>0
        V=A*eta; W=m+C*eta
        fr=gr*V-gi*W; fi=gi*V+gr*W
        den=gr*gr+gi*gi
        vn=(gr*fr+gi*fi)/den
        wn=(-gi*fr+gr*fi)/den
        eta2=vn/A; m2=wn-C*vn/A
        assert eta2==eta and m2==m
        # det(full real target change) = det(complex division)*det(triangle).
        det=F(1)/(den*A)
        assert det>0
        out.append({'g_real':str(gr),'g_imag':str(gi),'A':str(A),'C':str(C),
                    'input_eta':str(eta),'input_m':str(m),
                    'full_trace_real':str(fr),'full_trace_imag':str(fi),
                    'recovered_eta':str(eta2),'recovered_full_m':str(m2),
                    'pointwise_target_determinant':str(det)})
    return out

def flat_polynomials():
    # d_t(exp(-1/t^2)*P(1/t)) = exp(-1/t^2)*[-x^2 P'(x)+2x^3P(x)].
    p={0:1}; out=[]
    for n in range(9):
        out.append({'derivative_order':n,'polynomial_coefficients':{str(k):v for k,v in sorted(p.items())}})
        q={}
        for k,v in p.items():
            if k:q[k+1]=q.get(k+1,0)-k*v
            q[k+3]=q.get(k+3,0)+2*v
        p={k:v for k,v in q.items() if v}
    assert out[1]['polynomial_coefficients']=={'3':2}
    assert out[2]['polynomial_coefficients']=={'4':-6,'6':4}
    return {'recurrence_cases':out,
            'all_orders_flatness':'Proved by recurrence and polynomial times exp(-x^2) limit in RESULT.md; not inferred from nine cases',
            'flat_amplitude':'0 for t<=0; exp(-1/t^2) for t>0',
            'analytic_at_zero':False}

def norm_square_test():
    # Values imported from the already proved R012 physical counterexample.
    phi1_coeff=F(-16,9); gamma_coeff=F(4,3)
    m_coeff=phi1_coeff/gamma_coeff # pi^-1 rather than pi^-3/pi^-2
    j_coeff=m_coeff*m_coeff*F(2,3) # exact integral of mu^2 from -1 to 1
    assert m_coeff==F(-4,3) and j_coeff==F(32,27)
    signs_linear=(-1,1); signs_square=(1,1)
    degree_linear=F(signs_linear[1]-signs_linear[0],2)
    degree_square=F(signs_square[1]-signs_square[0],2)
    assert degree_linear==1 and degree_square==0
    return {'old_physical_test_recomputed':False,
            'normalized_full_m':'(-4/3)*pi^(-1)*s*mu',
            'exact_mu_squared_integral':'2/3',
            'norm_square_J':'(32/27)*pi^(-2)*s^2',
            'positive_coefficient':str(j_coeff),
            'degree_of_scalar_s':int(degree_linear),
            'degree_of_positive_scalar_square':int(degree_square),
            'DJ_at_every_zero':0,
            'test_source_is_original_l0_l3_plane_family':False,
            'reference_normals_both_real_and_nonzero':True,
            'coefficient_Schwarz_Delta_at_test_reference':'identically zero'}

def input_checks(root,inp):
    out=[]
    for row in inp['files']:
        p=root/row['path'];data=p.read_bytes();digest=hashlib.sha256(data).hexdigest()
        if digest!=row['sha256'] or len(data)!=row['bytes']:
            raise ValueError('Frozen input mismatch: '+row['path'])
        out.append(dict(row,bytes_match=True,executed=False))
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--check-inputs',action='store_true')
    a=p.parse_args()
    if a.out.exists() and any(a.out.iterdir()):raise SystemExit('Refusing nonempty output directory')
    a.out.mkdir(parents=True,exist_ok=True)
    here=Path(__file__).resolve().parent
    inp=json.loads((here/'INPUT.json').read_text(encoding='utf-8'))
    assert inp['old_solvers_executed'] is False and inp['new_numeric_pair'] is False
    result={'research_id':inp['research_id'],
            'scope':'Exact new algebra and reused physical-test normalization; no numerical theorem certification',
            'outer_phase_lower_bound_identity':phase_identity(),
            'complete_off_zero_triangular_cases':full_elimination_cases(),
            'smooth_nonanalytic_endpoint_test':flat_polynomials(),
            'full_integral_and_orientation_countertest':norm_square_test(),
            'input_hash_checks':input_checks(here.parents[1],inp) if a.check_inputs else [],
            'new_explicit_physical_zero_point':'NOT_CONSTRUCTED',
            'uniform_OS_on_unknown_branch':'NOT_PROVED',
            'base_path_analyticity_on_unknown_branch':'NOT_PROVED',
            'new_numeric_constants':None,
            'old_solvers':'NOT_RUN','independent_audit':'NOT_RUN','local_RH_action':'NONE'}
    (a.out/'checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print('Exact original-source phase lower-bound polynomial: zero difference')
    print('Complete off-zero trace transformations: 3 exact cases')
    print('Flat parameter derivatives: 9 recurrence instances; all-order proof in RESULT')
    print('Full squared mismatch integral: 32/(27*pi^2) times s^2')
    print('Scalar degree check: linear 1, square 0; not a physical degree certificate')
    print('Frozen inputs hashed only: '+str(len(result['input_hash_checks'])))
    print('New explicit physical point NOT_CONSTRUCTED; independent audit NOT_RUN')

if __name__=='__main__':main()
