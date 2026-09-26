"""Exact finite-pole algebra for FOLLOWTHROUGH_RAY_REPAIR.md."""
from fractions import Fraction as F
import json


def multiply(p, q):
    result = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i + j] += a * b
    return result


def rank(matrix):
    a = [row[:] for row in matrix]
    pivot_row = 0
    for col in range(len(a[0])):
        pivot = next((r for r in range(pivot_row, len(a)) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        q = a[pivot_row][col]
        a[pivot_row] = [x / q for x in a[pivot_row]]
        for r in range(len(a)):
            if r != pivot_row and a[r][col]:
                q = a[r][col]
                a[r] = [x - q * y for x, y in zip(a[r], a[pivot_row])]
        pivot_row += 1
    return pivot_row


reports = []
for centers in [[0], [0, 1], [-2, 0, 3], [-3, -1, 0, 2, 5]]:
    columns = []
    for j in range(len(centers)):
        numerator = [F(1)]
        for h, center in enumerate(centers):
            if h != j:
                numerator = multiply(numerator, [F(center), F(-1)])
        columns.append(numerator)
    matrix = [[columns[j][i] for j in range(len(centers))]
              for i in range(len(centers))]
    exact_rank = rank(matrix)
    assert exact_rank == len(centers)
    reports.append({"centers": centers, "exact_rank": exact_rank,
                    "columns": [[str(x) for x in col] for col in columns]})

print(json.dumps({"kind": "EXACT_PARTIAL_FRACTION_ALGEBRA",
                  "cases": reports,
                  "all_assertions": "PASS",
                  "full_physical_exclusion": False}, indent=2))
