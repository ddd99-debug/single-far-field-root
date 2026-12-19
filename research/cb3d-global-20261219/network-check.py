"""Check algebra and archive use of two independent real optimizations.
No PDE data, no floating-point truncation. Run Python 3 without -O.
"""
from fractions import Fraction as Q

if not __debug__:
    raise SystemExit("Run without -O")


def solve(A, b):
    rows = [[Q(v) for v in r]+[Q(y)] for r, y in zip(A, b)]
    for i in range(len(rows)):
        j = next(j for j in range(i, len(rows)) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for j in range(len(rows)):
            if j != i:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i])]
    return [r[-1] for r in rows]


def check(edges, b):
    # c_ij = integrated |q| / pi. Vertex zero is the outer region.
    n = len(b)
    L = [[Q(0) for _ in range(n)] for _ in range(n)]
    for i, j, c in edges:
        L[i][i] += c
        L[j][j] += c
        L[i][j] -= c
        L[j][i] -= c
    a = [Q(0)]+solve([r[1:] for r in L[1:]], b[1:])
    load = [Q(0)]*n
    cost = quadratic = sides = Q(0)
    for i, j, c in edges:
        J = c*(a[i]-a[j])
        load[i] += J
        load[j] -= J
        cost += J*J/c
        quadratic += c*(a[i]-a[j])**2
        z = (a[i]+a[j])/2
        sides += 2*c*((a[i]-z)**2+(a[j]-z)**2)
    assert load[1:] == b[1:] and load[0] == -sum(b[1:])
    assert cost == quadratic == sides == 2*sum(x*y for x, y in zip(b, a))-quadratic
    print("potentials", *a, "cost", cost)
    return cost


assert check([], [1]) == 0
assert check([(0, 1, Q(2))], [0, 1]) == Q(1, 2)
assert check([(0, 1, 2), (1, 2, 3)], [0, 0, 1]) == Q(5, 6)
assert check([(0, 1, 2), (1, 2, 3), (0, 2, 5), (1, 1, 9)], [0, 0, 1]) == Q(5, 31)
assert check([(0, 1, 2), (1, 2, 3), (0, 2, 5)], [7, 1, -1]) == Q(7, 31)
print("Grounding, divergence signs, edge cost and two half-layers agree.")
