"""Exact coefficient certificate for sp6-six.md, standard Python only."""
from fractions import Fraction as Q
from math import prod


def sine(k):
    """sin(k pi/6) divided by sqrt(3)/2 for even k, or by 1/2 for odd k."""
    return (0, 1, 1, 2, 1, 1, 0, -1, -1, -2, -1, -1)[k % 12]


def potential(a, L):
    # The power series F(w).  Only terms up to degree five are needed.
    a, L = Q(a), Q(L)
    F = [0, 1, a, -a*a/3, -(a*a + L*(8*a + 3))/(6*a), L*(8*a + 3)/12]
    # T[i,j,p] is the coefficient of w^i z^j D^p.
    T = {}
    Fk = [Q(1)] + [Q(0)]*5
    f = [Q(0)]*6
    for k in range(1, 6):
        Fk = [sum(Fk[l]*F[i-l] for l in range(i+1)) for i in range(6)]
        f = [x + y for x, y in zip(f, Fk)]
        # T_1 = sum_{k>=1} (F^k)'(w)(F^k)'(z)/k.
        for i in range(5):
            for j in range(5-i):
                key = (i, j, 1)
                T[key] = T.get(key, 0) + Q((i+1)*(j+1), k)*Fk[i+1]*Fk[j+1]
    for i in range(3):
        for j in range(3-i):
            T[i,j,0] = L*(i+1)*(j+1)*f[i+1]*f[j+1]
    return T


def transfer(n, T):
    h = {(0, 0, 0): Q(1)}
    response = {}
    for r in range(1, 19):
        # Retain only excess r - 2*p <= 4 (<= 2 above degree twelve).
        ex = 4 if r <= 12 else 2
        for p in range(max(0, (r-ex+1)//2), r//2+1):
            row = Q(0)
            for i in range(1, r):
                j = r-i
                v = -sum(t*h.get((i-u-1, j-vv-1, p-b), 0)
                         for (u, vv, b), t in T.items()) / ((n+i)*j)
                h[i,j,p] = v
                row += v*sine(i-j)
            if sine(r):
                h[r,0,p] = -row/sine(r)
            else:
                response[r,p] = row
                # Later free pure coefficients in this input column are zero.
    return response


def check():
    count = 0
    for n in range(1, 19):
        for a in range(1, 7):
            for L in range(1, 4):
                R = transfer(n, potential(a, L))
                G = 32*a**4 - 24*a*a + 21*L*(8*a+3)
                expected = Q(-3*n*(n+3)*(n+6)*(n+9)*G,
                             4*prod(n+u for u in range(1,12)))
                identities = {(6,1): 0, (6,2): 0, (6,3): 0,
                              (12,4): expected, (12,5): 0, (12,6): 0,
                              (18,8): 0, (18,9): 0}
                for index, value in identities.items():
                    if R[index] != value:
                        raise ArithmeticError((n, a, L, index, R[index], value))
                count += 1
    print(f"{count} rational triples, eight coefficient identities at each triple")
    print("All exact equalities hold.")


if __name__ == "__main__":
    check()
