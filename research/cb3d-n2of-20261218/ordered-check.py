"""Section 6. Run python ordered-check.py with Python 3.10+ and NumPy.

Floating point diagnostics only. One sound-soft ball, not a nested pair.
All Legendre coefficients use P_l(1)=1. The outgoing field has leading
coefficient f, not 4*pi*f. The fixed incident field is exp(i*z).
"""
import sys
import math
import numpy as np
from numpy.polynomial import legendre as leg

y = 1.8
I = np.eye(2)
S = np.array([[1., 2.], [2., -.5]])   # Phi_new = Phi S, det S < 0
c = np.array([1., 1j])


def peak(a):
    return np.max(np.abs(a))


def columns(v):
    return np.column_stack([v.real, v.imag])


def partial_waves(n):
    # Evaluate regular j_l by power series: forward recurrence is unstable.
    # The irregular spherical Neumann solution uses forward recurrence.
    jl = []
    leading = 1.
    for l in range(n+1):
        terms = [leading]
        for m in range(1, 24):
            terms.append(-terms[-1] * y*y / (2*m*(2*l+2*m+1)))
        jl.append(math.fsum(terms))
        leading *= y/(2*l+3)
    nl = [-math.cos(y)/y, -math.cos(y)/y**2-math.sin(y)/y]
    for l in range(1, n):
        nl.append((2*l+1)/y*nl[-1]-nl[-2])
    idx = np.arange(n+1)
    h = np.array(jl)+1j*np.array(nl)
    f = 1j*(2*idx+1)*jl/h
    q = -1j*(2*idx+1)*1j**idx/(y*y*h)
    twin = (-1.)**idx*f.conj()
    g = np.column_stack([.5*(f+twin), (f-twin)/(2j)])
    assert peak(g + (y*y*(-1j)**idx*jl)[:, None]*columns(q)) < 1e-13
    return f, q, g, h


def dhat(v, coeff):
    # Multiply in coefficient space. Leave all extra modes through n+9
    # for endpoint checks. Project only for pairings with truncated series.
    d = np.zeros(len(v)+len(coeff)+1, complex)
    power = v
    for a in coeff:
        d[:len(power)] += a*power
        power = 1j*leg.legmulx(power)
    x2 = leg.legmulx(leg.legmulx(d[:-2]))  # trailing zeros may be trimmed
    d[:len(x2)] -= x2
    l = np.arange(len(d))
    return -l*(l+1)*d/4


