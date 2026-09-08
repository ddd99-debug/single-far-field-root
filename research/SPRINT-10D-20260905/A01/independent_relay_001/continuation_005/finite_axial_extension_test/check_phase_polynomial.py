"""Exact finite symbolic checks of the universally proved leading term."""
from pathlib import Path

def add(*polys):
    out = {}
    for p in polys:
        for key, value in p.items():
            out[key] = out.get(key, 0) + value
    return {key: value for key, value in out.items() if value}

def scale(c, p):
    return {key: c * value for key, value in p.items() if c * value}

def mul(*polys):
    dimension = len(next(iter(polys[0])))
    out = {(0,) * dimension: 1}
    for p in polys:
        result = {}
        for a, av in out.items():
            for b, bv in p.items():
                key = tuple(x + y for x, y in zip(a, b))
                result[key] = result.get(key, 0) + av * bv
        out = {key: value for key, value in result.items() if value}
    return out

lines = []
for N in range(2, 13):
    n = N - 1
    dim = n + N
    one = {(0,) * dim: 1}
    def var(i):
        key = [0] * dim
        key[i] = 1
        return {tuple(key): 1}
    X = [var(j) for j in range(n)]
    b = [var(n + j) for j in range(N)]
    last = scale(-1, add(one, *X))
    v = X + [last]
    # Cleared formal-conjugate equation, before its proposed expansion.
    polynomial = add(
        mul(*v),
        *(mul(b[j], *(v[ell] for ell in range(N) if ell != j))
          for j in range(N)))
    expanded = add(
        mul(last, *X),
        *(mul(b[j], last, *(X[ell] for ell in range(n) if ell != j))
          for j in range(n)),
        mul(b[-1], *X))
    assert polynomial == expanded
    top = {key: value for key, value in polynomial.items()
           if sum(key[:n]) == N}
    expected_top = scale(-1, mul(add(*X), *X))
    assert top == expected_top
    assert max(sum(key[:n]) for key in polynomial) == N
    distinguished = tuple([2] + [1] * (n - 1) + [0] * N)
    assert polynomial[distinguished] == -1
    lines.append(f"PASS N={N}: expanded phase polynomial; degree {N}; "
                 f"{n} top monomials; distinguished coefficient -1")
lines += [
    "For N=4 the quartic part is -X^2*Y*Z-X*Y^2*Z-X*Y*Z^2.",
    "Integer sparse-polynomial arithmetic only; no source parameters sampled.",
    "Checks cover N=2,...,12; the proof for every finite N is the degree argument.",
    "This program does not verify Ax's theorem or the complete analytic proof."
]
output = "\n".join(lines) + "\n"
Path(__file__).with_name("PHASE_POLYNOMIAL_OUTPUT.txt").write_text(output, encoding="utf-8")
print(output, end="")
