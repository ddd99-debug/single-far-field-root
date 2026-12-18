"""Single-obstacle numerical check of the rotation flux, not a physical pair.

Run python rotation-check.py with Python 3.10+ and the standard library.
k=1. Each radial graph has origin at zero and radius R(mu) as in the prompt.
Fit outgoing partial waves to the Dirichlet data and differentiate the total
field, the normal and the wall pressure analytically. The comparison uses a
separate Gauss rule to integrate the wall and the far-field expressions.
No error bounds, spectral position or monotonicity of pressure are claimed.
"""
from cmath import exp
from math import cos, pi, sqrt, fsum
from functools import lru_cache
import sys


def csum(xs):
    vals = list(xs)
    return complex(fsum(x.real for x in vals), fsum(x.imag for x in vals))


def legendre(x, N):
    # P_l, P_l', P_l'' by the same differentiated recurrence
    p, d, e = [1., x], [0., 1.], [0., 0.]
    for n in range(1, N):
        a, b = (2*n+1)/(n+1), n/(n+1)
        p.append(a*x*p[n]-b*p[n-1])
        d.append(a*(x*d[n]+p[n])-b*d[n-1])
        e.append(a*(x*e[n]+2*d[n])-b*e[n-1])
    return p, d, e


@lru_cache(None)
def gauss(M):
    assert M % 2 == 0
    nodes = []
    for i in range(1, M//2+1):
        x = cos(pi*(i-.25)/(M+.5))
        for _ in range(12):
            p0, p1 = 1., x
            for n in range(1, M):
                p0, p1 = p1, ((2*n+1)*x*p1-n*p0)/(n+1)
            y = x-p1*(1-x*x)/(M*(p0-x*p1))
            if abs(y-x) < 3e-16:
                x = y
                break
            x = y
        derivative = legendre(x, M)[1][M]
        weight = 2/((1-x*x)*derivative**2)
        nodes.extend([(-x, weight), (x, weight)])
    return sorted(nodes)


def hankel(r, N):
    # h_l^{(1)}(r) and derivative wrt r, k=1
    h = [-1j*exp(1j*r)/r, -exp(1j*r)/r*(1+1j/r)]
    for n in range(1, N):
        h.append((2*n+1)/r*h[n]-h[n-1])
    return h, [-h[1]]+[h[n-1]-(n+1)/r*h[n] for n in range(1, N+1)]


def dot(x, y):
    return csum(a.conjugate()*b for a,b in zip(x,y))


def lsfit(columns, rhs):
    # Complex modified Gram-Schmidt with reorthogonalization and column scaling
    ncol = len(columns)
    Q, b = [], []
    R = [[0j]*ncol for _ in range(ncol)]
    scales = []
    for j, col in enumerate(columns):
        scales.append(sqrt(dot(col, col).real))
        v = [x/scales[-1] for x in col]
        for _ in range(2):
            for i, q in enumerate(Q):
                m = dot(q, v)
                R[i][j] += m
                v = [x-m*y for x, y in zip(v,q)]
        R[j][j] = sqrt(dot(v, v).real)
        Q.append([x/R[j][j] for x in v])
        b.append(dot(Q[-1], rhs))
    x = [0j]*ncol
    for i in reversed(range(ncol)):
        x[i] = (b[i]-csum(R[i][j]*x[j] for j in range(i+1,ncol)))/R[i][i]
    return [v/s for v, s in zip(x, scales)]


def radius(c, p):
    return fsum(a*b for a,b in zip(c,p))


def coeffs(c, N, M):
    cols = [[] for _ in range(N+1)]
    rhs = []
    for x, w in gauss(M):
        p = legendre(x, N)[0]
        r = radius(c,p)
        h = hankel(r, N)[0]
        for n in range(N+1):
            cols[n].append(p[n]*h[n])
        rhs.append(-exp(1j*r*x))
    return lsfit(cols, rhs)


def wall(c, co, x, p, dp, ddp):
    # x=mu rises south to north. W dl = Im(conj(q) dq/dx) dx.
    r, dr, ddr = [radius(c, ps) for ps in (p,dp,ddp)]
    S = 1-x*x
    D = sqrt(r*r+S*dr*dr)
    dD = (r*dr-x*dr*dr+S*dr*ddr)/D
    rho, z = sqrt(S)*r, x*r
    a, b = sqrt(S)*(r+x*dr)/D, (x*r-S*dr)/D
    h, dh = hankel(r, len(co)-1)
    ah = [v*j for v,j in zip(co,h)]
    ad = [v*j for v,j in zip(co,dh)]
    add = [(n*(n+1)/r**2-1)*v-2*w/r for n,(v,w) in enumerate(zip(ah,ad))]
    inc = exp(1j*r*x)
    U = inc + dot(p,ah)
    Ur = 1j*x*inc + dot(p,ad)
    Ux = 1j*r*inc + dot(dp,ah)
    Urr = -x*x*inc + dot(p,add)
    Urx = (1j-r*x)*inc + dot(dp,ad)
    Uxx = -r*r*inc + dot(ddp,ah)
    C = S*dr/r
    dC = (S*ddr-2*x*dr)/r-S*(dr/r)**2
    q = (r*Ur-C*Ux)/D
    dq = (dr*Ur+r*(Urr*dr+Urx)-dC*Ux-C*(Urx*dr+Uxx)-dD*q)/D
    m = -rho*(q.conjugate()*dq).imag
    c0, e0 = z*a-rho*b, rho*a+z*b
    return abs(U), (m*c0*e0, -m*(a*e0+b*c0), m*a*b)


def test(c, N, M, Q):
    co = coeffs(c, N, M)
    far = [(-1j)**(n+1)*a for n,a in enumerate(co)]
    fp = dot(legendre(1., N)[1],far)
    f1 = csum(far)
    values = []
    for x,w in gauss(Q):
        p,dp,ddp = legendre(x,N)
        residual, poly = wall(c,co,x,p,dp,ddp)
        f, df = dot(p,far), dot(dp,far)
        vals = (abs(df)**2, 2*(f.conjugate()*df).imag, abs(f)**2)
        values.append((residual, [w*y for y in poly], [w*(1-x*x)*y for y in vals]))
    W = [fsum(v[j] for _,v,_ in values) for j in range(3)]
    end = (-4*fp.imag, -4*f1.real, 0.)
    F = [fsum(v[j] for _,_,v in values)+end[j] for j in range(3)]
    print(f'  N={N}, fit nodes={M}, integration nodes={Q}')
    print('  max |U| at integration nodes = %.3e' % max(u for u,_,_ in values))
    for label, poly in [('wall ',W),('far  ',F),('cross',end)]:
        print('  '+label+'  '+ '  '.join(f'{a:+.12f}' for a in poly))
    for t in (-.9,0.,.8):
        vals = [poly[0]+t*(poly[1]+t*poly[2]) for poly in (W,F)]
        print(f'  t={t:+.1f}  wall={vals[0]:+.12f}  far={vals[1]:+.12f}  '
              f'difference={vals[0]-vals[1]:+.3e}')


if __name__ == '__main__':
    print('NUMERICAL_DIAGNOSTIC_ONLY. Python',sys.version.split()[0])
    print('k=1, unit incident exp(i z), no matched pair assumed.')
    print('Rows give constant, linear, quadratic coefficients of Pi(t).')
    print('The forward cross term is included in far and reported separately.')
    for shape in [(2,.06,.115,.056),(2.3,-.02,-.16,.065)]:
        print('\nc =',shape)
        for n,m,q in [(26,146,188),(40,230,292)]:
            test(shape,n,m,q)
