"""Exact polynomial checks over the complex bilinear quadric of the Green-amplitude recurrence."""
from itertools import product
from pathlib import Path

def const(c):
    return {} if not c else {(0, 0, 0, 0): c}

def variable(j):
    powers = [0] * 4
    powers[j] = 1
    return {tuple(powers): 1}

def add(*items):
    out = {}
    for item in items:
        for powers, value in item.items():
            out[powers] = out.get(powers, 0) + value
    return {p: c for p, c in out.items() if c}

def scale(c, item):
    return {p: c * a for p, a in item.items() if c * a}

def mul(*items):
    out = const(1)
    for item in items:
        new = {}
        for p, a in out.items():
            for q, b in item.items():
                pq = tuple(x + y for x, y in zip(p, q))
                new[pq] = new.get(pq, 0) + a * b
        out = {p: c for p, c in new.items() if c}
    return out

def derivative(item, j):
    out = {}
    for p, c in item.items():
        if p[j]:
            q = list(p)
            q[j] -= 1
            out[tuple(q)] = c * p[j]
    return out

def sphere_reduce(item):
    # Exact reduction modulo w3^2 = 1-w1^2-w2^2.
    stack = list(item.items())
    out = {}
    while stack:
        p, c = stack.pop()
        if p[2] < 2:
            out[p] = out.get(p, 0) + c
            continue
        q = list(p)
        q[2] -= 2
        stack.append((tuple(q), c))
        for j in [0, 1]:
            r = list(q)
            r[j] += 2
            stack.append((tuple(r), -c))
    return {p: c for p, c in out.items() if c}

w = [variable(j) for j in range(3)]
L = variable(3)  # L = ik; no floating-point frequency is used.

def tangent(item, ell):
    euler = add(*(mul(w[j], derivative(item, j)) for j in range(3)))
    return add(derivative(item, ell), scale(-1, mul(w[ell], euler)))

def advance(amplitude, ell):
    out = []
    for m in range(len(amplitude) + 1):
        same = amplitude[m] if m < len(amplitude) else {}
        previous = amplitude[m - 1] if m else {}
        out.append(add(mul(L, w[ell], same), tangent(previous, ell),
                       scale(-m, mul(w[ell], previous))))
    return out

amplitudes = {(0, 0, 0): [const(1)]}
indices = sorted((p for p in product(range(5), repeat=3) if sum(p) <= 4),
                 key=lambda p: (sum(p), p))
for alpha in indices[1:]:
    possibilities = []
    for ell in range(3):
        if alpha[ell]:
            parent = list(alpha)
            parent[ell] -= 1
            possibilities.append(advance(amplitudes[tuple(parent)], ell))
    chosen = possibilities[0]
    for other in possibilities[1:]:
        assert len(chosen) == len(other)
        assert all(not sphere_reduce(add(p, scale(-1, q)))
                   for p, q in zip(chosen, other))
    leading = {tuple(alpha) + (sum(alpha),): 1}
    assert chosen[0] == leading
    assert len(chosen) == sum(alpha) + 1
    amplitudes[alpha] = chosen

for ell in range(3):
    alpha = tuple(1 if j == ell else 0 for j in range(3))
    assert amplitudes[alpha] == [mul(L, w[ell]), scale(-1, w[ell])]
    for m in range(3):
        beta = tuple((1 if j == ell else 0) + (1 if j == m else 0)
                     for j in range(3))
        delta = const(1 if ell == m else 0)
        ww = mul(w[ell], w[m])
        expected = [mul(L, L, ww), mul(L, add(delta, scale(-3, ww))),
                    add(scale(3, ww), scale(-1, delta))]
        assert amplitudes[beta] == expected

trace = [add(*(amplitudes[tuple(2 if j == ell else 0 for j in range(3))][m]
                for ell in range(3))) for m in range(3)]
assert not sphere_reduce(add(trace[0], scale(-1, mul(L, L))))
assert not sphere_reduce(trace[1])
assert not sphere_reduce(trace[2])
lines = [
    "PASS exact first derivative amplitude for all three components",
    "PASS exact second derivative amplitude for all nine component pairs",
    "PASS Laplacian amplitude equals (ik)^2/r on the complex bilinear quadric",
    "PASS alternative derivative paths agree modulo omega.dot(omega)-1",
    f"PASS leading amplitude (ik)^|alpha| omega^alpha for {len(indices)} multiindices",
    "PASS recurrence has only r^(-1-m), 0<=m<=|alpha|, through order four",
    "Exact integer polynomial arithmetic; L denotes ik, no numerical samples.",
    "All-order validity and uniform decay are proved in the manuscript.",
    "These checks do not verify Ax, slice synchronization, or the complete theorem."
]
output = "\n".join(lines) + "\n"
Path(__file__).with_name("COMPLEX_GREEN_AMPLITUDE_OUTPUT.txt").write_text(output, encoding="utf-8")
print(output, end="")


