"""Rigorous finite inequalities for the six-ring certificate in rooms-six.md."""
import sys, platform
from math import comb, factorial
from functools import lru_cache
import flint
from flint import arb as R, acb as C, acb_mat as CM, arb_mat as RM, fmpq

flint.ctx.prec = 320
rings = tuple(fmpq(185+26*j, 25) for j in range(6))
cut = rings[3]*rings[4]
U = C(0, 1)
powers = (C(1), U, C(-1), -U)
LOW = 64
MID = 384
NGL = 270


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
    c = R(c)
    d0, d1 = r*r+c*c, 2*r*c
    for x in cosines(N):
        d = (d0-d1*x).sqrt()
        si, co = d.sin_cos()
        y = C(co, si)/d
        k.append(y)
        kr.append(y*(U-1/d)*(r-c*x)/d)
    delta = uncertainty({6144: -48, 24576: -199}[N])
    return [coeffs(v, count, C(delta, delta)) for v in [k, kr]]


def sinc_rows(c, d):
    values = [R(1) if c == d and h == 0 else (c*c+d*d-2*c*d*x).sqrt().sinc()
              for h, x in enumerate(cosines(512))]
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
    # V maps (1, two free coefficients) to (1, all six coefficients)
    rows4 = R7[n] + R13[n]
    A = CM([[row[h] for h in (1, 2, 5, 6)] for row in rows4])
    F = CM([[-row[0], -row[3], -row[4]] for row in rows4])
    check(A.det().abs_lower() > 0, ("singular", n))
    b = A.solve(F).tolist()
    return CM([[1, 0, 0], b[0], b[1], [0, 1, 0], [0, 0, 1], b[2], b[3]])


def lower():
    R7 = all_rows(R(7), LOW, 6144)
    R13 = all_rows(R(13), LOW, 6144)
    V = [endpoint(R7, R13, n) for n in range(LOW)]
    prefix = pole_test(V[:4])
    Q = [CM(7, 7) for n in range(LOW)]
    for l in range(NGL):
        t, wt = R.legendre_p_root(NGL, l, weight=True)
        r = (1+t)*7/2
        wr = (wt*7/2)*r
        sample = all_rows(r, LOW, 6144)
        for n in range(LOW):
            f, d = sample[n]
            f, d = CM([f]), CM([d])
            Q[n] = Q[n] + (adj(d)*d + (adj(f)*f)*((n/r)**2-1))*wr
        if (l+1) % 30 == 0:
            print("enclosed disk quadrature nodes", l+1)
    gram = {(j, l): sinc_rows(rings[j], rings[l])
            for j in range(6) for l in range(j+1)}
    delta = uncertainty(-53)
    total = R(0)
    relaxed = R(0)
    for n, q in enumerate(Q):
        for j in range(7):
            for l in range(7):
                q[j, l] = q[j, l] + C(delta, delta)
        for j, c in enumerate(rings):
            z = U*(powers[n%4]*R(c).bessel_j(n)).conjugate()/2
            q[0, j+1] = q[0, j+1] + z
            q[j+1, 0] = q[j+1, 0] + z.conjugate()
            for l in range(6):
                q[j+1, l+1] = q[j+1, l+1] + gram[max(j, l), min(j, l)][n]
        m = adj(V[n])*q*V[n]
        free = CM([[m[j,l] for l in [1,2]] for j in [1,2]])
        check(free[0,0].real > 0 and free.det().real > 0, ('free block',n,free))
        row = CM([[m[0,1], m[0,2]]])
        minimum = m[0,0].real - (row*free.inv()*adj(row))[0,0].real
        if n < 4:
            pars = CM([[1],*[ [z] for z in prefix[n]]])
            value = (adj(pars)*m*pars)[0,0].real
        else:
            value = minimum
        total += value * (1 if n == 0 else 2)
        relaxed += (value if n < 3 else minimum) * (1 if n == 0 else 2)
        print("mode", n, "det", free.det().real.str(6), "minimum", minimum.str(10),
              "bound", value.str(10))
    print("sum over |m| < 64", total.str(18))
    print("without order 3, sum over |m| < 64",relaxed.str(18))
    check(total > 100, ("sum", total))
    check(relaxed < -1, ("relaxed",relaxed))


