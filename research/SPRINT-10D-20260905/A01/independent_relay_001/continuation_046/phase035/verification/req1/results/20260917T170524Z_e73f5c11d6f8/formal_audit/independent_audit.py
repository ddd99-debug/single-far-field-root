"""Independent exact checks; stdlib only. Does not import submitted alg.py.

Symbolic n: denominators are products of n+i, using exponentwise lcm and
synthetic division instead of the submitted polynomial Euclidean gcd.
Fixed n: actual unpaired monomials and Q[q]/(q^4-q^2+1) trace arithmetic.
"""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import json


def clean(p):
    p = list(map(F, p))
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p)


def mul(p, r):
    result = [F(0)] * (len(p) + len(r) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(r):
            result[i + j] += x * y
    return clean(result)


def plus(p, r):
    return clean([(p[i] if i < len(p) else 0) +
                  (r[i] if i < len(r) else 0)
                  for i in range(max(len(p), len(r)))])


def divide_linear(p, i):
    if len(p) < 2:
        return (), p[0]
    q = [F(0)] * (len(p) - 1)
    q[-1] = p[-1]
    for j in range(len(q) - 2, -1, -1):
        q[j] = p[j + 1] - i * q[j + 1]
    return clean(q), p[0] - i * q[0]


class Factored:
    def __init__(self, p=(0,), d=(0,) * 6):
        self.p = clean(p)
        self.d = list(d)
        if self.p == (0,):
            self.d = [0] * 6
        else:
            for i in range(1, 7):
                while self.d[i - 1]:
                    q, rem = divide_linear(self.p, i)
                    if rem:
                        break
                    self.p = q
                    self.d[i - 1] -= 1
        self.d = tuple(self.d)

    def __bool__(self):
        return self.p != (0,)

    def __add__(self, other):
        d = tuple(max(x, y) for x, y in zip(self.d, other.d))
        nums = []
        for value in (self, other):
            p = value.p
            for i, (want, have) in enumerate(zip(d, value.d), 1):
                for _ in range(want - have):
                    p = mul(p, (i, 1))
            nums.append(p)
        return Factored(plus(*nums), d)

    def scale(self, c):
        return Factored(tuple(c * x for x in self.p), self.d)

    def inverse_laplacian(self, aa, bb):
        assert 1 <= aa <= 6 and bb >= 1
        d = list(self.d)
        d[aa - 1] += 1
        return Factored(tuple(-x / (4 * bb) for x in self.p), d)

    def out(self):
        denominator = (F(1),)
        for i, power in enumerate(self.d, 1):
            for _ in range(power):
                denominator = mul(denominator, (i, 1))
        return {'num': list(map(str, self.p)),
                'den': list(map(str, denominator)),
                'factored_den_exponents_n_plus_1_through_6': self.d}


def accum(d, key, value):
    value = d.get(key, Factored()) + value
    if value:
        d[key] = value
    elif key in d:
        del d[key]


def normalized_sine(delta, increment):
    if increment % 2:
        return {1:F(1,2), 3:F(1), 5:F(1,2), 7:F(-1,2),
                9:F(-1), 11:F(-1,2)}[delta % 12]
    return {0:F(0), 2:F(1), 4:F(1), 6:F(0), 8:F(-1),
            10:F(-1)}[delta % 12]


def symbolic():
    homogeneous = [{(0, 0, 0, 0): Factored((1,))}]
    stage_records = []
    for increment in range(1, 7):
        # First build the PDE's right-hand side, before taking its inverse.
        source = {}
        for old, component in enumerate(homogeneous):
            order = increment - old - 2
            for p in range(order + 1):
                q = order - p
                for (a, b, h, j), c in component.items():
                    accum(source, (a+p, b+q, h+1, j),
                          c.scale(F((p+1)*(q+1))))
                    if p == q:
                        accum(source, (a+p, b+q, h, j+1),
                              c.scale(F(p+1)))
        particular = {}
        for (a, b, h, j), c in source.items():
            accum(particular, (a+1, b+1, h, j),
                  c.inverse_laplacian(a+1, b+1))
        trace = {}
        for (a, b, h, j), c in particular.items():
            accum(trace, (h, j), c.scale(normalized_sine(a-b, increment)))
        stage_records.append({str(key): c.out() for key, c in sorted(trace.items())})
        if increment < 6:
            t = normalized_sine(increment, increment)
            assert t != 0
            for (h, j), c in trace.items():
                accum(particular, (increment, 0, h, j), c.scale(-1/t))
            homogeneous.append(particular)
    expected = {
        (1,0): Factored((0,F(-21,2),-9,F(-3,2)),(1,1,0,1,1,0)),
        (1,1): Factored((0,F(3,16)),(1,1,0,1,1,0)),
        (2,0): Factored((0,F(1,4)),(1,1,0,1,1,0)),
    }
    assert set(trace) == set(expected)
    for key in trace:
        assert not (trace[key] + expected[key].scale(-1))
    return {str(key): c.out() for key, c in sorted(trace.items())}, stage_records


# Independent roots-of-unity arithmetic: q=exp(i*pi/6), q^4=q^2-1.
def cyclo(p):
    p = list(map(F,p))
    p += [F(0)] * max(0,4-len(p))
    for j in range(len(p)-1,3,-1):
        p[j-2] += p[j]
        p[j-4] -= p[j]
    return tuple(p[:4])


def cadd(a,b):
    return tuple(x+y for x,y in zip(a,b))


def cscale(a,c):
    return tuple(x*c for x in a)


def cmul(a,b):
    return cyclo(mul(a,b))


def cq(j):
    return cyclo([0]*(j%12)+[1])


def cquotient(a,b):
    # Small exact linear solve for multiplication by nonzero b.
    columns = [cmul(b,cyclo([0]*i+[1])) for i in range(4)]
    matrix = [[columns[j][i] for j in range(4)] + [a[i]] for i in range(4)]
    for j in range(4):
        pivot = next(i for i in range(j,4) if matrix[i][j])
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        scale = matrix[j][j]
        matrix[j] = [x/scale for x in matrix[j]]
        for i in range(4):
            if i != j:
                scale = matrix[i][j]
                matrix[i] = [x-scale*y for x,y in zip(matrix[i],matrix[j])]
    return tuple(matrix[i][-1] for i in range(4))


def ordinary(n):
    epsilon = 1 if n % 6 == 3 else -1
    zero = (F(0),)*4
    components = [{(n,0,0,0):F(1),(0,n,0,0):F(epsilon)}]
    sizes = []
    for increment in range(1,7):
        degree = n+increment
        particular = defaultdict(F)
        for old, component in enumerate(components):
            order = increment-old-2
            for p in range(order+1):
                q = order-p
                for (a,b,h,j), c in component.items():
                    particular[a+p+1,b+q+1,h+1,j] -= c*F((p+1)*(q+1),4*(a+p+1)*(b+q+1))
                    if p == q:
                        particular[a+p+1,b+q+1,h,j+1] -= c*F(p+1,4*(a+p+1)*(b+q+1))
        particular = {k:v for k,v in particular.items() if v}
        trace = {}
        for (a,b,h,j), c in particular.items():
            trace[h,j] = cadd(trace.get((h,j),zero), cscale(cq(a-b),c))
        trace = {key:v for key,v in trace.items() if any(v)}
        harmonic_trace = cadd(cq(degree),cscale(cq(-degree),epsilon))
        if increment < 6:
            assert any(harmonic_trace)
            for (h,j), c in trace.items():
                quotient = cquotient(c,harmonic_trace)
                assert quotient[1:] == (0,0,0)
                particular[degree,0,h,j] = -quotient[0]
                particular[0,degree,h,j] = -epsilon*quotient[0]
            # Independently verify the corrected trace and reflection parity.
            corrected = {}
            for (a,b,h,j), c in particular.items():
                corrected[h,j] = cadd(corrected.get((h,j),zero),cscale(cq(a-b),c))
                assert particular.get((b,a,h,j),0) == epsilon*c
            assert not any(any(v) for v in corrected.values())
            components.append(particular)
        else:
            assert not any(harmonic_trace)
            # Raw trace = (2*i*q^n)*(sqrt(3)/2)*R_n = i*q^n*sqrt(3)*R_n.
            raw_multiplier = cmul(cq(n+3),cadd(cq(1),cq(-1)))
            factor = F(n,16*(n+1)*(n+2)*(n+4)*(n+5))
            expected = {(1,0):factor*(-24*n*n-144*n-168),
                        (1,1):3*factor,(2,0):4*factor}
            assert set(trace) == set(expected)
            for key,value in expected.items():
                assert trace[key] == cscale(raw_multiplier,value)
        sizes.append(len(particular))
    return {'n':n,'epsilon':epsilon,'ordinary_monomial_counts':sizes,
            'sixth_raw_trace_matches':True,
            'corrected_traces_and_parity_verified':True}


if __name__ == '__main__':
    coefficients, stages = symbolic()
    output = {
        'symbolic_n_status':'EXACT_IDENTITY_VERIFIED_INDEPENDENT_ARITHMETIC',
        'symbolic_coefficients':coefficients,
        'particular_trace_stages_1_through_6':stages,
        'ordinary_unpaired_crosschecks':[ordinary(n) for n in (3,6,9,12,15,18)],
        'scope':'Symbolic proof is all n; fixed-n checks only audit independent ordinary-basis and overlap behavior.',
    }
    destination = Path(__file__).resolve().parent/'independent_check.json'
    destination.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(output,indent=2))
