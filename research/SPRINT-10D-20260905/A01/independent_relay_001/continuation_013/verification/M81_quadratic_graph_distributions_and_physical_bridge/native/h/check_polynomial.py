"""Exact polynomial identities and explicitly finite divisor counterattacks."""
from fractions import Fraction as R
from dataclasses import dataclass
from pathlib import Path
from math import factorial
import argparse
import json
from flint import fmpq, fmpq_mat


@dataclass(frozen=True)
class C:
    a: R = R(0)
    b: R = R(0)

    @staticmethod
    def cast(v):
        return v if isinstance(v, C) else C(R(v))

    def __add__(self, v):
        v = C.cast(v)
        return C(self.a+v.a, self.b+v.b)
    __radd__ = __add__

    def __neg__(self):
        return C(-self.a, -self.b)

    def __sub__(self, v):
        return self + (-C.cast(v))

    def __mul__(self, v):
        v = C.cast(v)
        return C(self.a*v.a-self.b*v.b, self.a*v.b+self.b*v.a)
    __rmul__ = __mul__


I = C(R(0), R(1))
ZERO = C()


def tidy(p):
    return {e: c for e, c in p.items() if c != ZERO}


def mono(e, c=1):
    return tidy({tuple(e): C.cast(c)})


def add(*polys):
    out = {}
    for p in polys:
        for e, c in p.items():
            out[e] = out.get(e, ZERO)+c
    return tidy(out)


def scale(p, c):
    c = C.cast(c)
    return tidy({e: c*v for e, v in p.items()})


def mul(p, q):
    out = {}
    for e, c in p.items():
        for f, d in q.items():
            g = tuple(e[j]+f[j] for j in range(3))
            out[g] = out.get(g, ZERO)+c*d
    return tidy(out)


def diff(p, axis):
    out = {}
    for e, c in p.items():
        if e[axis]:
            f = list(e)
            f[axis] -= 1
            out[tuple(f)] = c*e[axis]
    return tidy(out)


def lap(p, axes=(0, 1, 2)):
    return add(*(diff(diff(p, j), j) for j in axes))


def operator(p):
    return add(lap(p), scale(diff(p, 2), 2*I))


def series_A(p):
    # k=1. sqrt(1+Delta_y)-1 terminates on transverse polynomials.
    cur = p
    out = {}
    binom = R(1)
    n = 0
    while cur:
        n += 1
        cur = lap(cur, (0, 1))
        binom *= (R(1, 2)-(n-1))/n
        out = add(out, scale(cur, binom))
    return out


def propagate(q):
    out = {}
    cur = q
    im = C(1)
    m = 0
    while cur:
        out = add(out, scale(mul(mono((0, 0, m)), cur),
                             im*R(1, factorial(m))))
        cur = series_A(cur)
        m += 1
        im = im*I
    return out


def weighted(p, degree, d):
    return {e: c for e, c in p.items() if e[0]+e[1]+d*e[2] == degree}


def exponents(N):
    return [(a, b, c) for total in range(N+1)
            for a in range(total+1) for b in range(total-a+1)
            for c in [total-a-b]]