def check_ordered(n):
    f, q, g, h = partial_waves(n)
    idx = np.arange(n+1)
    wt = 1./(2*idx+1)
    left = (-1.)**idx
    gm, fm, fp = left@g, left@f, f.sum()
    optical = abs(2*fp.imag-2*wt@(abs(f)**2))
    print(f"\nmax l = {n}, g(-1) = {gm}, optical residual = {optical:.3e}")

    def paired(r, change):
        # M is integrated from real pressure and D_R U traces, without (E).
        # The azimuthal integration contributes 2*pi, and the Legendre
        # squared norm is 2/(2*l+1). D_R p=0, so use the outgoing trace.
        d = dhat(f, r)
        trace = 1j**(idx+1)*d[:n+1]*h
        M = y*y*(columns(q)@change).T@(wt[:, None]*(columns(trace)@change))
        G = g@change
        DG = np.column_stack([dhat(v, r)[:n+1] for v in G.T])
        N = G.conj().T@((2*wt)[:, None]*DG)
        assert peak(N.imag) < 1e-11
        return M, N.real, d

    mon = np.eye(8)
    vals = 1j**np.arange(8)
    def constraints(change):
        rows = np.array([paired(r, change)[1].ravel() for r in mon]).T
        return np.vstack([rows, vals.real, vals.imag])

    # An SVD least-squares solve gives minimum Euclidean coefficient norm.
    A = constraints(I)
    # Independent angular integration after moving L onto the first factor.
    nodes, weights = leg.leggauss(160)
    P = leg.legvander(nodes, n)
    G, LG = P@g, (P*(idx*(idx+1)))@g
    moment = np.array([-.25*LG.conj().T@(
        (weights*(1-nodes**2)*(1j*nodes)**j)[:, None]*G) for j in range(8)])
    errN = peak(moment.reshape(8, 4).T-A[:4])
    print(f"N: max integration-by-parts difference = {errN:.3e}, "
          f"max asymmetry = {peak(moment-moment.transpose(0, 2, 1)):.4g}")
    assert errN < 1e-12
    target = np.eye(6)[:, 4:]
    R, _, rank, sv = np.linalg.lstsq(A, target, rcond=None)
    assert rank == 6 and peak(A@R-target) < 1e-11
    print(f"rank = {rank}, cond = {sv[0]/sv[-1]:.4g}, "
          f"(D) residual = {peak(A@R-target):.3e}")
    if n == 39:
        print("R0,R1 by ascending powers =\n", R)
    Ms = []
    for j, r in enumerate(R.T):
        M, N, _ = paired(r, I)
        print(f"M_R{j} =\n", M, f" max |N| = {peak(N):.3e}")
        Ms.append(M)
    ref = [[[-.69394028, 1.11719493], [-1.35647618, -1.65040216]],
           [[-1.35647618, -1.65040216], [.69394028, -1.11719493]]]
    assert abs(gm[0]-(-.69394028-1.35647618j)) < 1e-8
    assert peak(np.array(Ms)-ref) < 1e-8 and optical < 1e-12

    ker = np.linalg.svd(A, full_matrices=True)[2][rank:]
    for name, B in (("I", I), ("S", S)):
        b = np.linalg.solve(B, c)
        errC, endpoint = 0., 0.
        for r, rplus in zip(mon, vals):
            M, N, d = paired(r, B)
            endpoint = max(endpoint, abs(d.sum()-rplus*fp),
                           abs(leg.legval(-1., d)-rplus.conjugate()*fm))
            errC = max(errC, abs(b@M@b-rplus.conjugate()*fm),
                       abs(b.conj()@M@b-rplus*fp+1j*b.conj()@N@b))
        errK = max(peak(paired(r, B)[0]) for r in ker)
        RB = np.linalg.lstsq(constraints(B), target, rcond=None)[0]
        bound = peak(RB-R)
        T = [paired(r, B)[0] for r in RB.T]
        errE = max(peak(b@T[i]-(-1j)**i*(gm@B)) for i in range(2))
        congruence = max(peak(T[i]-B.T@Ms[i]@B) for i in range(2))
        print(f"basis {name}, max errors: endpoints {endpoint:.3e}, "
              f"(C) {errC:.3e}, (E) {errE:.3e}, "
              f"(K) on two null vectors {errK:.3e}, "
              f"R change {bound:.3e}, M congruence {congruence:.3e}")
        assert max(endpoint, errC, errE, errK, bound, congruence) < 1e-9
        for j, gj in enumerate(gm@B):
            W = np.column_stack([M[:, j] for M in T])
            recovered = np.linalg.solve(W.T, gj*c.conj())
            print(f"  column {j+1}, det[v s] = {np.linalg.det(W):+.10f}, "
                  f"c = {recovered}, error = {peak(recovered-b):.3e}")
            assert peak(recovered-b) < 1e-10


def check_stress():
    f, q, _, _ = partial_waves(27)
    mu, weights = leg.leggauss(160)
    w = 1.-mu**2
    a = np.sqrt(w)
    far = leg.legval(mu, f)
    scalar = -.25*weights@(mu*w*abs(far)**2)
    print(f"\nmax l = 27, Gauss-Legendre nodes = 160, angular = {scalar:.13f}")
    assert abs(scalar+.16113805838) < 1e-11
    for name, B in (("I", I), ("S", S)):
        p = columns(leg.legval(mu, q))@B
        dp = columns(leg.legval(mu, leg.legder(q)))@B
        x, t = mu[:, None], a[:, None]
        # h=h0*cos(theta), r=r0*cos(theta), tau rises south to north.
        h0 = t*p
        r0 = -t*(2*p+x*dp)/y
        ht = (-x*p+t*t*dp)/y
        hp = -p/y  # coefficient of sin(theta) in azimuthal unit derivative
        def gram(u, v, factor):
            return u.T@((weights*factor)[:, None]*v)
        # Both squared azimuthal factors integrate to pi. The polarized
        # mixed term uses grad_Gamma z = a*tau, and dS=y^2 dmu dtheta.
        H = (y*y/4)*(gram(ht, ht, mu)+gram(hp, hp, mu)-gram(h0, h0, mu)
                     -gram(r0, r0, mu)-gram(r0, ht, a)-gram(ht, r0, a))
        err = peak(H-scalar*(B.T@B))
        print(f"basis {name}, H(Y,EY) wall =\n", H, f" max error = {err:.3e}")
        assert err < 1e-11


if __name__ == "__main__":
    print("NUMERICAL_DIAGNOSTIC_ONLY. Python", sys.version.split()[0], "NumPy", np.__version__)
    print("k=1, y=1.8, p=exp(i*z). Single obstacle. No spectral claim.")
    np.set_printoptions(precision=12, suppress=True, linewidth=120)
    print("Reversed nonorthogonal change of basis S =\n", S)
    for degree in (21, 29, 39):
        check_ordered(degree)
    check_stress()
    print("All floating point comparisons passed. No rigorous error bounds.")
