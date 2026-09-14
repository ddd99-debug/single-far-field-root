#!/usr/bin/env python3
"""R020 exact checks; not a PDE solver or a validator of uniform analytic regularity.

Usage: python verify_uniform_collar.py --out NEW_DIRECTORY
Checks frozen source bytes, the full variable-radial coordinate identity,
Taylor coefficient recurrence, exact scalar Helmholtz instances, and full tails.
Only Python's standard library is required. Existing outputs are not overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

Poly = dict[tuple[int, int], F]  # (power of t, power of mu)

def clean(p: Poly) -> Poly:
    return {a: b for a, b in p.items() if b}

def add(*ps: Poly) -> Poly:
    q: Poly = {}
    for p in ps:
        for a, b in p.items():
            q[a] = q.get(a, F(0)) + b
    return clean(q)

def scale(p: Poly, b: F | int) -> Poly:
    return clean({a: b * x for a, x in p.items()})

def mul(*ps: Poly) -> Poly:
    q: Poly = {(0, 0): F(1)}
    for p in ps:
        new: Poly = {}
        for a, x in q.items():
            for b, y in p.items():
                c = (a[0] + b[0], a[1] + b[1])
                new[c] = new.get(c, F(0)) + x * y
        q = clean(new)
    return q

def deriv(p: Poly, axis: int) -> Poly:
    q: Poly = {}
    for a, x in p.items():
        if a[axis]:
            b = list(a)
            b[axis] -= 1
            q[tuple(b)] = x * a[axis]
    return q

def coeff_t(p: Poly, n: int) -> Poly:
    if n < 0:
        return {}
    return {(0, j): v for (i, j), v in p.items() if i == n}

def pack(p: Poly) -> list[dict[str, int | str]]:
    return [{'t': i, 'mu': j, 'coefficient': str(x)}
            for (i, j), x in sorted(p.items())]

ONE: Poly = {(0, 0): F(1)}
T: Poly = {(1, 0): F(1)}
MU: Poly = {(0, 1): F(1)}
Z = add(ONE, scale(mul(MU, MU), -1))

def lap(p: Poly) -> Poly:
    return add(mul(Z, deriv(deriv(p, 1), 1)),
               scale(mul(MU, deriv(p, 1)), -2))

def operator(r: Poly, v: Poly, k: F) -> Poly:
    R = add(r, T)
    dr = deriv(r, 1)
    g = mul(Z, dr, dr)
    return add(
        mul(add(mul(R, R), g), deriv(deriv(v, 0), 0)),
        mul(add(scale(R, 2), scale(lap(r), -1)), deriv(v, 0)),
        scale(mul(Z, dr, deriv(deriv(v, 0), 1)), -2),
        lap(v), scale(mul(R, R, v), k * k))

def recurrence_lhs(r: Poly, vs: list[Poly], k: F, n: int) -> Poly:
    def v(j: int) -> Poly:
        return vs[j] if 0 <= j < len(vs) else {}
    dr = deriv(r, 1)
    a = add(mul(r, r), mul(Z, dr, dr))
    return add(
        scale(mul(a, v(n+2)), (n+1)*(n+2)),
        scale(mul(add(scale(r, 2*(n+1)), scale(lap(r), -1)), v(n+1)), n+1),
        scale(mul(Z, dr, deriv(v(n+1), 1)), -2*(n+1)),
        lap(v(n)), scale(v(n), n*(n+1)),
        scale(mul(r, r, v(n)), k*k),
        scale(mul(r, v(n-1)), 2*k*k), scale(v(n-2), k*k))

def check_sources(base: Path) -> list[dict]:
    manifest = json.loads((base/'INPUT.json').read_text(encoding='utf-8'))
    records = []
    for item in manifest['byte_dependencies']:
        b = (base/item['path']).read_bytes()
        h = hashlib.sha256(b).hexdigest()
        g = hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if len(b) != item['bytes'] or h != item['sha256'] or g != item['git_blob']:
            raise ValueError('Frozen input mismatch: '+item['path'])
        records.append({**item, 'verified': True, 'executed': False})
    return records

def run(base: Path) -> dict:
    coord = []
    rec = []
    total_coefficients = 0
    for degree in (0, 1, 2, 3):
        r = {(0, 0): F(2)}
        for j in range(1, degree+1):
            r[(0, j)] = F((-1)**(j+1), 10*(j+1))
        for k in (F(1), F(3, 2)):
            R = add(r, T)
            dr, ddr = deriv(r, 1), deriv(deriv(r, 1), 1)
            a = add(mul(R, R), mul(Z, dr, dr))
            b = add(scale(R, 2), scale(lap(r), -1))
            e = add(R, mul(MU, dr))
            # Exact residual after factoring exp(i*k*(r(mu)+t)*mu).
            real = add(scale(mul(a, MU, MU), -k*k),
                       scale(mul(Z, dr, MU, e), 2*k*k),
                       scale(mul(Z, e, e), -k*k), scale(mul(R, R), k*k))
            imag = add(scale(mul(b, MU), k), scale(mul(Z, dr), -2*k),
                       scale(mul(Z, add(scale(dr, 2), mul(MU, ddr))), k),
                       scale(mul(MU, e), -2*k))
            assert not real and not imag
            coord.append({'r': pack(r), 'k': str(k), 'normalized_plane_wave_residual_real': [],
                          'normalized_plane_wave_residual_imaginary': [],
                          'role': 'operator identity only; not an inner-zero plane-wave pair'})
            vs = []
            for n in range(8):
                vs.append({(0, j): F((-1)**(n+j)*(n+1), (j+1)*(n+2))
                           for j in range(1 + (n % 5))})
            V = add(*[{(n, j): x for (_, j), x in vn.items()}
                      for n, vn in enumerate(vs)])
            lhs = operator(r, V, k)
            rows = []
            for n in range(len(vs)+2):
                diff = add(coeff_t(lhs, n), scale(recurrence_lhs(r, vs, k, n), -1))
                assert not diff
                rows.append({'n': n, 'coefficient_difference': []})
                total_coefficients += 1
            rec.append({'r': pack(r), 'k': str(k), 'all_rows_of_test_polynomial': rows,
                        'general_all_n_identity_proof': 'RESULT.md (11)-(13)'})

    radial = []
    for a in (F(1), F(2), F(5, 3)):
        for k in (F(1), F(3, 2)):
            coeffs = []
            for n in range(21):
                c = F(0)
                for m in range((n-1)//2 + 1):
                    j = 2*m+1
                    if j <= n:
                        c += F((-1)**m, math.factorial(j))*k**j * F((-1)**(n-j), 1)/a**(n-j+1)
                coeffs.append(c)
            assert coeffs[0] == 0 and coeffs[1] == k/a
            for n in range(19):
                get = lambda j: coeffs[j] if j >= 0 else F(0)
                row = (a*a*(n+2)*(n+1)*get(n+2) + 2*a*(n+1)**2*get(n+1)
                       +(n*(n+1)+k*k*a*a)*get(n) + 2*k*k*a*get(n-1)+k*k*get(n-2))
                assert row == 0
            radial.append({'a': str(a), 'k': str(k),
                           'exact_function': 'sin(k*t)/(a+t)',
                           'coefficients': [str(x) for x in coeffs],
                           'recurrence_rows_checked': 19,
                           'role': 'exact radial homogeneous Helmholtz function; no new original-source two-wall point'})

    tails = []
    for theta in (F(1, 8), F(1, 4), F(1, 2), F(3, 4)):
        for n in (1, 2, 5, 10):
            cut = n+9
            tail = theta**(n+1)/(1-theta)
            dtail = theta**n*(n+1-n*theta)/(1-theta)**2
            partial = sum((theta**j for j in range(n+1, cut+1)), F(0))
            dpartial = sum((j*theta**(j-1) for j in range(n+1, cut+1)), F(0))
            rest = theta**(cut+1)/(1-theta)
            drest = theta**cut*(cut+1-cut*theta)/(1-theta)**2
            assert tail == partial+rest and dtail == dpartial+drest
            tails.append({'theta': str(theta), 'N': n,
                          'full_value_tail': str(tail), 'full_derivative_tail': str(dtail),
                          'partial_sum_plus_exact_infinite_tail_verified': True})

    loss = []
    for ratio in (F(3, 2), F(2)):
        for ell in (0, 1, 4, 12, 32):
            g = ratio**(ell+1)
            assert g >= 1 and (ell == 0 or g > ratio)
            loss.append({'a_over_c': str(ratio), 'ell': ell, 'leading_radial_amplification': str(g),
                         'this_is_not_a_computed_Hankel_ratio': True})

    return {'research_id': 'WEB-B01-R020/v001',
            'scope': 'Exact identities and infinite-tail algebra; does not numerically certify the analytic collar theorem.',
            'frozen_sources': check_sources(base),
            'variable_radial_operator_plane_wave_tests': coord,
            'coefficient_recurrence_tests': rec,
            'total_recurrence_coefficients_compared': total_coefficients,
            'exact_radial_function_tests': radial,
            'infinite_tail_tests': tails,
            'arbitrary_boundary_data_width_diagnostic': loss,
            'uniform_collar_radius_numeric': None,
            'uniform_Cauchy_bound_numeric': None,
            'unknown_limit_chi_budget_verified': False,
            'new_original_source_double_zero_point': None,
            'old_solver_execution': 'NOT_RUN', 'PDE_discretization': 'NOT_RUN',
            'independent_audit': 'NOT_RUN', 'local_rh_action': 'NONE'}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    target = args.out/'uniform_collar_checks.json'
    if target.exists():
        raise FileExistsError(str(target))
    data = run(Path(__file__).resolve().parent)
    b = (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode('utf-8')
    args.out.mkdir(parents=True, exist_ok=True)
    target.write_bytes(b)
    print('R020 exact coordinate/recurrence/tail checks: PASS')
    print('Variable-radial plane-wave identities: '+str(len(data['variable_radial_operator_plane_wave_tests'])))
    print('Recurrence polynomial coefficients: '+str(data['total_recurrence_coefficients_compared']))
    print('Exact radial-function cases: '+str(len(data['exact_radial_function_tests'])))
    print('Infinite-tail identities: '+str(len(data['infinite_tail_tests'])))
    print('Uniform radius / actual chi budget / new physical point: NOT_NUMERIC / NOT_VERIFIED / NONE')
    print('Old solvers / independent audit / local RH: NOT_RUN / NOT_RUN / NONE')
    print('raw_sha256 = '+hashlib.sha256(b).hexdigest())

if __name__ == '__main__':
    main()
