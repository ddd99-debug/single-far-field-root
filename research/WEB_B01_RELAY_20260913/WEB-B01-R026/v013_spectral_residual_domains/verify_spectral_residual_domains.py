#!/usr/bin/env python3
"""Exact algebra for R026/v013. No PDE, root, spectral or continuation solve.
Run: python verify_spectral_residual_domains.py --out NEW_DIRECTORY
Standard library only. Existing raw output is never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path


def add(p, q):
    out = dict(p)
    for n, c in q.items():
        out[n] = out.get(n, Q(0)) + c
    return {n: c for n, c in out.items() if c}


def mul(p, q):
    out = {}
    for i, a in p.items():
        for j, b in q.items():
            out[i+j] = out.get(i+j, Q(0)) + a*b
    return {n: c for n, c in out.items() if c}


def scale(p, q):
    return {n: c*q for n, c in p.items() if c*q}


def integral(p):
    return sum((Q(2, n+1)*c for n, c in p.items() if n % 2 == 0), Q(0))


def ca(x, y):
    return (x[0]+y[0], x[1]+y[1])


def cm(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def cs(x, a):
    return (a*x[0], a*x[1])


def cj(x):
    return (x[0], -x[1])


def cd(x, y):
    return cs(cm(x, cj(y)), 1/(y[0]**2+y[1]**2))


def proof_checks(base: Path):
    sources = []
    for row in json.loads((base/'INPUT.json').read_text())['source_files']:
        data = (base/row['path']).read_bytes()
        got = (len(data), hashlib.sha256(data).hexdigest(),
               hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
        assert got == (row['bytes'], row['sha256'], row['git_blob']), row['path']
        sources.append({**row, 'byte_identity_verified': True})

    P = {3: Q(5, 2), 1: Q(-3, 2)}
    mu = {1: Q(1)}
    test = {0: Q(1)}
    spectral_tangent = []
    for power in range(3):
        value = integral(mul(mu, test))
        assert value == 0
        spectral_tangent.append({'power_of_P3': power, 'integral_mu_P3_power': str(value)})
        test = mul(test, P)
    # P1 cannot be cancelled by the three spectral correction directions.
    assert integral(mul(mu, mu)) == Q(2, 3)

    sinp = {2*j+1: Q((-1)**j, factorial(2*j+1)) for j in range(8)}
    cosp = {2*j: Q((-1)**j, factorial(2*j)) for j in range(9)}
    A = {0: Q(15), 2: Q(-6)}
    B = {3: Q(1), 1: Q(-15)}
    r4y3 = add(scale(mul(A, cosp), Q(-1)), mul(B, sinp))
    r4j3 = add(mul(A, sinp), mul(B, cosp))
    assert r4y3[0] == -15
    assert all(r4j3.get(j, 0) == 0 for j in range(7))
    assert r4j3[7] == Q(1, 105)
    pole = {'r4_y3_constant': str(r4y3[0]),
            'r4_j3_first_power': 7, 'r4_j3_first_coefficient': str(r4j3[7]),
            'composed_orders': [{'multiplicity': j, 'pole_order': 4*j} for j in range(1, 7)],
            'actual_complex_roots_computed': False}

    phase = []
    v = Q(1, 10)
    for u in (Q(-2), Q(0), Q(3, 7), Q(5, 2)):
        for pv in (Q(-1), Q(0), Q(2, 3)):
            alpha, beta, a0, a3, ell, h = Q(-2, 7), Q(5, 3), Q(7, 5), Q(-3, 2), Q(2, 9), Q(11, 8)
            c = (u, v)
            gamma = ca((alpha, Q(0)), cs(c, beta*pv))
            f = ca((a0, Q(0)), cs(c, a3*pv))
            actual = cm(cj(gamma), f)[1]
            expected = v*pv*(alpha*a3-beta*a0)
            assert actual == expected
            lifted = cs(c, ell/(alpha*v))
            assert cm(cj(gamma), lifted)[1] == ell
            N = cs(gamma, h)
            numerator = ca(cm(cj(c), N), cs(cm(c, cj(N)), Q(-1)))
            restored = cd(numerator, (Q(0), -2*alpha*v))
            assert restored == (h, Q(0))
            phase.append({'u': str(u), 'P_value': str(pv), 'full_phase_identity': str(actual),
                          'lifted_phase': str(ell), 'restored_real_h': str(h)})

    cubic = []
    for b in (Q(2), Q(3), Q(7, 2)):
        # These b values are algebra inputs, not the frozen physical radius.
        alpha, beta = Q(-2, 7), Q(5, 3)
        d20, d23 = -2*alpha/b, -2*beta/b
        d30 = (6/b**2-1)*alpha
        d33 = (18/b**2-1)*beta
        assert alpha*beta-beta*alpha == 0
        assert alpha*d23-beta*d20 == 0
        leading = (alpha*d33-beta*d30)/6
        assert leading == 2*alpha*beta/b**2
        cubic.append({'b_algebra_only': str(b), 'third_Taylor_coefficient': str(leading),
                      'actual_physical_radius': False})

    widths = []
    for q in (Q(1, 8), Q(1, 5), Q(1, 3)):
        H = Q(2)/q
        rho = q*H
        for n in (2, 5, 10):
            assert rho**n/(q**(n+1)*H**(n+3)) == 1/(q*H**3)
        for shift in (2, 4, 6):
            assert rho**(-shift) <= 1
        assert rho**3 > 1  # backward shift cost must be kept
        widths.append({'q': str(q), 'H': str(H), 'rho': str(rho),
                       'normalized_RHS_factor': str(1/(q*H**3)),
                       'backward_shift_multiplier': str(rho**3),
                       'actual_auxiliary_radii': False})
    return {
        'research_id': 'WEB-B01-R026/v013_spectral_residual_domains',
        'sources': sources,
        'spectral_tangent_integrals': spectral_tangent,
        'exact_spherical_pole_algebra': pole,
        'phase_lift_and_Bezout_instances': phase,
        'radial_ODE_cubic_checks': cubic,
        'paired_finite_width_checks': widths,
        'PDE_spectral_curve_computed': False,
        'actual_tail_cutoff_or_low_row_rank_computed': False,
        'actual_new_physical_zero': None,
        'general_proof_certified_by_finite_checks': False,
        'old_scripts_executed': False,
        'independent_audit': 'NOT_RUN',
        'local_RH_action': 'NONE'
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    target = args.out/'spectral_residual_domain_checks.json'
    if target.exists():
        raise FileExistsError(target)
    data = proof_checks(Path(__file__).resolve().parent)
    encoded = (json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True)+'\n').encode()
    args.out.mkdir(parents=True, exist_ok=True)
    target.write_bytes(encoded)
    print('PASS: new spectral-tangent, pole, phase-lift and paired-width algebra')
    print('No old root/second-order solver, PDE curve, physical zero, RH or independent audit')
    print('raw_sha256 = '+hashlib.sha256(encoded).hexdigest())


if __name__ == '__main__':
    main()
