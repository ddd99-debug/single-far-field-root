"""Independent sphere sanity checks at k=1, not a proof or a matched pair.

Run with Python 3.10+ from the standard library only, e.g.
    python sphere-check.py
The axial coordinate x on a sphere of radius R increases from -1 at its
south pole to +1 at the north. The meridian measure rho dl is R**2 dx.
We integrate both ordered triangles directly by nested Gauss-Legendre
rules. No cumulative Simpson mesh or comparison values enter the calculation.
"""
from cmath import exp
from functools import lru_cache
from math import cos, sin, pi, sqrt, fsum
import sys


def csum(seq):
    vals = list(seq)
    return complex(fsum(z.real for z in vals), fsum(z.imag for z in vals))


def pn(n, x):
    """Legendre polynomial and derivative, including both endpoints."""
    a, b, da, db = 0., 1., 0., 0.
    for j in range(1, n + 1):
        a, b, da, db = (b, ((2*j-1)*x*b - (j-1)*a)/j,
                        db, ((2*j-1)*(b+x*db) - (j-1)*da)/j)
    return b, db


@lru_cache(None)
def gauss(n):
    nodes = []
    for i in range(1, n + 1):
        x = cos(pi*(i-0.25)/(n+0.5))
        for _ in range(32):
            p, dp = pn(n, x)
            x -= p/dp
            if abs(p/dp) < 2e-16:
                break
        else:
            raise ArithmeticError("Legendre root failed")
        _, dp = pn(n, x)
        nodes.append((x, 2/((1-x*x)*dp*dp)))
    assert abs(fsum(w for _, w in nodes) - 2) < 1e-13
    return tuple(sorted(nodes))


def below(rule, x):
    d = (1+x)/2
    return ((-1+d*(1+y), d*w) for y, w in rule)


def hankels(x, N):
    """j_n by convergent power series and y_n by three-term recurrence.

    Only small positive arguments are used here. j_n has initial term
    x**n/(2n+1)!!, and the m-th series ratio is -x**2/[2m(2n+2m+1)].
    """
    yprev, y = sin(x)/x, -cos(x)/x  # y_{-1}, y_0
    lead = 1.
    for n in range(N+1):
        term = 1.
        parts = [term]
        for m in range(1, 120):
            term *= -x*x/(2*m*(2*n+2*m+1))
            parts.append(term)
            if abs(term) < 1e-22:
                break
        yield complex(lead*fsum(parts), y)
        lead *= x/(2*n+3)
        yprev, y = y, (2*n+1)*y/x - yprev


def series(coeffs, x):
    prev, p = 0., 1.
    total = coeffs[0]
    for n in range(1, len(coeffs)):
        prev, p = p, ((2*n-1)*x*p - (n-1)*prev)/n
        total += coeffs[n]*p
    return total


def derivative(coeffs, x):
    # Only needed on the outer Gauss grid and at the exact forward endpoint.
    return csum(c*pn(n, x)[1] for n, c in enumerate(coeffs) if n)