def norm(A):
    return max(row.abs_upper() for row in
               [sum(abs(x) for x in line) for line in A.tolist()])


def precondition(A):
    eye = CM([[int(i == j) for j in range(6)] for i in range(6)])
    P = A.mid().inv().mid()
    bound = norm(P)
    residual = norm(eye-P*A)
    check(bound < 2*10**4, ("bad preconditioner", bound))
    check(residual < R(1)/2, ("bad residual", residual))
    return bound, residual


def middle():
    R7 = all_rows(R(7), MID, 24576)
    R5 = all_rows(R(5), MID, 24576)
    R6 = all_rows(R(6), MID, 24576)
    R13 = all_rows(R(13), MID, 24576)
    bmax, emax = 0., 0.
    for n in range(LOW, MID):
        columns = []
        dn = R(comb(2*n, n)) / 4**n
        for j, c in enumerate(rings, 1):
            sj = R(7)/c if c <= rings[3] else R(7*c)/cut
            z = dn*sj**n
            outer = (R(91)/cut)**n
            columns.append([R7[n][0][j]/z,
                    (R7[n][1][j] - R(n)/7*R7[n][0][j])/14/z,
                    (R(7)/6)**n*R6[n][0][j]/z,
                    (R(7)/5)**n*R5[n][0][j]/z,
                    outer*R13[n][0][j]/z,
                    outer*(R13[n][1][j] + R(n)/13*R13[n][0][j])/26/z])
        bound, res = precondition(CM(columns).transpose())
        bmax = max(bmax, float(bound))
        emax = max(emax, float(res))
    print("n=64,...,383. Verified preconditioner < 2e4, residual < 1/2.",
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
            if c <= rings[3]:
                inside = R(1)
                outside = R(0, (R(c*c)/cut)**MID)
            else:
                inside = R(0, (R(cut)/(c*c))**MID)
                outside = R(1)
            columns.append([
                normalized(r, c, derivative, b)*(inside if r < c else outside)
                for r, derivative in [(7,0),(7,1),(6,0),(5,0),(13,0),(13,1)]])
        bound, res = precondition(CM(columns).transpose())
        bmax = max(bmax, float(bound))
        emax = max(emax, float(res))
    print("n>=384. Verified preconditioner < 2e4, residual < 1/2.",
          "blocks", blocks, "Approximate maxima for diagnostics only", bmax, emax)




RAD = R(0)


class Jet:
    """First derivatives in four real parameters, with complex ball values."""
    def __init__(self, value=0, der=None):
        self.m = C(value)
        self.d = (C(0),)*4 if der is None else tuple(C(x) for x in der)

        # Mean-value enclosure for every intermediate expression.
        self.v = self.m + sum(self.d[j]*RAD for j in range(4))

    def __neg__(self):
        return Jet(-self.m, (-x for x in self.d))

    def __add__(self, other):
        if not isinstance(other, Jet):
            return Jet(self.m + other, self.d)
        return Jet(self.m + other.m, (x+y for x,y in zip(self.d,other.d)))

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        if not isinstance(other, Jet):
            return Jet(self.m*other, (x*other for x in self.d))
        return Jet(self.m*other.m, (x*other.v+self.v*y for x,y in zip(self.d,other.d)))

    __rmul__ = __mul__

    def __truediv__(self, other):
        if not isinstance(other, Jet):
            return Jet(self.m/other, (x/other for x in self.d))
        check(other.v.abs_lower() > 0, ("division by zero", other.v))
        q = self.v/other.v
        return Jet(self.m/other.m, ((x-q*y)/other.v for x,y in zip(self.d,other.d)))

    def sqrt(self):
        check(self.v.real > 0, "square root branch")
        z = self.v.sqrt()
        return Jet(self.m.sqrt(), (x/(2*z) for x in self.d))

    def exp(self):
        z = self.v.exp()
        return Jet(self.m.exp(), (x*z for x in self.d))

    def real(self):
        return Jet(self.m.real, (x.real for x in self.d))

    def imag(self):
        return Jet(self.m.imag, (x.imag for x in self.d))


ix = (0,1)


def axis_matrix(h, V):
    coeff = {}
    for k in range(6):
        for i in range(6-k):
            for j in range(6-k-i):
                if max(i,j) <= 3:
                    p = ((U/2)**(i+j)/(factorial(i)*factorial(j))
                         if k == 0 else C(0))
                    coeff[k,i,j] = [Jet(p), Jet(), Jet()]
    hp = [Jet(1)]
    for k in range(5):
        hp.append(hp[-1]*h*2)
    for u,c in enumerate(rings, 1):
        x = h*h + c*c
        r = x.sqrt()
        g = [(r*U).exp()/r]
        g.append(g[0]*(Jet(U)-Jet(1)/r)/(r*2))
        for j in range(4):
            g.append(-(g[-1]*((4*j+6)*(j+1))+g[-2])/(x*(4*(j+1)*(j+2))))
        for (k,i,j), row in coeff.items():
            total = Jet()
            for l in range(min(i,j)+1):
                for q in range(k//2+1):
                    n = k+i+j-q-l
                    w = factorial(n)//(factorial(q)*factorial(l)*factorial(k-2*q)*
                                       factorial(i-l)*factorial(j-l))
                    total += g[n]*hp[k-2*q]*(w*(-c)**(i+j-2*l))
            for z in range(3):
                row[z] += total*V[abs(i-j)][u,z]
    return coeff


def solve2(H, rhs):
    (a,b),(c,d) = H
    det = a*d-b*c
    f,g = rhs
    return [(d*f-b*g)/det,(a*g-c*f)/det]


def pole(V, box, rad=R(0)):
    global RAD
    RAD = R(0, rad)
    variables = [Jet(box[j], [int(i==j) for i in range(4)]) for j in range(4)]
    h = variables[:2]
    slopes = variables[2:]
    mats = [axis_matrix(z,V) for z in h]
    d = [{(1,0):a/2, (0,1):a/2} for a in slopes]
    p = [[Jet(),Jet()] for _ in range(4)]

    def rows(k,i,j):
        return [t[k,i,j][1:] for t in mats]

    def field(z,k,i,j):
        a,b,c = mats[z][k,i,j]
        u,v = p[abs(i-j)]
        return a+b*u+c*v

    def at(z,i,j):
        power = {(0,0):Jet(1)}
        value = Jet()
        for k in range(i+j+1):
            new = {}
            for (u,v), w in power.items():
                value += w*field(z,k,i-u,j-v)
                for (l,m), q in d[z].items():
                    if u+l <= i and v+m <= j:
                        key = u+l,v+m
                        new[key] = new.get(key,Jet()) + q*w
            power = new
        return value

    p[0] = solve2(rows(0,0,0), [-at(z,0,0) for z in ix])
    e = [field(z,1,0,0) for z in ix]
    p[1] = solve2(rows(0,1,0), [-at(z,1,0) for z in ix])
    trace = [at(z,1,1)/e[z] for z in ix]
    for z in ix:
        d[z][1,1] = -trace[z].real()
    residual = [t.imag() for t in trace]

    for n in (2,3):
        B = rows(0,n,0)
        Bx = rows(1,n,0)
        p0 = solve2(B, [-at(z,n,0) for z in ix])
        p[n] = p0
        Col = [solve2(B, [-e[z] if z==j else Jet() for z in ix]) for j in ix]
        M, rhs = [], []
        for z in ix:
            slope = d[z][0,1]
            gamma = slope*2*field(z,2,0,0)+field(z,1,0,1)
            rhs.append(-(at(z,n,1)/e[z]).imag())
            M.append([((slope*sum(Bx[z][r]*Col[j][r] for r in ix)
                       + (gamma if j==z else Jet()))/e[z]).imag() for j in ix])
        dn = solve2(M,rhs)
        p[n] = [p0[r]+sum(Col[j][r]*dn[j] for j in ix) for r in ix]
        for z in ix:
            d[z][n,0] = d[z][0,n] = dn[z].real()
            d[z][n,1] = d[z][1,n] = -(at(z,n,1)/e[z]).real()
    for z in ix:
        w22 = at(z,2,2)/e[z]
        residual.append(w22.imag())
        d[z][2,2] = -w22.real()
    next32 = [(at(z,3,2)/e[z]).imag() for z in ix]
    return p, residual, next32


center = ("2.979860925495554","14.926710525160857",
          "0.051044672936148915","0.5050519002046004")



def enclose(V, x, r):
    p, f, next32 = pole(V, x, r)
    _, f0, _ = pole(V, x)
    B = CM([z.d for z in f0]).mid().inv().mid().real
    A = RM([[v.real for v in z.d] for z in f])
    y = RM([[z.m.real] for z in f0])
    eye = RM([[int(i==j) for i in range(4)] for j in range(4)])
    contraction = norm(eye-B*A)
    step = norm(B*y)
    print("radius",r.str(6),"norm",contraction.str(10),"step",step.str(12))
    print("next 32", [z.v.real.str(12) for z in next32])
    return [[w.v for w in mode] for mode in p], contraction, step


def pole_test(V):
    x = [R(z) for z in center]
    check(len(V)==4, "four forced modes")
    print("pole and slope center", center)
    data, q, step = enclose(V, x, R("1e-11"))
    check(q < R(1)/2 and step < R("2e-13"), "root contraction")
    print("certified a unique finite (11,22) reduced root within 1e-11")
    _, _, extra = pole(V,x,R("1e-6"))
    print("next 32 on radius 1e-6", [z.v.real.str(12) for z in extra])
    check(extra[0].v.real > R("0.001"), "fifth-order obstruction")
    data, _, _ = enclose(V, x, R("1e-8"))
    for i, row in enumerate(data):
        print("forced mode", i, row[0].str(12), row[1].str(12))
    return data


def check_constants():
    s = R(1)/40
    check(R("0.16")-R("327.6")*(s.cosh()-1) > R("0.05"), "strip minimum")
    check(13+R("12.6")*s.cosh() < 26, "strip maximum")
    check(R(26).exp() < 2*10**11, "outgoing kernel")
    check(4*10**16*(-(6144-63)*s).exp() < R(10)**-48, "alias 6144")
    check(4*10**16*(-(24576-383)*s).exp() < R(10)**-199, "alias 24576")
    check(R("25.2")**2*(1+R("0.5").cosh())/2 < R(26)**2, "sinc strip")
    check(4*10**12*(-R(512-63)/2).exp() < R(10)**-80, "alias sinc")
    rho = R(3)/2
    check(R(7)/2*(1+(rho+1/rho)/2) < R("7.30"), "ellipse radius")
    check(28*10**34*rho**-539/(rho-1) < R(10)**-53, "GL tail")
    check(2*17*(R(13)/20)**16/factorial(16) < R(10)**-13, "cosine tail 16")
    check(2*320*129*65*R(26)**128/factorial(128) < R(10)**-26, "tail 64")
    check((R(169)/(4*65)).exp() < 2, "Bessel majorant")
    n = 64
    c = 12*40000*(2*n+1)*(R("6.3")*R("10.52")/5)**n/factorial(n)
    d = 2*(n+1)*(R(13)/2)**n/factorial(n)
    check(c < R("4e-10") and d < R("2e-35"), "tail start")
    check(2*(c*c/4+c*d)/(1-R(1)/16) < R("1e-18"), "tail sum")
    cap = 40000*(2*n+1)*(R("10.52")/5)**n*d
    check(cap < R("3e-8"), "density tail")
    check(3*(R(49)/2*(1+n*n)*55**2*cap*cap+36*cap*cap+6*cap) < R("2e-6"),
          "tail upper bound")
    print("Checked analytic constants. C64 =", c.str(10), "D64 =", d.str(10))


if __name__ == "__main__":
    print("Python", sys.version, platform.platform(),
          "python-flint", flint.__version__, "precision", flint.ctx.prec)
    check_constants()
    lower()
    tail(512)
    flint.ctx.prec = 640
    print("Middle precision", flint.ctx.prec)
    middle()
    print("CERTIFIED: I+G > 100-10^(-18) under the stated six-ring hypotheses")
