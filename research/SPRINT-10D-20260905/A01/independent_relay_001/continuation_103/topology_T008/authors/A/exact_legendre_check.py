"""Exact rational checks for the subsidiary chart, not a scattering solver."""
from fractions import Fraction as F
import json

def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a): c[i] += x
    for i, x in enumerate(b): c[i] += x
    return c

def scale(a, c): return [x*c for x in a]
def mul(a, b):
    c = [F(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] += x*y
    return c
def integrate(a):
    return sum((2*x/F(i+1) for i, x in enumerate(a) if i % 2 == 0), F(0))

P = [[F(1)], [F(0), F(1)]]
for n in range(1, 7):
    P.append(scale(add(scale([F(0)]+P[n], 2*n+1), scale(P[n-1], -n)), F(1, n+1)))

products = [P[0], P[3], mul(P[3], P[3])]
matrix = [[integrate(mul(product, P[j])) for j in (0, 3, 6)] for product in products]
seventh = [integrate(mul(product, P[7])) for product in products]
assert matrix == [[F(2),F(0),F(0)], [F(0),F(2,7),F(0)], [F(2,7),F(0),F(200,3003)]]
assert seventh == [F(0),F(0),F(0)]
assert integrate(mul(P[7],P[7])) == F(2,15)
print(json.dumps({"arithmetic":"exact fractions", "integral_mu_matrix":[[str(x) for x in row] for row in matrix], "P7_column":[str(x) for x in seventh], "P7_squared_integral_mu":"2/15", "scope":"Legendre integrals only; no spectrum or scattering computed"},indent=2))
