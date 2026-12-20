"""Rigorous finite inequalities for the five-ring certificate in rooms-rings.md."""
import sys, platform
from math import comb, factorial
from functools import lru_cache
import flint
from flint import arb as R, acb as C, acb_mat as CM, arb_mat as RM

flint.ctx.prec = 320
rings = (8, 9, 10, 11, 12)
U = C(0, 1)
powers = (C(1), U, C(-1), -U)
LOW = 64
MID = 128
NGL = 180


def check(result, msg):
    if not result:
        raise ArithmeticError(str(msg))


def uncertainty(power):
    return R(0, R(10) ** power)


@lru_cache(None)
def cosines(N):
    return tuple((R(2*h)/N).cos_pi() for h in range(N//2+1))


def coeffs(v, count, err):
    N = 2*(len(v)-1)
    full = list(v) + v[-2:0:-1]
    return [x/N + err for x in C.dft(full)[:count]]


def rows(r, c, count, N):
    # DFT aliasing bounds in the proof, plus all roundoff from Arb
    k, kr = [], []
    for x in cosines(N):
        d = (r*r+c*c-2*r*c*x).sqrt()
        si, co = d.sin_cos()
        y = C(co, si)/d
        k.append(y)
        kr.append(y*(U-1/d)*(r-c*x)/d)
    delta = uncertainty({2048: -38, 4096: -88}[N])
    return [coeffs(v, count, C(delta, delta)) for v in [k, kr]]


def sinc_rows(c, d):
    values = [(c*c+d*d-2*c*d*x).sqrt().sinc() for x in cosines(512)]
    return [z.real for z in coeffs(values, LOW, uncertainty(-80))]


def incident(r, n):
    p = powers[n % 4]
    jr = r.bessel_j(n)
    return p*jr, p*(n*jr/r - r.bessel_j(n+1))


def all_rows(r, count, N):
    kernel = [rows(r, c, count, N) for c in rings]
    return [[ [x] + [col[h][n] for col in kernel]
              for h, x in enumerate(incident(r, n))]
            for n in range(count)]


def adj(A):
    return A.conjugate().transpose()


def endpoint(R7, R13, n):
    # V maps (1, free coefficient at c=10) to (1, all five coefficients)
    rows4 = R7[n] + R13[n]
    A = CM([[row[h] for h in (1, 2, 4, 5)] for row in rows4])
    F = CM([[-row[0], -row[3]] for row in rows4])
    check(A.det().abs_lower() > 0, ("singular", n))
    b = A.solve(F).tolist()
    return CM([[1, 0], b[0], b[1], [0, 1], b[2], b[3]])


def lower():
    R7 = all_rows(R(7), LOW, 2048)
    R13 = all_rows(R(13), LOW, 2048)
    V = [endpoint(R7, R13, n) for n in range(LOW)]
    Q = [CM(6, 6) for n in range(LOW)]
    for l in range(NGL):
        t, wt = R.legendre_p_root(NGL, l, weight=True)
        r = (1+t)*7/2
        wr = (wt*7/2)*r
        sample = all_rows(r, LOW, 2048)
        for n in range(LOW):
            f, d = sample[n]
            f, d = CM([f]), CM([d])
            Q[n] = Q[n] + (adj(d)*d + (adj(f)*f)*((n/r)**2-1))*wr
        if (l+1) % 30 == 0:
            print("enclosed disk quadrature nodes", l+1)
    gram = {(j, l): sinc_rows(rings[j], rings[l])
            for j in range(5) for l in range(j+1)}
    delta = uncertainty(-50)
    total = R(0)
    for n, q in enumerate(Q):
        for j in range(6):
            for l in range(6):
                q[j, l] = q[j, l] + C(delta, delta)
        for j, c in enumerate(rings):
            z = U*(powers[n%4]*R(c).bessel_j(n)).conjugate()/2
            q[0, j+1] = q[0, j+1] + z
            q[j+1, 0] = q[j+1, 0] + z.conjugate()
            for l in range(5):
                q[j+1, l+1] = q[j+1, l+1] + gram[max(j, l), min(j, l)][n]
        m = adj(V[n])*q*V[n]
        beta = m[1, 1].real
        check(beta > 0, ("free block not positive", n, beta))
        minimum = m[0, 0].real - abs(m[0, 1])**2 / beta
        total += minimum * (1 if n == 0 else 2)
        print("mode", n, "free", beta.str(7), "minimum", minimum.str(10))
    print("sum over |m| < 64", total.str(18))
    check(total > 18, ("sum", total))


def norm(A):
    return max(row.abs_upper() for row in
               [sum(abs(x) for x in line) for line in A.tolist()])


def precondition(A):
    eye = CM([[int(i == j) for j in range(5)] for i in range(5)])
    P = A.mid().inv().mid()
    bound = norm(P)
    residual = norm(eye-P*A)
    check(bound < 5*10**9, ("bad preconditioner", bound))
    check(residual < R(1)/2, ("bad residual", residual))
    return bound, residual


def middle():
    R7 = all_rows(R(7), MID, 4096)
    R6 = all_rows(R(6), MID, 4096)
    R13 = all_rows(R(13), MID, 4096)
    bmax, emax = 0., 0.
    for n in range(LOW, MID):
        columns = []
        dn = R(comb(2*n, n)) / 4**n
        for j, c in enumerate(rings, 1):
            sj = R(7)/c if c <= 10 else R(7*c)/110
            z = dn*sj**n
            outer = (R(91)/110)**n
            columns.append([R7[n][0][j]/z,
                    (R7[n][1][j] - R(n)/7*R7[n][0][j])/14/z,
                    (R(7)/6)**n*R6[n][0][j]/z,
                    outer*R13[n][0][j]/z,
                    outer*(R13[n][1][j] + R(n)/13*R13[n][0][j])/26/z])
        bound, res = precondition(CM(columns).transpose())
        bmax = max(bmax, float(bound))
        emax = max(emax, float(res))
    print("n=64,...,127. Verified preconditioner < 5e9, residual < 1/2.",
          "Approximate maxima for diagnostics only", bmax, emax)


LORD = 16
JORD = 18


@lru_cache(None)
def coeff(r, c, derivative, ell):
    D = abs(c*c-r*r)
    S = min(r*r, c*c)
    p = R(ell)-R(1)/2
    base = R(D)**(p-derivative) / factorial(2*ell)
    if derivative:
        base *= p
    p -= derivative
    a = [base]
    for j in range(JORD):
        a.append(a[-1] * (p-j) * S / (j+1) / D)
    return a


def moments(t):
    # t = 1/n
    b = []
    start = R(1)
    for ell in range(LORD):
        row = [start]
        for j in range(JORD+1):
            row.append(row[-1] * (2*(ell+j)+1)*t/(2*(1+(j+1)*t)))
        b.append(row)
        start *= (2*ell+1)*t/(2-(2*ell+1)*t)
    return b


def normalized(r, c, derivative, b):
    value = R(0)
    for ell in range(LORD):
        a, row = coeff(r, c, derivative, ell), b[ell]
        if derivative and r < c:
            value += sum(a[j]*(row[j+1]-row[j]) for j in range(JORD))
        else:
            value += sum(a[j]*row[j] for j in range(JORD))
        value += R(0, abs(a[JORD]*row[JORD]).abs_upper())
    delta = uncertainty(-12)
    return C(value+delta, delta)


def tail(blocks):
    bmax, emax = 0., 0.
    for h in range(blocks):
        t = R(2*h+1, 1)/(2*blocks*MID)
        b = moments(t)
        columns = []
        for c in rings:
            if c <= 10:
                inside = R(1)
                outside = R(0, (R(c*c)/110)**MID)
            else:
                inside = R(0, (R(110)/(c*c))**MID)
                outside = R(1)
            columns.append([
                normalized(r, c, derivative, b)*(inside if r < c else outside)
                for r, derivative in [(7,0),(7,1),(6,0),(13,0),(13,1)]])
        bound, res = precondition(CM(columns).transpose())
        bmax = max(bmax, float(bound))
        emax = max(emax, float(res))
    print("n>=128. Verified preconditioner < 5e9, residual < 1/2.",
          "blocks", blocks, "Approximate maxima for diagnostics only", bmax, emax)


def check_constants():
    s = R(1)/16
    check(1-312*(s.cosh()-1) > R(3)/8, "strip minimum")
    check(13+12*s.cosh() < 26, "strip maximum")
    check(R(26).exp() < 2*10**11, "outgoing kernel")
    check(4*10**14*(-(2048-63)*s).exp() < R(10)**-38, "alias 2048")
    check(4*10**14*(-(4096-127)*s).exp() < R(10)**-88, "alias 4096")
    check(R(24)**2*(1+R("0.5").cosh())/2 < R(25)**2, "sinc strip")
    check(R(25).exp() < 10**11, "sinc kernel")
    check(4*10**11*(-R(512-63)/2).exp() < R(10)**-80, "alias sinc")
    rho = R(9)/5
    check(R(7)/2*(1+(rho+1/rho)/2) < R("7.63"), "ellipse radius")
    check(28*10**31*rho**-359/(rho-1) < R(10)**-50, "GL tail")
    check(2*17*(R(13)/20)**16/factorial(16) < R(10)**-13, "cosine tail 16")
    check(2*56*129*65*R(26)**128/factorial(128) < R(10)**-26, "tail 64")
    check((R(169)/(4*65)).exp() < 2, "Bessel majorant")
    n = 64
    c = 10**11*(2*n+1)*R(10)**n/factorial(n)
    d = 2*(n+1)*(R(13)/2)**n/factorial(n)
    check(c < 2*R(10)**-12 and d < 2*R(10)**-35, "tail start")
    check(2*(c*c/4+c*d)/(1-R(1)/25) < R(10)**-20, "tail sum")
    print("Checked analytic constants. C64 =", c.str(10), "D64 =", d.str(10))


if __name__ == "__main__":
    print("Python", sys.version, platform.platform(),
          "python-flint", flint.__version__, "precision", flint.ctx.prec)
    check_constants()
    middle()
    tail(128)
    lower()
    print("CERTIFIED: I+G > 18-10^(-20) for all five-ring data satisfying S2")
