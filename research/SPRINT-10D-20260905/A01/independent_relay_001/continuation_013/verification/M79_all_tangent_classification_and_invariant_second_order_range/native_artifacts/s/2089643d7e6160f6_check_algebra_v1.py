"""Exact bounded regression checks; no inverse, verifier, or old output writes."""
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import argparse
import json


@dataclass(frozen=True)
class Q:
    re: F = F(0)
    im: F = F(0)

    @staticmethod
    def of(x):
        return x if isinstance(x, Q) else Q(F(x))

    def __add__(self, other):
        z = Q.of(other)
        return Q(self.re + z.re, self.im + z.im)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-Q.of(other))

    def __rsub__(self, other):
        return Q.of(other) - self

    def __mul__(self, other):
        z = Q.of(other)
        return Q(self.re*z.re - self.im*z.im,
                 self.re*z.im + self.im*z.re)

    __rmul__ = __mul__

    def conjugate(self):
        return Q(self.re, -self.im)

    def __truediv__(self, other):
        z = Q.of(other)
        den = z.re*z.re + z.im*z.im
        if not den:
            raise ZeroDivisionError
        top = self*z.conjugate()
        return Q(top.re/den, top.im/den)

    def __rtruediv__(self, other):
        return Q.of(other)/self


I = Q(F(0), F(1))


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    return trim([(a[j] if j < len(a) else F(0)) +
                 (b[j] if j < len(b) else F(0))
                 for j in range(max(len(a), len(b)))])


def scale(a, c):
    return trim([c*x for x in a])


def times_t(a):
    return [F(0)] + list(a)


def deriv(a, n):
    a = list(a)
    for _ in range(n):
        a = trim([j*a[j] for j in range(1, len(a))] or [F(0)])
    return a


def legendre(n):
    ps = [[F(1)], [F(0), F(1)]]
    for l in range(1, n):
        ps.append(scale(add(scale(times_t(ps[-1]), 2*l+1),
                            scale(ps[-2], -l)), F(1, l+1)))
    return ps[:n+1]


def check_angular():
    ps = legendre(45)
    count = 0
    for p in range(17):
        for l in range(p+2, 46):
            high = deriv(ps[l], p+2)
            lhs = add(high, scale(times_t(times_t(high)), -1))
            rhs = scale(deriv(ps[l], p), -(l-p)*(l-p-1))
            for j in range(p, l):
                if (j-l) % 2 == 0:
                    rhs = add(rhs, scale(deriv(ps[j], p),
                                         2*(p+1)*(2*j+1)))
            assert trim(lhs) == trim(rhs), (p, l)
            count += 1
    return count


def check_recurrence():
    count = 0
    # bar(tau) is deliberately an independent rational complex sequence.
    # The subtraction is algebraic and cannot rely on conjugation coincidences.
    N = 48
    tau = [Q(F(2*j+1, j+2), F(j*j+1, 2*j+3)) for j in range(N+1)]
    bt = [Q(F(j+3, 2*j+1), F(-j-2, j+5)) for j in range(N+1)]
    y = [Q(F((-1)**j, j+2), F(2*j+1, j+3)) for j in range(N+1)]
    for p in range(17):
        def yy(j):
            return y[j] if p+2 <= j <= N else Q()

        def S(j):
            return sum((yy(l) for l in range(j, N+1, 2)), Q())

        def d(j):
            return F((j-p)*(j-p-1), 2*(p+1)*(2*j+1))

        def L(j):
            return sum(((tau[l]-bt[j])*yy(l)
                        for l in range(j+2, N+1, 2)), Q()) - \
                d(j)*(tau[j]-bt[j])*yy(j)

        for j in range(p+2, N-1):
            e = tau[j]-bt[j-2]
            delta = tau[j]-bt[j]
            prev = tau[j-2]-bt[j-2]
            rhs = (e+d(j)*delta+d(j-2)*prev)*S(j) - \
                d(j-2)*prev*S(j-2) - (1+d(j))*delta*S(j+2)
            assert L(j-2)-L(j) == rhs, (p, j)
            count += 1
    return count


def check_quadratic():
    count = 0
    for n in range(1, 101):
        # Rational x,y stand for theta_x,theta_y. M=Psi*conj(Psi)
        # is the only algebraic sphere relation needed by the identity.
        psi = Q(F(n, n+3), F(2, n+5))
        M = (psi*psi.conjugate()).re
        kap, y1, yp, beta = F(n+1, n+2), F(-n-2, n+4), F(n+5, n+6), F(n-7, 11)
        K = Q(F(n+1, 5), F(n-3, 7))
        P = Q(F(n-2, 3), F(n+4, 9))
        LL = Q(F(n+5, 8), F(2*n-1, 13))
        f = -(psi*K+psi.conjugate()*K.conjugate())/kap
        assert f.im == 0
        s = beta*y1/kap
        v = I*beta*Q(kap, yp)
        baseQ = P+psi*psi*LL
        raw = -2*(f+s)*(baseQ+v*psi) + 2*f*baseQ
        J0 = -2*s*P+2*v*M*K.conjugate()/kap
        J2 = -2*s*LL+2*v*K/kap
        J1 = -2*s*v
        assert raw == J0+psi*psi*J2+psi*J1
        assert J1.im == -2*beta*beta*y1
        center = -2*beta*beta*I*y1
        residual = center-J1
        assert residual.im == 0
        assert residual.re == -2*beta*beta*y1*yp/kap
        count += 4
    return count


def check_radial_family():
    count = 0
    for n in range(-50, 51):
        eta = F(n, 17)
        j, y = F(n+2, 5), F(3*n+1, 7)
        c = -eta/(eta+I)
        lhs = j+c*(j+I*y)
        rhs = I*(j-eta*y)/(eta+I)
        assert lhs == rhs
        count += 1
    # Differentiation formulas for c at zero.
    cp = -I/(I*I)
    cpp = 2*I/(I*I*I)
    assert cp == I
    assert cpp == Q(F(-2))
    count += 2
    for n in range(1, 101):
        R, kap = F(n+8, 3), F(n+1, n+2)
        y, yp = F(-n-2, n+4), F(n+5, n+6)
        vel = y/kap
        acc = 2*y*y/(kap*kap*R)+2*y*yp/(kap*kap)
        jpp = -2*kap/R
        assert kap*vel-y == 0
        assert kap*acc+jpp*vel*vel-2*yp*vel == 0
        # Constant-incident radial second boundary coefficient.
        Z = -2*I*y
        Wprime = I*Q(kap, yp)
        assert Z+2*vel*Wprime+vel*vel*jpp+kap*acc == Q()
        count += 3
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='EXACT_ALGEBRA.json')
    args = parser.parse_args()
    if Path(args.output).name != args.output:
        raise ValueError('Output must be a simple filename in this directory')
    dest = Path(__file__).resolve().parent/args.output
    if dest.exists():
        raise FileExistsError(dest)
    checks = {'angular_identity': check_angular(),
              'parity_residual_subtraction': check_recurrence(),
              'complete_quadratic_difference': check_quadratic(),
              'exact_auxiliary_radial_family': check_radial_family()}
    result = {'arithmetic': 'Python Fraction and exact Gaussian rationals',
              'checks': checks, 'total_assertions': sum(checks.values()),
              'passed': True,
              'scope': 'Finite algebra regression only; no inverse, asymptotic, or original endpoint certificate.'}
    text = json.dumps(result, indent=2)+'\n'
    dest.write_text(text, encoding='utf-8')
    print(text, end='')


if __name__ == '__main__':
    main()

