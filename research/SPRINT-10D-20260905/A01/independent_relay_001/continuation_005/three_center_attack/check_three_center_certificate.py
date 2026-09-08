"""Exact rational certificate for a three-monopole first-jet obstruction."""
from fractions import Fraction as F
from itertools import permutations
import sys


def c(re=0, im=0):
    return (F(re), F(im))


def add(*zs):
    return (sum((z[0] for z in zs), F(0)),
            sum((z[1] for z in zs), F(0)))


def mul(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])


def scale(a, z):
    return (F(a)*z[0], F(a)*z[1])


def conj(z):
    return (z[0], -z[1])


def determinant(matrix):
    ans = F(0)
    for perm in permutations(range(len(matrix))):
        sign = (-1) ** sum(perm[i] > perm[j]
                          for i in range(len(perm)) for j in range(i+1, len(perm)))
        term = F(sign)
        for row, col in enumerate(perm):
            term *= matrix[row][col]
        ans += term
    return ans


def solve(matrix, rhs):
    a = [list(row)+[rhs[i]] for i, row in enumerate(matrix)]
    for col in range(len(a)):
        pivot = next(i for i in range(col, len(a)) if a[i][col])
        a[col], a[pivot] = a[pivot], a[col]
        q = a[col][col]
        a[col] = [x/q for x in a[col]]
        for row in range(len(a)):
            if row != col:
                q = a[row][col]
                a[row] = [x-q*y for x, y in zip(a[row], a[col])]
    return [row[-1] for row in a]


rho = F(3)
axial_offsets = (F(4), F(0), F(-4))  # z-a_j at the base point z=0
radii = (F(5), F(3), F(5))
values = (c(F(-5, 4), F(1, 4)),
          c(F(3, 2), F(-1, 2)),
          c(F(-5, 4), F(1, 4)))
radial_d = [(rho/r, b/r) for r, b in zip(radii, axial_offsets)]
first = [mul(c(-1/r, 1), value) for r, value in zip(radii, values)]
second = [mul(c(-1+2/(r*r), -2/r), value)
          for r, value in zip(radii, values)]
gradient = [
    add(*(scale(dr[0], u) for dr, u in zip(radial_d, first))),
    add(c(0, 1), *(scale(dr[1], u) for dr, u in zip(radial_d, first)))
]
U = add(c(1), *values)
rank_residual = mul(gradient[0], conj(gradient[1]))[1]

jacobian = [[-u[1] for u in values], [u[0] for u in values], []]
for dr, u_prime in zip(radial_d, first):
    derivative_gradient = [scale(dr[a], mul(c(0, 1), u_prime)) for a in range(2)]
    derivative_rank = add(
        mul(derivative_gradient[0], conj(gradient[1])),
        mul(gradient[0], conj(derivative_gradient[1]))
    )[1]
    jacobian[2].append(derivative_rank)

hessian = [[c() for _ in range(2)] for _ in range(2)]
hessian[1][1] = c(-1)  # incident plane at z=0
for r, dr, u_prime, u_second in zip(radii, radial_d, first, second):
    for a in range(2):
        for b in range(2):
            d2r = (F(int(a == b))-dr[a]*dr[b])/r
            hessian[a][b] = add(hessian[a][b],
                                scale(dr[a]*dr[b], u_second),
                                scale(d2r, u_prime))

tangent = (F(1), F(-8, 75))
second_tangent = add(*(scale(tangent[a]*tangent[b], hessian[a][b])
                       for a in range(2) for b in range(2)))
derivative_gradient = [
    add(*(scale(tangent[b], hessian[a][b]) for b in range(2)))
    for a in range(2)
]
derivative_rank_actual = add(
    mul(derivative_gradient[0], conj(gradient[1])),
    mul(gradient[0], conj(derivative_gradient[1]))
)[1]
cayley_jacobian = [[2*x for x in row] for row in jacobian]
phase_mismatch = solve(cayley_jacobian, [F(0), F(0), derivative_rank_actual])
physical_cayley_tangent = [(dr[0]+tangent[1]*dr[1]-tangent[1])/2
                           for dr in radial_d]

assert U == c()
assert gradient == [c(0, F(8, 75)), c(0, 1)]
assert rank_residual == 0
assert determinant(jacobian) == F(-104, 1875)
assert determinant(cayley_jacobian) == F(-832, 1875)
assert [[v[0] for v in row] for row in hessian] == [[F(-3, 5), F(0)], [F(0), F(3, 5)]]
assert second_tangent[0] == F(-5561, 9375)
assert derivative_rank_actual == F(5561, 9375)
assert phase_mismatch == [F(5561, 4160), F(0), F(-5561, 4160)]

print(f"Python {sys.version.split()[0]}; arithmetic: exact fractions.Fraction")
print("Dimensionless coordinates: rho=3, z=0; center heights=(-4,0,4)")
print("Source values (Re,Im):", values)
print("U (Re,Im):", U)
print("Gradient (rho,z), as (Re,Im):", gradient)
print("First rank residual:", rank_residual)
print("Phase Jacobian rows:")
for row in jacobian:
    print("  ", " ".join(str(x) for x in row))
print("Phase Jacobian determinant:", determinant(jacobian))
print("Cayley Jacobian determinant:", determinant(cayley_jacobian))
print("Real Hessian rows:")
for row in hessian:
    print("  ", " ".join(str(x[0]) for x in row))
print("Meridional zero-equation tangent:", tuple(str(x) for x in tangent))
print("Real second derivative on that tangent:", second_tangent[0])
print("Actual derivative of rank residual along tangent:", derivative_rank_actual)
print("Actual Cayley-phase derivatives along tangent:",
      tuple(str(x) for x in physical_cayley_tangent))
print("Actual minus feasible Nash Cayley-phase tangent:",
      tuple(str(x) for x in phase_mismatch))
print("All exact certificate assertions passed.")
