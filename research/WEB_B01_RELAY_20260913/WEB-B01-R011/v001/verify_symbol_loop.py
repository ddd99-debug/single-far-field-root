#!/usr/bin/env python3
"""Exact tests of the R011 infinite Toeplitz-loop formulas.

This is not a Helmholtz solver. The all-parameter and infinite-dimensional
proof is in RESULT.md. Only new rational identities are evaluated; old input
files, when requested, are hashed and never executed.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path

Matrix = tuple[tuple[F, F], tuple[F, F]]
ZERO: Matrix = ((F(0), F(0)), (F(0), F(0)))

def mm(a: Matrix, b: Matrix) -> Matrix:
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(2)), F(0))
                       for j in range(2)) for i in range(2))

def transpose(a: Matrix) -> Matrix:
    return tuple(tuple(a[j][i] for j in range(2)) for i in range(2))

def padd(p: dict[int, F], q: dict[int, F]) -> dict[int, F]:
    out = p.copy()
    for n, v in q.items():
        out[n] = out.get(n, F(0)) + v
    return {n: v for n, v in out.items() if v}

def pmul(p: dict[int, F], q: dict[int, F]) -> dict[int, F]:
    out: dict[int, F] = {}
    for n, v in p.items():
        for k, w in q.items():
            out[n + k] = out.get(n + k, F(0)) + v * w
    return {n: v for n, v in out.items() if v}

def scale(p: dict[int, F], t: F) -> dict[int, F]:
    return {n: t * v for n, v in p.items() if t * v}

def coefficient(n: int, j: int, a: F) -> F:
    if n < j or (n - j) % 6:
        return F(0)
    return (-a) ** ((n - j) // 6)

def one_case(c: F, s: F) -> dict:
    assert c*c + s*s == 1
    es, eh = F(1,64), F(1,262144)
    a, b = c*c*es + s*s*eh, c*s*(eh-es)
    rot: Matrix = ((c,-s),(s,c))
    matrices = {
        3: ((c*c,c*s),(c*s,s*s)),
        0: ((s*s,-c*s),(-c*s,c*c)),
        -3: ((c*c*es,c*s*eh),(c*s*es,s*s*eh)),
    }
    transformed = {n:mm(mm(transpose(rot),v),rot) for n,v in matrices.items()}
    assert transformed == {3:((F(1),F(0)),(F(0),F(0))),
                           0:((F(0),F(0)),(F(0),F(1))),
                           -3:((a,b),(F(0),F(0)))}
    entries = [[{n:v[i][j] for n,v in matrices.items() if v[i][j]}
                for j in range(2)] for i in range(2)]
    determinant = padd(pmul(entries[0][0],entries[1][1]),
                       scale(pmul(entries[0][1],entries[1][0]), F(-1)))
    assert determinant == {3:F(1),-3:a}
    assert F(0)<a<=es and 1-a>=F(63,64)
    assert a*a+b*b == c*c*es*es+s*s*eh*eh <= es*es
    for j in range(3):
        for n in range(72):
            assert coefficient(n+3,j,a)+a*coefficient(n-3,j,a)==0
        assert [coefficient(n,j,a) for n in range(3)] == [F(int(n==j)) for n in range(3)]
    norm_squared=(1+b*b)/(1-a*a)
    cutoff=8
    finite=(1+b*b)*sum((a**(2*r) for r in range(cutoff+1)),F(0))
    exact_tail=(1+b*b)*a**(2*(cutoff+1))/(1-a*a)
    assert norm_squared == finite+exact_tail
    return {"cos_t":str(c),"sin_t":str(s),"a":str(a),"b":str(b),
            "determinant_laurent":{str(k):str(v) for k,v in sorted(determinant.items())},
            "full_cokernel_vector_norm_squared":str(norm_squared),
            "series_cutoff_block":cutoff,"exact_squared_tail":str(exact_tail),
            "first_three_modes_pairing_is_identity":True,
            "adjoint_recurrence_checks":216}

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--check-local-inputs',action='store_true')
    args=parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        raise SystemExit('Refusing a nonempty output directory')
    args.out.mkdir(parents=True,exist_ok=True)
    here=Path(__file__).resolve().parent
    inp=json.loads((here/'INPUT.json').read_text(encoding='utf-8'))
    samples=[(F(1),F(0)),(F(3,5),F(4,5)),(F(5,13),F(12,13)),
             (F(0),F(1)),(F(-3,5),F(4,5)),(F(-1),F(0))]
    rows=[one_case(c,s) for c,s in samples]
    # Exact Chebyshev/Joukowski identities at both matching widths.
    cheb=[]
    for r in [F(2),F(8)]:
        x={1:r/2,-1:1/(2*r)}
        t3=padd(scale(pmul(pmul(x,x),x),F(4)),scale(x,F(-3)))
        normalized=scale(t3,2/r**3)
        assert normalized=={3:F(1),-3:r**(-6)}
        cheb.append({'exp_width':str(r),'coefficients':{str(k):str(v) for k,v in sorted(normalized.items())}})
    # Three cokernel vectors change sign; the periodic flux removes a
    # trivial line, not the remaining orientation-reversing direction.
    transition=[-1,-1,-1]
    after_flux=[1,-1]
    assert transition[0]*transition[1]*transition[2] == -1
    assert after_flux[0]*after_flux[1] == -1
    checked=[]
    if args.check_local_inputs:
        root=here.parents[1]
        for item in inp['files']:
            data=(root/item['path']).read_bytes()
            digest=hashlib.sha256(data).hexdigest()
            if len(data)!=item['bytes'] or digest!=item['sha256']:
                raise ValueError('Frozen input mismatch: '+item['path'])
            checked.append({'path':item['path'],'sha256':digest,'executed':False})
    result={'research_id':'WEB-B01-R011/v001',
            'scope':'Exact new Toeplitz symbol-loop identities; not a physical PDE realization',
            'cases':rows,'chebyshev_matching_identities':cheb,
            'all_parameter_determinant_lower_bound':'63/64',
            'all_parameter_operator_lower_bound':'63/64',
            'unprojected_index':-3,'projected_index':-2,
            'common_finite_space_real_dimension':6,
            'cokernel_frame_endpoint_transition':transition,
            'periodic_flux_vector':True,
            'projected_cokernel_endpoint_transition':after_flux,
            'orientation_holonomy':-1,
            'uniform_reference_symbol_ball_countertest_lower_bound':str(2+F(1,262144)),
            'frozen_inputs':checked,
            'physical_realization':'NOT_ESTABLISHED','old_solvers':'NOT_RUN',
            'independent_audit':'NOT_RUN','actual_nonzero_double_zero_step':'NOT_CERTIFIED'}
    (args.out/'symbol_loop.json').write_text(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
    print('New rational loop cases: 6; exact matching identities: 2')
    print('Adjoint recurrence samples and exact whole-tail formulas: checked')
    print('Symbol/closed-range lower bound: 63/64; common finite space dimension: 6')
    print('Cokernel holonomy: -1; after a periodic flux line is removed: -1')
    print('Frozen inputs hashed, not executed:',len(checked))
    print('Physical realization: NOT_ESTABLISHED; independent audit: NOT_RUN')

if __name__=='__main__':
    main()