def identities():
    count = 0
    for a in range(11):
        for b in range(11-a):
            p = propagate(mono((a, b, 0)))
            assert not operator(p)
            count += 1
            assert all(e[0]+e[1]+2*e[2] <= a+b for e in p)
            count += 1
    # Quartic elimination in formal variables S,D,k (same polynomial ring).
    S, D, k = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
    S2, D2, k2 = mul(S, S), mul(D, D), mul(k, k)
    CC = add(scale(k2, R(1, 2)), scale(S2, -1), scale(mul(k, S), 2*I))
    expr = add(mul(add(scale(k, 2*I), scale(S, -6)), CC),
               scale(mul(D2, add(scale(S, 3), scale(k, -5*I))), -1))
    E1 = mul(S, add(scale(S2, 6), scale(k2, -7), scale(D2, -3)))
    E2 = add(k2, scale(S2, -14), scale(D2, 5))
    assert expr == add(E1, scale(mul(k, E2), I))
    count += 1
    assert add(scale(E1, 5), scale(mul(S, E2), 3)) == \
        scale(mul(S, add(scale(S2, 3), scale(k2, 8))), -4)
    count += 1
    # Weighted Euler and leading-operator identities, including unequal weights.
    for d in [2, 4, 6]:
        for N in range(d, 15):
            p = {e: C(R(1+e[0]+2*e[1]), R(e[2]-e[0], 3))
                 for e in exponents(N) if e[0]+e[1]+d*e[2] <= N}
            top = weighted(p, N, d)
            euler = add(mul(mono((1, 0, 0)), diff(top, 0)),
                        mul(mono((0, 1, 0)), diff(top, 1)),
                        scale(mul(mono((0, 0, 1)), diff(top, 2)), d))
            assert euler == scale(top, N)
            count += 1
            leading = lap(top, (0, 1))
            if d == 2:
                leading = add(leading, scale(diff(top, 2), 2*I))
            assert weighted(operator(p), N-2, d) == leading
            count += 1
    return count


def divisor_scan():
    x, y, z = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
    x2, y2 = mul(x, x), mul(y, y)
    divisors = {
        'saddle_z_minus_x2_plus_y2': add(z, scale(x2, -1), y2),
        'cylinder_z_minus_x2': add(z, scale(x2, -1)),
        'rational_graph_one_plus_x_times_z_minus_radius2':
            add(z, mul(x, z), scale(x2, -1), scale(y2, -1)),
        'odd_graph_z_minus_x3_minus_y3':
            add(z, scale(mul(x2, x), -1), scale(mul(y2, y), -1)),
    }
    records = []
    for name, F in divisors.items():
        N = 6
        mons = exponents(N)
        images = [operator(mul(F, mono(e))) for e in mons]
        rows = sorted(set().union(*(set(p) for p in images)))
        nr, nc = len(rows), len(mons)
        mat = fmpq_mat(2*nr, 2*nc)
        for i, e in enumerate(rows):
            for j, p in enumerate(images):
                v = p.get(e, ZERO)
                aa = fmpq(v.a.numerator, v.a.denominator)
                bb = fmpq(v.b.numerator, v.b.denominator)
                mat[i, j] = aa
                mat[i, nc+j] = -bb
                mat[nr+i, j] = bb
                mat[nr+i, nc+j] = aa
        rank = mat.rank()
        record = {'divisor': name, 'quotient_total_degree_max': N,
                  'real_rows': 2*nr, 'real_columns': 2*nc,
                  'exact_rank': rank, 'kernel_dimension': 2*nc-rank,
                  'scope': 'This fixed divisor and finite quotient degree only'}
        if rank != 2*nc:
            rr, rr_rank = mat.rref()
            pivots = []
            for i in range(rr_rank):
                pivots.append(next(j for j in range(2*nc) if rr[i, j]))
            free = next(j for j in range(2*nc) if j not in pivots)
            v = [fmpq(0)]*(2*nc)
            v[free] = fmpq(1)
            for i, j in enumerate(pivots):
                v[j] = -rr[i, free]
            record['nonzero_kernel_vector'] = [str(a) for a in v]
            record['monomial_order'] = mons
        records.append(record)
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='EXACT_POLYNOMIAL_CHECKS.json')
    args = parser.parse_args()
    if Path(args.output).name != args.output:
        raise ValueError('A simple local output filename is required')
    out = Path(__file__).resolve().parent/args.output
    if out.exists():
        raise FileExistsError(out)
    result = {'identity_assertions': identities(),
              'divisor_counterattacks': divisor_scan(),
              'arithmetic': 'Python Fraction/Gaussian rationals; installed FLINT fmpq exact ranks',
              'scope': 'Exact finite algebra tests, not proof of arbitrary-degree LG or the original endpoint'}
    payload = json.dumps(result, indent=2)+'\n'
    out.write_text(payload, encoding='utf-8')
    print(payload, end='')


if __name__ == '__main__':
    main()

