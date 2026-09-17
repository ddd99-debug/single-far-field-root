#!/usr/bin/env python3
"""Exact structural checks for R010, not a PDE solver or compactness proof.

Only Python's standard library is needed. Old files are hashed, never imported
or executed. A nonempty output directory is refused. The general harmonic
recurrence and analytic/physical proofs are in RESULT.md, not inferred from
these finite checks.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

Poly = Dict[int, F]
Monomial = Tuple[int, int, int]

def clean(p: Poly) -> Poly:
    return {n: x for n, x in p.items() if x}

def add(p: Poly, q: Poly) -> Poly:
    r = dict(p)
    for n, x in q.items():
        r[n] = r.get(n, F(0)) + x
    return clean(r)

def mul(p: Poly, q: Poly) -> Poly:
    r: Poly = {}
    for i, x in p.items():
        for j, y in q.items():
            r[i + j] = r.get(i + j, F(0)) + x * y
    return clean(r)

def diff(p: Poly) -> Poly:
    return {n - 1: n * x for n, x in p.items() if n}

def integral(p: Poly, a: F, b: F) -> F:
    return sum((x * (b ** (n + 1) - a ** (n + 1)) / (n + 1)
                for n, x in p.items()), F(0))

def norm_square(real: Poly, imag: Poly) -> Poly:
    return add(mul(real, real), mul(imag, imag))

def laplace_monomial(m: Monomial) -> Dict[Monomial, int]:
    out: Dict[Monomial, int] = {}
    for axis in range(3):
        if m[axis] >= 2:
            target = list(m)
            target[axis] -= 2
            key = tuple(target)
            out[key] = out.get(key, 0) + m[axis] * (m[axis] - 1)
    return out

def harmonic_square_factor_checks() -> List[dict]:
    """Check triangular exact Laplacian matrices on z^2 H_{m-2}."""
    rows = []
    for degree in range(2, 19):
        n = degree - 2
        targets = [(a, n - c - a, c)
                   for c in range(n + 1) for a in range(n - c + 1)]
        index = {t: j for j, t in enumerate(targets)}
        determinant = 1
        nonzeros = 0
        for col, (a, b, c) in enumerate(targets):
            image = laplace_monomial((a, b, c + 2))
            diagonal = (c + 2) * (c + 1)
            assert image[(a, b, c)] == diagonal
            assert all(index[t] >= col for t in image)
            assert diagonal > 0
            nonzeros += len(image)
            determinant *= diagonal
        expected = 1
        for c in range(n + 1):
            expected *= ((c + 1) * (c + 2)) ** (n - c + 1)
        assert determinant == expected
        rows.append({"degree": degree, "dimension": len(targets),
                     "matrix_nonzeros": nonzeros,
                     "exact_determinant": str(determinant),
                     "rank": len(targets), "kernel_dimension": 0})
    assert laplace_monomial((1, 0, 1)) == {}  # transverse zero planes allowed
    assert laplace_monomial((0, 0, 1)) == {}  # one plane can coincide with itself
    return rows

def radial_energy_checks() -> List[dict]:
    rows = []
    rpoly = {1: F(1)}
    for j in range(1, 13):
        a, b = F(j + 2, 7), F(j + 9, 5)
        factor = mul({1: F(1), 0: -a}, {0: b, 1: F(-1)})
        re = mul(factor, {0: F(j, 3), 1: F(2 - j, 5), 3: F(1, j + 1)})
        im = mul(factor, {0: F(1 - j, 4), 2: F(j + 1, 9)})
        wre, wim = mul(rpoly, re), mul(rpoly, im)
        lhs = integral(mul({2: F(1)}, norm_square(diff(re), diff(im))), a, b)
        rhs = integral(norm_square(diff(wre), diff(wim)), a, b)
        assert lhs == rhs and lhs > 0
        # Polynomial form of d|w|^2 = 2 Re(w' conjugate(w)).
        derivative = diff(norm_square(wre, wim))
        product = mul({0: F(2)}, add(mul(wre, diff(wre)), mul(wim, diff(wim))))
        assert derivative == product
        rows.append({"case": j, "inner_radius": str(a), "outer_radius": str(b),
                     "radial_energy": str(lhs), "transformed_energy": str(rhs),
                     "exact_difference": "0"})
    return rows

def unit_point(s: F, t: F) -> Tuple[F, F, F]:
    den = 1 + s * s + t * t
    v = (2 * s / den, 2 * t / den, (1 - s * s - t * t) / den)
    assert sum(x * x for x in v) == 1
    return v

def squared_norm(v: Iterable[F]) -> F:
    return sum((x * x for x in v), F(0))

def chord_checks() -> List[dict]:
    rows = []
    for j in range(1, 13):
        v = unit_point(F(j, 13), F(1, 7))
        w = unit_point(F(1 - j, 11), F(2, 9))
        r, s = F(j + 1, 4), F(j + 6, 7)
        d = squared_norm(x - y for x, y in zip(v, w))
        lhs = squared_norm(r * x - s * y for x, y in zip(v, w))
        rhs = (r - s) ** 2 + r * s * d
        assert lhs == rhs
        assert lhs >= min(r, s) ** 2 * d
        rows.append({"case": j, "r": str(r), "s": str(s),
                     "chord_squared": str(lhs), "identity_difference": "0"})
    return rows

def source_cap_checks() -> List[dict]:
    rows = []
    tests = [(F(0), F(0)), (F(1, 5), F(2, 7)), (F(-1, 2), F(1, 3)),
             (F(3, 5), F(4, 5)), (F(1), F(0)), (F(0), F(-1))]
    for j, (s, t) in enumerate(tests):
        x, y, a = unit_point(s, t)
        assert a >= 0 and a * a + x * x + y * y == 1
        u = F(8, 100) + F(j, 1000)
        if a:
            zx, zy = x / a, y / a
            assert a * zx == x and a * zy == y
            assert a * a * (1 + zx * zx + zy * zy) == 1
            # Basis coefficients: (a_inc, b_inc, p_d).
            assert (a, (a * u, a / 10), (a * zx, a * zy)) == (
                    a, (a * u, a / 10), (x, y))
        else:
            assert x * x + y * y == 1
        rows.append({"case": j, "a": str(a), "c_real": str(x), "c_imag": str(y),
                     "normalization_squared": "1", "plane_boundary": a == 0})
    return rows

def verify_inputs(root: Path, inp: dict) -> List[dict]:
    rows = []
    for entry in inp["files"]:
        path = root / entry["path"]
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if len(data) != entry["bytes"] or digest != entry["sha256"]:
            raise ValueError(f"Frozen input mismatch: {entry['path']}")
        rows.append({"path": entry["path"], "bytes": len(data), "sha256": digest,
                     "bytes_match": True, "executed": False})
    return rows

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--check-local-inputs", action="store_true")
    args = parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        raise SystemExit("Refusing a nonempty output directory")
    args.out.mkdir(parents=True, exist_ok=True)
    here = Path(__file__).resolve().parent
    inp = json.loads((here / "INPUT.json").read_text(encoding="utf-8"))
    assert inp["old_code_executed"] is False
    assert inp["new_numeric_step"] is False and inp["new_numeric_gap"] is None
    harmonic = harmonic_square_factor_checks()
    energy = radial_energy_checks()
    chord = chord_checks()
    source = source_cap_checks()
    inputs = verify_inputs(here.parents[1], inp) if args.check_local_inputs else []
    out = {
        "scope": "Finite exact structural checks only; general proof is in RESULT.md",
        "harmonic_square_factor_matrices": harmonic,
        "allowed_transverse_and_coincident_plane_examples_checked": True,
        "radial_energy_identities": energy,
        "radial_chord_identities": chord,
        "source_compactification_identities": source,
        "frozen_input_hash_checks": inputs,
        "uniform_gap_numeric_value": None,
        "actual_nonzero_double_zero_step": "NOT_CERTIFIED",
        "PDE_discretization": "NOT_RUN",
        "old_solvers": "NOT_RUN",
        "independent_audit": "NOT_RUN",
    }
    raw = json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    (args.out / "structural_checks.json").write_text(raw, encoding="utf-8")
    print(f"Harmonic square-factor matrices: {len(harmonic)} exact full-rank checks")
    print(f"Radial energy: {len(energy)} exact identities")
    print(f"Radial chord geometry: {len(chord)} exact identities")
    print(f"Source compactification: {len(source)} exact identities")
    print(f"Frozen files hashed, not executed: {len(inputs)}")
    print("Numeric gap: NOT_OBTAINED; specified nonzero step: NOT_CERTIFIED")
    print("Author structural checks only; independent audit: NOT_RUN")

if __name__ == "__main__":
    main()
