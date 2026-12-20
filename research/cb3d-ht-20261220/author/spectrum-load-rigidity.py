"""Direct rational checks for the meridian recurrences in spectrum-load-rigidity.md.

No transmutation matrix is used. This script solves the homogeneous Taylor
rows of the PDE itself, projecting to the appropriate interchange parity.
It checks samples of the algebra, never a substitute for the proof.
"""
from fractions import Fraction as Q


def convolve(a, b, maximum):
    out = [Q(0)] * (maximum + 1)
    for j, x in enumerate(a):
        if x:
            for k, y in enumerate(b[:maximum + 1 - j]):
                if y:
                    out[j+k] += x*y
    return out


def direct_residual(m, h, V, target, seed):
    """W[d][j] is [u^j v^(d-j)] W_d. Return the uncorrectable trace."""
    parity = 1 if m % 4 == 2 else -1
    W = {}
    wall = [Q(h.get(j, 0)) for j in range(target+1)]
    hpowers = [[Q(1)] + [Q(0)] * target]
    for _ in range(target):
        hpowers.append(convolve(hpowers[-1], wall, target))

    for d in range(m, target+1):
        # Solve Laplacian(P) = -[(V(u)+V(v)) W]_(d-2) by integration
        # in u, then take the parity projection.
        rhs = [Q(0)] * (d-1)
        for degree, row in W.items():
            k = d-2-degree
            if k < 0:
                continue
            for i, a in enumerate(row):
                rhs[i] -= V[k]*a
                rhs[i+k] -= V[k]*a
        p = [Q(0)] * (d+1)
        for j in range(d-1):
            p[j+2] = (rhs[j]-(d-j)*(d-j-1)*p[j])/((j+2)*(j+1))
        p = [(p[j]+parity*p[d-j])/2 for j in range(d+1)]
        W[d] = p

        # Harmonic freedom. Normalize by its trace when possible,
        # otherwise by its first u derivative (for a resonant degree).
        harmonic = [Q(0)] * (d+1)
        if (d-m) % 4 == 0:
            harmonic[1] = Q(1)
        else:
            harmonic[0] = Q(1)
            harmonic[1] = Q(d * (-1,0,1)[(d-m)%4-1])
        for j in range(d-1):
            harmonic[j+2] = -(d-j)*(d-j-1)*harmonic[j]/((j+2)*(j+1))
        assert all(harmonic[j] == parity*harmonic[d-j] for j in range(d+1))
        # Full raw trace, including all feedback from the graph.
        residual = sum(a * hpowers[i][d-degree+i]
                       for degree, row in W.items()
                       for i, a in enumerate(row))
        if (d-m) % 4 == 0:
            if d == target:
                return residual
            assert residual == 0, (d, m, target, residual)
            coeff = 1 if d == m else seed+d
        else:
            coeff = -residual
        W[d] = [a + coeff*b for a,b in zip(p,harmonic)]
    raise ValueError("target was not resonant")


def expected(m, p, h, V):
    d = m+1
    if p == 2:
        a,b,c,e = [h.get(j, Q(0)) for j in range(2,6)]
        return (e-2*a*c-3*a*a*b+2*a**4
                +((2*a*a-b)*V[0]-a*V[1]/2)/(d*(d+2)))
    if p % 4 in (2,3):
        q = p-p%2
        return (h[q+3]-(Q(1,d)-Q(1,d+q))
                *(V[1]*h.get(q,Q(0))/4+V[0]*h[q+1]/2))
    if p % 4 == 1:
        return h[p]
    s = d*(d+p+2)
    C = h[p+5]
    D = V[0]*h[p+3]/2 + V[1]*h[p+2]/4 + p*V[3]*h[p]/(8*(p+2))
    if p == 4:
        C += 2*h[4]*h[6]
        D += 2*V[0]*h[4]**2
    return (C - (p+2)*D/s + p*(p-2)*h[p]*(V[3]+V[0]*V[1])/(8*s*(s+2*p)))


def run():
    checks = 0
    for p in [2,4,6,7,8,9,10,11,12,14,16,20]:
        for m in [2,4,6,8,14]:
            for seed in [1,7]:
                h = {j: Q((-1)**j*(seed+2*j), 2*j+3) for j in range(p,p+6)}
                if p % 4 == 0:
                    h[p+1] = Q(0)
                if p == 2:
                    target = m+4
                elif p % 4 == 0:
                    target = m+p+4
                elif p % 4 == 1:
                    target = m+p-1
                else:
                    target = m+p-p%2+2
                V = [Q((-1)**(j//2)*(4*j+seed), j+2) for j in range(target)]
                got = direct_residual(m, h, V, target, seed)
                need = expected(m, p, h, V)
                assert got == need, (p, m, got, need)
                checks += 1
    print("Exact raw PDE trace checks:", checks)


if __name__ == "__main__":
    run()
