#!/usr/bin/env python3
"""Author-side rational checks of (PC2) and (PA4), with no external inputs.

The checks solve the two PDE recursions in homogeneous Cartesian monomials.
Only after computing the wall trace do they evaluate the claimed formulas.
Run without arguments to print the transcript, or with --verify to compare it
to output.txt next to this script. Neither invocation writes any files.
"""

from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
from math import comb
from pathlib import Path
from random import Random
import sys


ORDERS = (2, 6, 10, 14, 18, 22)
R_VALUES = (4, 8, 12, 16)
MODES = (0, 1, 3, 14)
JET_SIZE = 7
PC_SEED = 214
PA_SEED = 12373


def check_equal(left, right, label):
    if left != right:
        raise ArithmeticError(f"{label}: {left!r} != {right!r}")


def rational(rng):
    return F(rng.randint(-8, 9), rng.randint(1, 6))


class Angle:
    """Ordinary Taylor coefficients in theta around zero, through degree 6.

    Only degrees 0,1,2 are compared at the end. Up to four angular
    derivatives can occur between transverse degrees j and j+4.
    """
    def __init__(self, coeffs):
        self.c = tuple(F(x) for x in coeffs[:JET_SIZE])
        self.c += (F(0),) * (JET_SIZE - len(self.c))

    def __repr__(self):
        return f"Angle({self.c})"

    def __eq__(self, other):
        return isinstance(other, Angle) and self.c == other.c

    def __add__(self, other):
        if not isinstance(other, Angle):
            other = Angle([other])
        return Angle([a + b for a, b in zip(self.c, other.c)])

    __radd__ = __add__

    def __neg__(self):
        return Angle([-a for a in self.c])

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        if not isinstance(other, Angle):
            return Angle([a * other for a in self.c])
        return Angle([
            sum(self.c[t] * other.c[k-t] for t in range(k+1))
            for k in range(JET_SIZE)
        ])

    __rmul__ = __mul__

    def __truediv__(self, other):
        return self * (F(1) / F(other))

    def diff(self):
        return Angle([k * self.c[k] for k in range(1, JET_SIZE)])


def random_angle(rng):
    return Angle([rational(rng) for _ in range(JET_SIZE)])


def homogeneous_solve(j, stop, r, wall, source, free, zero, label):
    """Return the wall residual at 'stop' without using either target formula.

    P[l][t] multiplies s^(l-t) y^t, with (s,y)=(u,a) for PC2.
    source(d, P) is the degree d-2 right hand side of Delta P_d.
    y=wall(s) starts no earlier than s^r. At d=2 mod 4 the symmetric
    harmonic freedom has zero trace on y=0. It is set by free(d).
    """
    @lru_cache(None)
    def wall_power(i, t):
        # [s^i] wall(s)^t
        if t == 0:
            return F(i == 0)
        if i < r*t:
            return F(0)
        return sum(wall.get(k, 0) * wall_power(i-k, t-1)
                   for k in range(r, i+1))

    P = {}
    cosine = (1, 0, -1, 0)
    sine = (0, 1, 0, -1)
    for d in range(j, stop+1):
        rhs = source(d, P)
        # Integrate in y with the first two coefficients zero, then
        # symmetrize under s <-> y. The residual equation is symmetric.
        check_equal(rhs, rhs[::-1], f"{label} symmetric RHS d={d}")
        sol = [zero] * (d+1)
        for t in range(d-1):
            sol[t+2] = (rhs[t] - (d-t)*(d-t-1)*sol[t]) / F((t+1)*(t+2))
        sol = [(sol[t] + sol[d-t])/F(2) for t in range(d+1)]

        residual = sol[0] + sum(
            row[t] * wall_power(d-l+t, t)
            for l, row in P.items() for t in range(1, l+1)
            if d-l >= (r-1)*t
        )
        if d % 4 == 2:
            # Im((s+i y)^d)
            harmonic = [comb(d, t)*sine[t % 4] for t in range(d+1)]
            if d < stop:
                check_equal(residual, zero, f"{label} earlier resonance d={d}")
            coefficient = free(d)
        else:
            # Re((s+i y)^d) plus its reflected polynomial
            harmonic = [comb(d, t)*(cosine[t % 4] + cosine[(d-t) % 4])
                        for t in range(d+1)]
            coefficient = -residual / F(harmonic[0])

        row = [sol[t] + coefficient*harmonic[t] for t in range(d+1)]
        check_equal(row, row[::-1], f"{label} symmetric field d={d}")
        check_equal([
            (d-t)*(d-t-1)*row[t] + (t+1)*(t+2)*row[t+2]
            for t in range(d-1)
        ], rhs, f"{label} full Laplacian d={d}")
        if d < stop:
            check_equal(residual + coefficient*harmonic[0], zero,
                        f"{label} trace d={d}")
        P[d] = row

    return residual


