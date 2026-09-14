#!/usr/bin/env python3
"""R016 exact structural checks. No PDE solve, old solver, or independent audit.
Usage: python verify_symbol_obstruction.py --out NEW_DIR [--check-local-inputs]
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path


def add(a, b, n):
    return [(a[i] if i < len(a) else F(0)) +
            (b[i] if i < len(b) else F(0)) for i in range(n+1)]


def scale(a, c):
    return [c*x for x in a]


def mul(a, b, n):
    out = [F(0)]*(n+1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i+j <= n:
                out[i+j] += x*y
    return out


def power(a, k, n):
    out = [F(1)] + [F(0)]*n
    for _ in range(k):
        out = mul(out, a, n)
    return out


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


# Exact multivariate polynomial algebra for alpha,beta,u,v,mu.
def madd(a, b):
    out = dict(a)
    for k, x in b.items():
        out[k] = out.get(k, F(0))+x
        if not out[k]:
            del out[k]
    return out


def mscale(a, c):
    return {k: c*x for k, x in a.items() if c*x}


def mmul(a, b):
    out = {}
    for ka, xa in a.items():
        for kb, xb in b.items():
            k = tuple(x+y for x, y in zip(ka, kb))
            out[k] = out.get(k, F(0))+xa*xb
    return {k: x for k, x in out.items() if x}


def mdiff(a, j):
    out = {}
    for k, x in a.items():
        if k[j]:
            kk = list(k)
            kk[j] -= 1
            out[tuple(kk)] = x*k[j]
    return out


def var(j):
    k = [0]*5
    k[j] = 1
    return {tuple(k): F(1)}


def run_checks(root: Path, check_inputs: bool):
    records = []
    for q in (F(1, 3), F(2, 5)):
        c, s = (q+1/q)/2, (1/q-q)/2
        assert c*c-s*s == 1 and s > 0
        for eps in (-1, 1):
            for m in range(4):
                n = 2*m+3
                ch = [F(1, math.factorial(j)) if j % 2 == 0 else F(0) for j in range(n+1)]
                sh = [F(1, math.factorial(j)) if j % 2 else F(0) for j in range(n+1)]
                one = [F(1)]+[F(0)]*n
                dmu = scale(add(ch, scale(one, -1), n), eps)
                outer_shift = scale(add(scale(add(ch, scale(one, -1), n), c), scale(sh, s), n), eps)
                a0 = (F(2), F(3))
                ar = add(scale(one, a0[0]), dmu, n)
                ai = add(scale(one, a0[1]), scale(dmu, -2), n)
                factor = power(dmu, m, n)
                ar, ai = mul(factor, ar, n), mul(factor, ai, n)
                for case, b0, b1 in (
                    ('constant_coefficient_nonzero', (F(1), F(0)), (F(0), F(1))),
                    ('constant_cancels_first_derivative_nonzero', (F(4), F(6)), (F(1), F(-1))),
                ):
                    br = add(scale(one, b0[0]), scale(outer_shift, b1[0]), n)
                    bi = add(scale(one, b0[1]), scale(outer_shift, b1[1]), n)
                    D = add(mul(ar, bi, n), scale(mul(ai, br, n), -1), n)
                    order = next(j for j, x in enumerate(D) if x)
                    d0, d1 = det(a0, b0), det(a0, b1)
                    assert det(b0, b1) != 0
                    predicted_order = 2*m if d0 else 2*m+1
                    predicted_coefficient = F(eps, 2)**m*(d0 if d0 else eps*s*d1)
                    assert order == predicted_order <= 2*m+1
                    assert D[order] == predicted_coefficient
                    dot0 = sum(a*b for a, b in zip(a0, b0))
                    dot1 = sum(a*b for a, b in zip(a0, b1))
                    assert sum(a*a for a in a0)*det(b0, b1) == dot0*d1-dot1*d0
                    records.append({'Q': str(q), 'epsilon': eps, 'inner_common_order': m,
                                    'case': case, 'phase_Wronskian': str(det(b0, b1)),
                                    'actual_series_order': order,
                                    'leading_coefficient': str(D[order]),
                                    'bound_2m_plus_1': 2*m+1})

    alpha, beta, u, v, mu = [var(j) for j in range(5)]
    p3 = madd(mscale(mmul(mmul(mu, mu), mu), F(5, 2)), mscale(mu, F(-3, 2)))
    br = madd(alpha, mmul(mmul(beta, u), p3))
    bi = mmul(mmul(beta, v), p3)
    wr = madd(mmul(br, mdiff(bi, 4)), mscale(mmul(bi, mdiff(br, 4)), -1))
    expected = mmul(mmul(mmul(alpha, beta), v), mdiff(p3, 4))
    assert wr == expected

    reflection = []
    for q in (F(1, 3), F(2, 5)):
        for t in (F(3, 2), F(5, 3), F(-7, 4)):
            inv = 1/t
            second = 1/(q*q*t)
            assert (t+1/t)/2 == (inv+1/inv)/2
            assert 1/second == q*q*t
            reflection.append({'Q': str(q), 't': str(t), 'I_after_J': str(1/second),
                               'Q_squared_t': str(q*q*t)})

    # A polynomial/annular diagnostic only, not an actual physical symbol.
    roots = (F(3, 2), F(5, 2))
    r1, r2 = F(1), F(2)
    pole_order = 1
    w1 = sum(abs(x) < r1 for x in roots)-pole_order
    w2 = sum(abs(x) < r2 for x in roots)-pole_order
    annular_count = sum(r1 < abs(x) < r2 for x in roots)
    assert w2-w1 == annular_count == 1

    inputs = []
    if check_inputs:
        manifest = json.loads((Path(__file__).parent/'INPUT.json').read_text(encoding='utf-8'))
        for item in manifest['local_byte_dependencies']:
            data = (root/item['path']).read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            if digest != item['sha256'] or len(data) != item['bytes']:
                raise ValueError('Input mismatch: '+item['path'])
            inputs.append({**item, 'verified': True, 'executed': False})
    return {
        'research_id': 'WEB-B01-R016/v001',
        'scope': 'Exact structural identities; main statements are proved analytically in RESULT.md',
        'axial_jet_tests': records,
        'reference_actual_formula': {
            'identity': 'Omega_plus = alpha*beta*v*(15*mu^2-3)/2',
            'polynomial_difference': {},
            'old_base_or_solver_recomputed': False,
        },
        'reflection_compositions': reflection,
        'width_index_diagnostic': {'is_physical_symbol': False, 'winding_inner': w1,
                                   'winding_outer': w2, 'zeros_between': annular_count},
        'local_input_hash_checks': inputs,
        'new_actual_numerical_point': None,
        'universal_z_nonzero_implies_D_nonidentical': 'NOT_PROVED',
        'matched_domain_for_all_R010_limits': 'NOT_PROVED',
        'balanced_divisor_checked_on_unknown_branch': False,
        'PDE_discretization': 'NOT_RUN',
        'old_solvers': 'NOT_RUN',
        'independent_audit': 'NOT_RUN',
        'local_rh_action': 'NONE',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--check-local-inputs', action='store_true')
    args = parser.parse_args()
    target = args.out/'symbol_obstruction_checks.json'
    if target.exists():
        raise FileExistsError(str(target))
    result = run_checks(Path(__file__).resolve().parents[2], args.check_local_inputs)
    data = (json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True)+'\n').encode()
    args.out.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    print('R016 exact structural checks: PASS')
    print('Axial critical-jet cases: '+str(len(result['axial_jet_tests'])))
    print('Reference phase Wronskian polynomial identity: EXACT')
    print('New physical point / old solvers / independent audit / RH: NONE / NOT_RUN / NOT_RUN / NONE')
    print('raw_sha256 = '+hashlib.sha256(data).hexdigest())

if __name__ == '__main__':
    main()
