#!/usr/bin/env python3
"""Exact checks for R026/v008. Not a target-PDE or zero solver.
Checks incoming Green signs, spectral-dual removal, finite block elimination,
and the nonlinear remainder budget. Requires only Python's standard library.
Run with --out NEW_DIRECTORY; an existing raw result is never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path


def mat(rows):
    return [[Q(x) for x in row] for row in rows]


def tr(a):
    return [list(r) for r in zip(*a)]


def mm(a, b):
    return [[sum((x*y for x, y in zip(r, c)), Q(0)) for c in zip(*b)] for r in a]


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def inv2(a):
    d = a[0][0]*a[1][1]-a[0][1]*a[1][0]
    if not d:
        raise ValueError('Singular source frame')
    return [[a[1][1]/d, -a[0][1]/d], [-a[1][0]/d, a[0][0]/d]]


def trace(a):
    return sum((a[j][j] for j in range(len(a))), Q(0))


def pack(a):
    return [[str(x) for x in row] for row in a]


def cm(a, b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def ca(a, b):
    return a[0]+b[0], a[1]+b[1]


def conj(a):
    return a[0], -a[1]


def run(base: Path) -> dict:
    sources = []
    for row in json.loads((base/'INPUT.json').read_text(encoding='utf-8'))['source_files']:
        data = (base/row['path']).read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        blob = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        if (len(data), sha, blob) != (row['bytes'], row['sha256'], row['git_blob']):
            raise ValueError('Source identity mismatch: '+row['path'])
        sources.append({**row, 'verified': True, 'old_script_executed': False})

    # Formula (10): C=[Re m,Im m], [Re c,Im c]=T C^{-T}.
    frames = [mat(r) for r in [[[1,0],[0,1]], [[2,1],[1,3]],
                               [[1,2],[0,1]], [[Q(3,2),Q(1,3)],[Q(-1,4),2]]]]
    symmetric = [mat(r) for r in [[[1,0],[0,0]], [[0,1],[1,0]],
                                  [[0,0],[0,1]], [[2,Q(2,3)],[Q(2,3),-1]]]]
    dual = []
    J = mat([[0,1],[-1,0]])  # C J = [-Im m, Re m] represents i m.
    for C in frames:
        for T in symmetric:
            Y = mm(T, tr(inv2(C)))
            assert mm(C, tr(Y)) == T
            for A in symmetric:
                assert trace(mm(A, mm(C, tr(Y)))) == trace(mm(A, T))
            flux = mm(C, J)
            antisym = mm(C, tr(flux))
            assert all(antisym[i][j] == -antisym[j][i] for i in range(2) for j in range(2))
            dual.append({'source_frame': pack(C), 'spectral_functional': pack(T),
                         'representative_real_imag': pack(Y), 'flux_is_annihilated': True})

    # Half-line Green sign: v=psi e^{-ikb} sin(kx)/k for x<b.
    # At x=b: v'_- - v'_+ = psi e^{-ikb}(cos(kb)+i sin(kb)) = psi.
    # Rational unit-circle parameters test the exact identity c^2+s^2=1.
    green = []
    psi = (Q(2,3), Q(-3,5))
    f = (Q(5,7), Q(2,9))
    for t in [Q(-3,2), Q(-1,3), Q(0), Q(2,5), Q(4,3)]:
        c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
        assert c*c+s*s == 1
        incoming = (c, -s)
        outgoing = (c, s)
        derivative_left = cm(psi, cm(incoming, (c,Q(0))))
        derivative_right = cm(psi, cm(incoming, (Q(0),-s)))
        jump = ca(derivative_left, (-derivative_right[0],-derivative_right[1]))
        assert jump == psi
        E_f = cm(outgoing, f)
        Eadj_psi = cm(incoming, psi)
        assert cm(E_f, conj(psi)) == cm(f, conj(Eadj_psi))
        green.append({'unit_circle_parameter': str(t),
                      'jump_equals_density': True, 'adjoint_inner_sign': '+',
                      'target_three_dimensional_record': False})

    # The seven actual tests have a lower triangular finite derivative.
    D = mat([[1,2,3], [-1,0,Q(1,3)], [Q(2,5),4,1], [0,-2,5]])
    block = [eye(3)[i]+[Q(0)]*4 for i in range(3)] + [D[i]+eye(4)[i] for i in range(4)]
    inverse = [eye(3)[i]+[Q(0)]*4 for i in range(3)] + [[-x for x in D[i]]+eye(4)[i] for i in range(4)]
    assert mm(inverse, block) == eye(7)

    # Quantifies exactly the only amplitude choice used in (20)-(21).
    # epsilon is a model placeholder, NOT a computed physical singular value.
    budgets = []
    for epsilon in [Q(1,2), Q(1,17), Q(1,1024)]:
        C = Q(3,2)
        rho = epsilon/(8*C)
        remainder = C*rho*rho
        leading = rho*epsilon
        assert remainder/leading == Q(1,8)
        assert leading-remainder >= Q(3,4)*leading
        assert leading+remainder <= Q(5,4)*leading
        budgets.append({'model_epsilon': str(epsilon), 'model_rho': str(rho),
                        'remainder_to_leading_ratio': str(remainder/leading),
                        'strict_nonzero_lower_bound': str(leading-remainder),
                        'physical_epsilon_computed': False})

    return {'research_id': 'WEB-B01-R026/v008_adjoint_nonlinear_obstruction',
            'source_files': sources, 'spectral_dual_cases': dual,
            'incoming_Green_sign_cases': green,
            'seven_test_inverse_identity': True,
            'nonlinear_remainder_budgets': budgets,
            'actual_adjoint_solution': None, 'actual_source_cokernel_rank': None,
            'actual_high_frequency_PDE_sequence_computed': False,
            'general_theorem_certified_by_code': False,
            'scope': 'Exact finite sign/quotient/block/remainder checks only. The actual continuum and nonlinear existence sequence are proved in RESULT, not by this script.',
            'old_scripts_executed': False, 'independent_audit': 'NOT_RUN',
            'local_RH_action': 'NONE', 'new_physical_zero': None}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    target = args.out/'adjoint_nonlinear_obstruction_checks.json'
    if target.exists():
        raise FileExistsError(target)
    data = run(Path(__file__).resolve().parent)
    raw = (json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True)+'\n').encode()
    args.out.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    print('R026/v008 incoming adjoint, spectral-dual removal and exact remainder budget: PASS')
    print('No actual source-cokernel rank, PDE sequence, physical zero or old solver was computed')
    print('Same-author checks only; independent audit and local RH: NOT_RUN')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())


if __name__ == '__main__':
    main()