def case_pc2(j, sample, rng):
    # Direct equation in original meridian variables (u,a).
    # L = sqrt(2) b, rho = (L+u+a)/sqrt(2). No change to the PC1 chart.
    label = f"PC2 j={j:02d} sample={sample}"
    L = F(rng.randint(1, 12), rng.randint(1, 7))
    b2 = L*L/2
    wall = {k: random_angle(rng) for k in range(2, 6)}
    p = random_angle(rng)

    def source(d, P):
        rhs = [Angle([0])] * (d-1)
        for l, row in P.items():
            k = d-2-l
            if k < 0:
                continue
            inverse_radius = F(2*(-1)**k*(k+1)) / L**(k+2)
            for t, value in enumerate(row):
                if k == 0:
                    rhs[t] -= value
                term = inverse_radius * (value.diff().diff() + value/4)
                # Multiply by the homogeneous power (u+a)^k.
                for m in range(k+1):
                    rhs[t+m] -= comb(k, m)*term
        return rhs

    def free(d):
        return p if d == j else random_angle(rng)

    trace = homogeneous_solve(j, j+4, 2, wall, source, free, Angle([0]), label)

    # Compare with the PC2 pencil. The fourth and fifth coefficients below
    # come from expanding H(Re Z(s)) - Im Z(s) in (PC1).
    alpha, gamma, h4, h5 = (wall[i] for i in range(2, 6))
    c4 = alpha*alpha*alpha - 3*alpha*gamma + h4
    mu = 2*alpha*c4 + 3*alpha*alpha*gamma - 4*alpha*h4 + h5
    d0 = gamma - 2*alpha*alpha
    E = d0 - 2*alpha/L - 1/(4*b2)
    lam = (j+1)*(j+3)
    pencil = (
        -2*E*p.diff().diff() + 2*(j+1)*E.diff()*p.diff()
        + ((j+1)*E.diff().diff() - 2*b2*d0 - E/2
           + lam*(2*alpha.diff()*alpha.diff() + 4*b2*mu))*p
    )
    computed = (4*b2*lam/j)*trace
    check_equal(computed.c[:3], pencil.c[:3], label)
    coeffs = " ".join(str(c) for c in computed.c[:3])
    return f"{label} b^2={b2} scaled[0:3]={coeffs}"


def case_pa4(j, r, n, rng):
    # Separated potential (PA3). Neither (PA5) nor (PA8) is used.
    label = f"PA4 r={r:02d} j={j:02d} n={n:02d}"
    B = F(rng.randint(1, 13), rng.randint(1, 8))
    K = F(1, 4) - n*n
    stop = j+r+4
    V = [(-1)**k*(k+1)*K + (B*comb(2, k) if k <= 2 else 0)
         for k in range(stop+1)]
    wall = {k: rational(rng) for k in range(r, stop)}
    wall[r+1] = F(0)  # impose the preceding trace equation

    def source(d, P):
        rhs = [F(0)] * (d-1)
        for l, row in P.items():
            k = d-2-l
            if k < 0:
                continue
            # Multiply by -V[k] (s^k + y^k).
            for t, value in enumerate(row):
                rhs[t] -= V[k]*value
                rhs[t+k] -= V[k]*value
        return rhs

    def free(d):
        # Leading y-derivative at y=0 is s^(j-1) with coefficient one.
        return F(1, j) if d == j else rational(rng)

    trace = homogeneous_solve(j, stop, r, wall, source, free, F(0), label)

    # Compare the first unforced resonance at degree j+r+4 with (PA4).
    a, c, f, g = (wall[r+h] for h in (0, 2, 3, 5))
    v, t, w = V[0], V[1], V[3]
    X = (j+3)*(j+r+1)
    sigma = int(r == 4)
    expected = (
        (g + 2*sigma*a*c)*X*(X-2*r)
        - (r+2)*(t*c + 2*v*(f+4*sigma*a*a))*X/4
        + r*a*((r-2)*(t*v+w) - w*X)/8
    )
    computed = trace*X*(X-2*r)
    check_equal(computed, expected, label)
    return f"{label} B={B} X={X} scaled={computed}"


def transcript():
    yield "Author-side exact arithmetic checks. No physical or full-proof verdict."
    pc_rng = Random(PC_SEED)
    count_pc = 0
    yield f"PC2 seed={PC_SEED}. Each row gives the scaled trace coefficients 0,1,2 in theta."
    for j in ORDERS:
        for sample in range(1, 7):
            yield case_pc2(j, sample, pc_rng)
            count_pc += 1
    check_equal(count_pc, 36, "PC2 sample count")
    yield f"PC2 PASS {count_pc}/{count_pc}"

    pa_rng = Random(PA_SEED)
    count_pa = 0
    yield f"PA4 seed={PA_SEED}. Each row gives X*(X-2*r) times the degree j+r+4 residual."
    for r in R_VALUES:
        for j in ORDERS:
            for n in MODES:
                yield case_pa4(j, r, n, pa_rng)
                count_pa += 1
    check_equal(count_pa, 96, "PA4 sample count")
    yield f"PA4 PASS {count_pa}/{count_pa}"
    yield "All listed comparisons agree exactly."


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true",
                        help="also compare the complete generated text with output.txt")
    args = parser.parse_args()
    output = "\n".join(transcript()) + "\n"
    if args.verify:
        saved = Path(__file__).with_name("output.txt").read_text(encoding="ascii")
        if saved != output:
            raise SystemExit("Recomputed transcript differs from output.txt")
        print("PC2 36/36 and PA4 96/96 passed. Transcript matches output.txt.")
    else:
        sys.stdout.buffer.write(output.encode("ascii"))


if __name__ == "__main__":
    main()
