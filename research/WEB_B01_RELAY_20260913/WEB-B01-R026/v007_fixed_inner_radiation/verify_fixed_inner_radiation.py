#!/usr/bin/env python3
"""Exact algebra for R026/v007, not a PDE or physical-point certificate.
Run: python verify_fixed_inner_radiation.py --out NEW_DIRECTORY
Only the standard library is used. Existing raw output is never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path

Poly = dict[int, Q]

def clean(p: Poly) -> Poly:
    return {i: a for i, a in p.items() if a}

def add(p: Poly, q: Poly) -> Poly:
    r = dict(p)
    for i, a in q.items():
        r[i] = r.get(i, Q(0)) + a
    return clean(r)

def scale(p: Poly, a: Q) -> Poly:
    return clean({i: a*b for i, b in p.items()})

def mul(p: Poly, q: Poly) -> Poly:
    r: Poly = {}
    for i, a in p.items():
        for j, b in q.items():
            r[i+j] = r.get(i+j, Q(0)) + a*b
    return clean(r)

def evaluate(p: Poly, t: Q) -> Q:
    return sum((a*t**i for i, a in p.items()), Q(0))

def integrate(p: Poly) -> Q:
    return sum((a*Q(2, i+1) for i, a in p.items() if i % 2 == 0), Q(0))

def pack(p: Poly) -> dict[str, str]:
    return {str(i): str(a) for i, a in sorted(p.items())}

# Five independent real symbols ur, ui, wr, wi, s for the full scalar identity.
MP = dict[tuple[int, ...], Q]

def variable(i: int) -> MP:
    m = [0]*5
    m[i] = 1
    return {tuple(m): Q(1)}

def madd(p: MP, q: MP) -> MP:
    r = dict(p)
    for i, a in q.items():
        r[i] = r.get(i, Q(0)) + a
    return {i: a for i, a in r.items() if a}

def mneg(p: MP) -> MP:
    return {i: -a for i, a in p.items()}

def mmul(p: MP, q: MP) -> MP:
    r: MP = {}
    for i, a in p.items():
        for j, b in q.items():
            m = tuple(x+y for x, y in zip(i, j))
            r[m] = r.get(m, Q(0)) + a*b
    return {i: a for i, a in r.items() if a}


def run(base: Path) -> dict:
    rows = []
    for row in json.loads((base/'INPUT.json').read_text(encoding='utf-8'))['source_files']:
        b = (base/row['path']).read_bytes()
        sha = hashlib.sha256(b).hexdigest()
        git = hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if (len(b), sha, git) != (row['bytes'], row['sha256'], row['git_blob']):
            raise ValueError('Frozen source mismatch: '+row['path'])
        rows.append({**row, 'verified': True, 'executed': False})

    # Full Vandermonde polynomial of (mu-1,mu+1,1-mu,-mu-1).
    frequencies = [{0: Q(-1), 1: Q(1)}, {0: Q(1), 1: Q(1)},
                   {0: Q(1), 1: Q(-1)}, {0: Q(-1), 1: Q(-1)}]
    determinant: Poly = {0: Q(1)}
    for i in range(4):
        for j in range(i+1, 4):
            determinant = mul(determinant, add(frequencies[j], scale(frequencies[i], Q(-1))))
    assert determinant == {2: Q(64), 4: Q(-64)}
    frequency_cases = []
    for mu in (Q(-3, 4), Q(-1, 2), Q(1, 3), Q(2, 3)):
        values = [evaluate(p, mu) for p in frequencies]
        assert len(set(values)) == 4 and all(values)
        frequency_cases.append({'mu': str(mu), 'frequencies_divided_by_k': [str(x) for x in values],
                                'Vandermonde': str(evaluate(determinant, mu))})
    collision_cases = []
    for mu in (Q(-1), Q(0), Q(1)):
        values = [evaluate(p, mu) for p in frequencies]
        assert len(set(values)) < 4
        collision_cases.append({'mu': str(mu), 'distinct_count': len(set(values))})

    # Incoming/outgoing leading coefficients of sin(x-l*pi/2): exact Gaussian rationals.
    def cm(a, b):
        return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
    def ipow(n):
        return ((Q(1),Q(0)),(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1)))[n % 4]
    half_over_i = (Q(0), Q(-1, 2))
    minus_half_over_i = (Q(0), Q(1, 2))
    leading = []
    for ell in (0, 3):
        out = cm(ipow(-ell), half_over_i)
        inc = cm(ipow(ell), minus_half_over_i)
        if ell == 0:
            assert out == (Q(0), Q(-1, 2)) and inc == (Q(0), Q(1, 2))
        else:
            assert out == inc == (Q(1, 2), Q(0))
        leading.append({'ell': ell, 'outgoing_coefficient_times_k': [str(x) for x in out],
                        'incoming_coefficient_times_k': [str(x) for x in inc]})
    P3 = {1: Q(-3, 2), 3: Q(5, 2)}
    assert integrate(P3) == 0 and integrate(mul(P3, P3)) == Q(2, 7)

    ur, ui, wr, wi, s = [variable(i) for i in range(5)]
    fr = madd(ur, mmul(s, wr))
    fi = madd(ui, mmul(s, wi))
    left = madd(mmul(ui, fr), mneg(mmul(ur, fi)))
    J = madd(mmul(ui, wr), mneg(mmul(ur, wi)))
    assert left == mmul(s, J)

    # Full explicit scalar models u(t)=t,w(t)=1+i*t^(n-1), not Helmholtz fields.
    # A=B=C=1, d=1/2, c=min(1/2,2^(-(n-1))). Squared inequalities are exact.
    scalar_cases = []
    for n in range(1, 7):
        c = min(Q(1, 2), Q(1, 2**(n-1)))
        for sp in (Q(-1, 2), Q(-1, 5), Q(1, 9), Q(2, 3)):
            for tp in (Q(0), sp/4, -sp/4, sp, -sp, Q(3, 4), Q(-3, 4)):
                lhs = (tp+sp)**2+sp**2*tp**(2*n-2)
                rhs = c*c*abs(sp)**(2*n)
                assert lhs >= rhs
                branch = 'small_displacement' if abs(tp) <= abs(sp)/2 else 'phase_identity'
                scalar_cases.append({'n': n, 's': str(sp), 't': str(tp), 'c': str(c),
                                     'modulus_squared': str(lhs), 'bound_squared': str(rhs), 'branch': branch})

    # Curved-source escape: x=-t,a=t^2,b=t is an exact zero, while each straight line isolates 0.
    t = {1: Q(1)}
    x = scale(t, Q(-1))
    a = {2: Q(1)}
    b = t
    assert add(x, b) == {} and add(a, mul(b, x)) == {}
    toy_cases = []
    for A, B in ((Q(0), Q(1)), (Q(1, 10), Q(1)), (Q(1, 100), Q(1)), (Q(-2), Q(3))):
        imaginary = {1: A, 2: -B*B}
        imaginary = clean(imaginary)
        if A:
            second_zero = A/(B*B)
            assert evaluate(imaginary, second_zero) == 0
        else:
            second_zero = None
            assert imaginary == {2: -B*B}
        toy_cases.append({'A': str(A), 'B': str(B), 'remaining_imaginary_polynomial': pack(imaginary),
                          'second_intersection_parameter': None if second_zero is None else str(second_zero)})

    return {
        'research_id': 'WEB-B01-R026/v007_fixed_inner_radiation',
        'frozen_sources': rows,
        'frequency_Vandermonde_polynomial': pack(determinant),
        'frequency_cases': frequency_cases, 'frequency_collision_cases': collision_cases,
        'fixed_mode_leading_coefficients': leading,
        'P3_integral': '0', 'P3_squared_integral': '2/7',
        'full_scalar_residual_identity_verified_as_polynomial': True,
        'scalar_models': scalar_cases, 'scalar_models_are_Helmholtz_records': False,
        'scalar_sample_checks_prove_general_bound': False,
        'curved_source_zero_arc_exact': True, 'straight_line_toy_cases': toy_cases,
        'toy_is_a_physical_record': False,
        'actual_reference_phase_contact_order': None,
        'actual_witness_point': None, 'actual_constants_computed': False,
        'new_physical_zero_or_full_continuation': None,
        'general_PDE_proof_certified_by_script': False,
        'old_scripts_executed': False, 'independent_audit': 'NOT_RUN', 'local_RH_action': 'NONE',
        'scope': 'Exact algebra of the four-frequency argument, incoming signs, scalar identity and non-physical counterchecks only. The continuum PDE and nonlinear estimates are proved in RESULT.'
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    target = args.out/'fixed_inner_radiation_checks.json'
    if target.exists():
        raise FileExistsError(target)
    report = run(Path(__file__).resolve().parent)
    raw = (json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True)+'\n').encode()
    args.out.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    print('R026/v007 exact phase-frequency, full scalar identity and curved-source countercheck: PASS')
    print('Four-frequency polynomial; fixed l=0,3 signs; 168 rational scalar cases; exact curved zero arc')
    print('No actual PDE solve, witness point, phase-contact order, new zero, old solver, RH or independent review')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())

if __name__ == '__main__':
    main()