def evaluate(R, t, N, order, shift=0.83):
    rule = gauss(order)
    H = list(hankels(R, N))
    ratio = [h.real/h for h in H]
    fc = [1j*(2*n+1)*r for n, r in enumerate(ratio)]
    qc = [-1j*(2*n+1)*1j**n/(R*R*h) for n, h in enumerate(H)]
    def wall(x):
        z = R*x
        rho = R*sqrt(1-x*x)
        r = sqrt(rho*rho+(z-t)**2)
        G = exp(1j*r)/r
        g = (1/r-1j)*(z-t)/r*G
        return series(qc, x), G, exp(1j*z), g

    def db(mu):
        return -1j*series(fc, mu).conjugate()*exp(-1j*t*mu)

    def f(x):
        return series(fc, x)

    def Z_integrand(x):
        return f(x)*exp(1j*t*x)

    tri, Kterms, angles = [], [], []
    for x, w in rule:
        q, G, p, g = wall(x)
        inner, bprim = [], []
        for y, v in below(rule, x):
            q1, G1, p1, g1 = wall(y)
            # The first coordinate y is the earlier wall point.
            fac = v*(q1.conjugate()*q).imag
            inner.append((fac*(G1*G.conjugate()).real,
                          fac*(p1*p.conjugate()).real,
                          fac*(g1*g.conjugate()).real))
            val = v*db(y)
            bprim.append((val, -1j*y*val))
        tri.append(tuple(w*fsum(col) for col in zip(*inner)))
        # W dl = Im(conj(q) dq/dx) dx. Here a=sqrt(1-x^2), b=x.
        rho, a = R*sqrt(1-x*x), sqrt(1-x*x)
        r2 = rho*rho+(R*x-t)**2
        Kterms.append(w*rho*(q.conjugate()*derivative(qc, x)).imag
                      *(rho*(a*a-x*x)-2*(R*x-t)*a*x)/r2)
        B, Bh = (csum(col) for col in zip(*bprim))
        val = w*db(x)
        angles.append((B.conjugate()*val, Bh.conjugate()*(-1j*x*val),
                       val, -1j*x*val))
    AG, Ap, Ag = (R**4*fsum(col) for col in zip(*tri))
    K = fsum(Kterms)
    J, Jh, B1, Bh1 = (csum(col) for col in zip(*angles))
    M = J + exp(-1j*t)*B1.conjugate()
    Mh = Jh - 1j*exp(-1j*t)*Bh1.conjugate()
    Z = -1j*csum(w*Z_integrand(x) for x, w in rule)

    def plane_rhs(h):
        # In shifted coordinates f_h(mu)=exp(i*(mu-1)*h)*f(mu).
        def pair(x):
            phase = exp(1j*(x-1)*h)
            shifted = phase*f(x)
            slope = phase*(derivative(fc, x)+1j*h*f(x))
            return shifted.conjugate()*slope
        return (-4*(derivative(fc, 1.)+1j*h*f(1.)).real
                -2*csum(w*pair(x) for x, w in rule).imag)

    exterior = abs(t) > R
    assert abs(t) != R
    correction, U = 0., 0j
    if exterior:
        eta = 1 if t > 0 else -1
        # Independent physical total, not evaluated from the layer identity.
        U = exp(1j*t) - csum((2*n+1)*(1j*eta)**n*ratio[n]*h
                              for n, h in enumerate(hankels(abs(t), N)))
        correction = 2*eta*(U*(2*exp(-1j*t)-Z.conjugate())).imag
    PL = R**2/2*csum(w*wall(x)[0]*wall(x)[1] for x, w in rule)
    VL = R**2/2*csum(w*wall(x)[0].conjugate()*wall(x)[1] for x, w in rule)
    optical = fsum(w*abs(f(x))**2 for x, w in rule)-2*f(1.).imag
    act = exp(1j*t)-U
    b0 = exp(-2j*t)-exp(-1j*t)*Z.conjugate()
    plane = plane_rhs(0)
    return dict(G=(AG+correction, -2*M.imag), p=(Ap, plane),
                dipole=None if exterior else (Ag+K, -2*Mh.imag),
                ordered_G=AG, correction=correction, ordered_g=Ag, K=K,
                shifted=plane_rhs(shift)-plane, optical=optical,
                P=abs(PL-act), V=abs(VL-(act-Z).conjugate()),
                real_M=abs(abs(b0)**2-1-2*M.real))


def main():
    print("NUMERICAL_DIAGNOSTIC_ONLY. Python", sys.version.split()[0])
    print("Unit incident exp(i z), k=1, centered sound-soft sphere")
    print("N = highest Legendre degree, L = Gauss order on each nested interval")
    print("Shift = 0.83. Residual = left - right. No rigorous error estimates.")
    for N, L in ((22, 48), (34, 96)):
        print(f"\nN={N}, L={L}")
        for R, t in ((1.9, 0.7), (3.7, -1.4), (1.9, 2.8), (1.9, -2.8)):
            print(f"R={R}, t={t}")
            e = evaluate(R, t, N, L)
            ext = abs(t) > R
            for key, title in (("G", "(4)" if ext else "(1)"),
                               ("p", "(2)"), ("dipole", "(9)")):
                if e[key] is not None:
                    left, right = e[key]
                    print(f" {title} {left:+.12f}  {right:+.12f}  {left-right:+.3e}")
            if ext:
                print(f" A(G)={e['ordered_G']:+.12f}, atom={e['correction']:+.12f}")
            else:
                print(f" A(g)={e['ordered_g']:+.12f}, K={e['K']:+.12f}")
            print(" checks:", " ".join(f"{k}={e[k]:+.2e}"
                    for k in ("shifted", "optical", "P", "V", "real_M")))
    print("\nSmall spheres with t=0, N=16, L=48")
    print(" R          A(G)/(4R)     RHS(1)/(4R)    A(p)/(4R^3)   RHS(2)/(4R^3)")
    for R in (0.2, 0.05, 0.01, 0.002, 0.0004):
        e = evaluate(R, 0., 16, 48)
        vals = [x/(4*R) for x in e["G"]]+[x/(4*R**3) for x in e["p"]]
        print(f" {R:.6f}  "+"  ".join(f"{v:.10f}" for v in vals))


if __name__ == "__main__":
    main()

