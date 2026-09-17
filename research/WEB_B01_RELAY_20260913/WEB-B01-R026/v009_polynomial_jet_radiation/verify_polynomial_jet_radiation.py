#!/usr/bin/env python3
"""Exact coefficient checks for R026/v009; not a PDE, zero or inverse certificate.
Run: python verify_polynomial_jet_radiation.py --out NEW_DIRECTORY
Python standard library only. Existing output is never overwritten.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from fractions import Fraction as Q
from pathlib import Path

# Polynomials in three formal real variables with rational coefficients.
P = dict[tuple[int, int, int], Q]
Z = (0, 0, 0)
def clean(p: P) -> P: return {n: c for n, c in p.items() if c}
def const(c: int | Q) -> P: return {Z: Q(c)} if c else {}
def var(i: int) -> P:
    n = [0, 0, 0]; n[i] = 1
    return {tuple(n): Q(1)}
def add(p: P, q: P) -> P:
    r = dict(p)
    for n, c in q.items(): r[n] = r.get(n, Q(0)) + c
    return clean(r)
def scale(p: P, c: int | Q) -> P: return clean({n: c*v for n, v in p.items()})
def mul(p: P, q: P) -> P:
    r: P = {}
    for n, c in p.items():
        for m, d in q.items():
            k = tuple(x+y for x, y in zip(n, m))
            r[k] = r.get(k, Q(0)) + c*d
    return clean(r)
def power(p: P, n: int) -> P:
    r = const(1)
    for _ in range(n): r = mul(r, p)
    return r
def pack(p: P) -> list[dict]:
    return [{'exponents': list(n), 'coefficient': str(c)} for n, c in sorted(p.items())]
def degree(p: P) -> int: return max((sum(n) for n in p), default=-1)
def savg(p: P) -> P:
    """Exact rotation average on S^2 about the third axis, RESULT (20)."""
    mu = var(2); one_minus = add(const(1), scale(power(mu, 2), -1)); out = {}
    for (a2, b2, c), coeff in p.items():
        if a2 % 2 or b2 % 2: continue
        a, b = a2//2, b2//2
        fac = Q(math.factorial(2*a)*math.factorial(2*b),
                4**(a+b)*math.factorial(a)*math.factorial(b)*math.factorial(a+b))
        term = mul(power(one_minus, a+b), power(mu, c))
        out = add(out, scale(term, coeff*fac))
    return out

def series_mul(a: list[P], b: list[P], n: int) -> list[P]:
    out = [{} for _ in range(n+1)]
    for i, p in enumerate(a):
        for j, q in enumerate(b):
            if i+j <= n: out[i+j] = add(out[i+j], mul(p, q))
    return out

def series_power(a: list[P], k: int, n: int) -> list[P]:
    r = [const(1)] + [{} for _ in range(n)]
    for _ in range(k): r = series_mul(r, a, n)
    return r

# Complex polynomial pairs, with coefficient conjugation rather than spatial reflection.
def cadd(a, b): return add(a[0], b[0]), add(a[1], b[1])
def cneg(a): return scale(a[0], -1), scale(a[1], -1)
def cc(a): return a[0], scale(a[1], -1)
def cm(a, b):
    return (add(mul(a[0], b[0]), scale(mul(a[1], b[1]), -1)),
            add(mul(a[0], b[1]), mul(a[1], b[0])))

def run(base: Path) -> dict:
    frozen = []
    for row in json.loads((base/'INPUT.json').read_text(encoding='utf-8'))['source_files']:
        data = (base/row['path']).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        blob = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        if (len(data), digest, blob) != (row['bytes'], row['sha256'], row['git_blob']):
            raise ValueError('Source byte mismatch: '+row['path'])
        frozen.append({**row, 'verified': True, 'old_script_executed': False})
    x, y, mu = [var(i) for i in range(3)]
    sphere = add(add(power(x, 2), power(y, 2)), power(mu, 2))
    averages = []
    for n in range(11):
        got = savg(power(sphere, n)); assert got == const(1)
        averages.append({'sphere_power': n, 'complete_average': pack(got)})
    assert savg(mul(x, power(mu, 2))) == {}
    assert savg(mul(power(x, 2), power(y, 2))) == scale(power(add(const(1), scale(power(mu, 2), -1)), 2), Q(1, 8))

    # Formal radial ellipsoid equation: r^2 A_q -2r B_q + C_q=0 on S^2.
    # a=2 is an algebra test value, NOT a recomputation of the project's radius.
    a = Q(2); max_order = 6
    B = [[Q(1, 3), Q(1, 7), Q(-1, 9)],
         [Q(1, 7), Q(-1, 4), Q(1, 11)],
         [Q(-1, 9), Q(1, 11), Q(1, 5)]]
    vv = [Q(1, 3), Q(-1, 5), Q(1, 7)]
    w = [x, y, mu]
    bq: P = {}; bv: P = {}; cv = Q(0)
    for i in range(3):
        for j in range(3):
            bq = add(bq, scale(mul(w[i], w[j]), B[i][j]))
            bv = add(bv, scale(w[i], B[i][j]*vv[j]))
            cv += vv[i]*B[i][j]*vv[j]
    wv = {}
    for i in range(3): wv = add(wv, scale(w[i], vv[i]/a**2))
    aq = [const(1/a**2), bq] + [{}]*(max_order-1)
    bseries = [{}, wv, bv] + [{}]*(max_order-2)
    cseries = [const(-1), {}, const(sum(v*v for v in vv)/a**2), const(cv)] + [{}]*(max_order-3)
    radial = [const(a)] + [{} for _ in range(max_order)]
    jet_rows = []
    for n in range(1, max_order+1):
        lhs = series_mul(series_mul(radial, radial, max_order), aq, max_order)
        rb = series_mul(radial, bseries, max_order)
        coefficient = add(add(lhs[n], scale(rb[n], -2)), cseries[n])
        radial[n] = scale(coefficient, -a/2)
        jet_rows.append({'order': n, 'polynomial_degree': degree(radial[n]),
                         'terms': len(radial[n]), 'division_constant': str(2/a)})
    lhs = series_mul(series_mul(radial, radial, max_order), aq, max_order)
    rb = series_mul(radial, bseries, max_order)
    assert all(add(add(lhs[n], scale(rb[n], -2)), cseries[n]) == {} for n in range(max_order+1))

    # Full trace composition, including all mixed terms and factorials.
    # U_j^(q)(a,omega) is represented here by an explicitly chosen polynomial.
    nmax = 6
    kap = [{}] + [add(scale(power(mu, j), Q(1, j+1)), scale(x, Q((-1)**j, j+2))) for j in range(1, nmax+1)]
    d = {(j, q): add(scale(power(mu, j+q), Q(j+1, q+1)), scale(y, Q(q+1, j+2)))
         for j in range(nmax+1) for q in range(nmax+1-j)}
    # Route 1: compose monomials through exact truncated series multiplication.
    composed = [{} for _ in range(nmax+1)]
    for (j, q), deriv_poly in d.items():
        term = series_power(kap, q, nmax)
        for n in range(j, nmax+1):
            composed[n] = add(composed[n], scale(mul(deriv_poly, term[n-j]), Q(1, math.factorial(q))))
    # Route 2: explicit ordered compositions of n-j into q positive indices.
    def compositions(total, parts):
        if parts == 0:
            if total == 0: yield ()
            return
        for first in range(1, total-parts+2):
            for rest in compositions(total-first, parts-1): yield (first,)+rest
    chains = []
    for n in range(nmax+1):
        result = d[(n, 0)].copy(); count = 0
        for j in range(n):
            for q in range(1, n-j+1):
                for comp in compositions(n-j, q):
                    term = d[(j, q)]
                    for index in comp: term = mul(term, kap[index])
                    result = add(result, scale(term, Q(1, math.factorial(q)))); count += 1
        assert result == composed[n]
        chains.append({'order': n, 'all_mixed_composition_terms': count, 'polynomial_identity': True})

    # Complete real-shape elimination identity, not just its leading coefficient.
    p3 = scale(add(scale(power(mu, 3), 5), scale(mu, -3)), Q(1, 2))
    cancel_rows = []
    for u in (Q(-2), Q(0), Q(3, 7)):
        gamma = add(const(-1), scale(p3, 2*u)), scale(p3, Q(1, 5))
        h = add(power(x, 2), scale(mul(y, mu), Q(2, 3)))
        V = add(power(mu, 4), x), add(const(2), power(mu, 3))
        R = add(power(y, 3), mu), add(x, power(mu, 2))
        z = const(Q(2, 7)), const(Q(-3, 5))
        F = cadd(cadd(cm(gamma, (h, {})), cm(z, V)), R)
        left = cadd(cm(cc(gamma), F), cneg(cm(gamma, cc(F))))
        right = cadd(cadd(cm(cm(z, cc(gamma)), V), cneg(cm(cm(cc(z), gamma), cc(V)))),
                     cadd(cm(cc(gamma), R), cneg(cm(gamma, cc(R)))))
        assert left == right
        cancel_rows.append({'u_model': str(u), 'full_cancellation': True, 'shape_term_removed_exactly': True})
    return {'research_id': 'WEB-B01-R026/v009_polynomial_jet_radiation',
            'frozen_sources': frozen, 'rotation_average_identities': averages,
            'nonaxisymmetric_ellipsoid_jets': jet_rows,
            'ellipsoid_equation_remainder_through_order': max_order,
            'ellipsoid_complete_remainder_zero': True, 'boundary_chain_checks': chains,
            'real_shape_cancellation_checks': cancel_rows,
            'algebra_test_radius_is_project_radius': False,
            'computed_actual_field_or_zero': False, 'computed_Lojasiewicz_exponent': None,
            'computed_uniform_neighborhood': None,
            'general_PDE_and_analytic_geometry_proof_certified_by_code': False,
            'old_scripts_executed': False, 'independent_audit': 'NOT_RUN', 'local_RH_action': 'NONE'}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args(); target = args.out/'polynomial_jet_radiation_checks.json'
    if target.exists(): raise FileExistsError(target)
    data = run(Path(__file__).resolve().parent)
    raw = (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode()
    args.out.mkdir(parents=True, exist_ok=True); target.write_bytes(raw)
    print('R026/v009 exact rotation, full trace chains, ellipsoid jets and phase elimination: PASS')
    print('11 rotation identities; 6 nonaxisymmetric ellipsoid jets; 7 full trace chains; 3 cancellations')
    print('No actual PDE solve, old root/second-order solver, new physical zero, RH or independent audit')
    print('raw_sha256 = '+hashlib.sha256(raw).hexdigest())
if __name__ == '__main__': main()
