"""Exact arithmetic supports the analytic finite-cutoff proof; no PDE solver."""
from fractions import Fraction
from math import prod
import json


def odd_double_factorial(n):
    assert n >= -1 and n % 2 == 1
    return prod(range(1, n + 1, 2))


telescoping = []
for n in (1, 2, 7, 16, 64):
    value = sum((Fraction(1, (2*j-1)*(2*j+1)) for j in range(1, n+1)), Fraction(0))
    exact = (1-Fraction(1, 2*n+1))/2
    assert value == exact < Fraction(1, 2)
    telescoping.append({"n": n, "sum": str(value)})

# sqrt(2)<3/2 gives 1/(4sqrt(2))>1/6.
assert Fraction(1, 6)-Fraction(1, 45) == Fraction(13, 90) > Fraction(1, 8)
assert Fraction(299, 42)**2 < 56

costs = []
for cutoff in (8, 12, 16, 24, 32):
    d = odd_double_factorial(2*cutoff-3)
    squared = Fraction((2*cutoff-1)*d*d, 64)
    costs.append({"cutoff_N": cutoff,
                  "statement": "(k*||h_a||_L2(S2))^2 >= exact_bound",
                  "odd_double_factorial_2Nminus3": str(d),
                  "exact_bound": str(squared)})

# This explicit cost grows strictly with N; the actual x-specific cost is larger.
assert all(Fraction(costs[j]["exact_bound"]) < Fraction(costs[j+1]["exact_bound"])
           for j in range(len(costs)-1))

print(json.dumps({"scope": "exact arithmetic only; no physical counterpair or numerical certificate",
                  "telescoping_checks": telescoping,
                  "cancellation_margin_lower_bound": "13/90 > 1/8",
                  "seed_degree_bound": "(299/42)^2 < 56",
                  "cutoff_costs": costs}, indent=2))
