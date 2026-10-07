"""R1-only exact algebra and frozen-input binding checks; no scattering numerics.

Run from the generation workspace:
  python results/c018_topology/T006/reviews/R1/exact_checks.py

Uses integer polynomial arithmetic and the Python standard library only.
Reads only the four submission files and the two permitted primary-source files.
Does not write files, invoke a service, or run source assembly scripts.
"""

import hashlib
import json
from pathlib import Path


def add(*terms):
    out = {}
    for term in terms:
        for exponent, coefficient in term.items():
            out[exponent] = out.get(exponent, 0) + coefficient
    return {e: c for e, c in out.items() if c}


def scale(poly, scalar):
    return {e: scalar * c for e, c in poly.items() if scalar * c}


def mul(left, right):
    out = {}
    for (a, b), c in left.items():
        for (d, e), f in right.items():
            exponent = (a + d, b + e)
            out[exponent] = out.get(exponent, 0) + c * f
    return {e: c for e, c in out.items() if c}


def power(poly, n):
    out = {(0, 0): 1}
    for _ in range(n):
        out = mul(out, poly)
    return out


one = {(0, 0): 1}
a = {(1, 0): 1}
b = {(0, 1): 1}
a2, b2, a3, b3 = power(a, 2), power(b, 2), power(a, 3), power(b, 3)
ab = mul(a, b)
am_b = add(a, scale(b, -1))
A_a, A_b = add(scale(one, 15), scale(a2, -6)), add(scale(one, 15), scale(b2, -6))
B_a, B_b = add(a3, scale(a, -15)), add(b3, scale(b, -15))
determinant = add(mul(A_b, B_a), scale(mul(B_b, A_a), -1))
factor = add(scale(a2, 15), scale(b2, 15), scale(ab, -75), scale(one, -225), scale(mul(a2, b2), -6))
checks = {}
checks['degree_3_determinant_factor'] = determinant == mul(am_b, factor)

# After a^2+b^2=(b-a)^2+2ab=4*pi^2+2T, use variables a=T,b=pi^2.
substituted = add(scale(b, 60), scale(a, -45), scale(one, -225), scale(a2, -6))
quadratic = add(scale(a2, 2), scale(a, 15), scale(one, 75), scale(b, -20))
checks['determinant_reduction_to_T_quadratic'] = substituted == scale(quadratic, -3)

# Imaginary factors of H_j(b)*conj(H_j(a)), after discarding 1/(ab).
# j=1: (b+i)(a-i)/(ab); j=2: denominator a^2 b^2.
q1_cleared = add(mul(one, a), scale(mul(b, one), -1))
checks['Q1_cleared_imaginary_numerator'] = q1_cleared == am_b
q2_cleared = add(scale(mul(b, add(a2, scale(one, -3))), 3), scale(mul(a, add(b2, scale(one, -3))), -3))
checks['Q2_cleared_imaginary_numerator'] = q2_cleared == scale(mul(am_b, add(ab, scale(one, 3))), 3)

base = Path('results/c018_topology/T006')
expected = {
    'submission01/STATEMENT.md': 'a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518',
    'submission01/PROOF.md': '3cb5e977e341f56b6f0f4065f07dfd2ffc75738646d34520a35c2e4054d98c23',
    'submission01/DEPENDENCIES.json': '0458330cae1b2ee50378cc1d082a1de2de0b69a9f92ae74f37a057e1ed38d137',
    'submission01/FREEZE_BINDING.json': 'f857e9b89a59bd59f0bf219a1d18aacf79666f614c66cfd8f1df30bed24b9d40',
    'authors/C/downloads/Bierstone_Milman_1988.pdf': '86068c3ac3705b112ceae30e5bad401cc9bd02affa18eade7de4286231407c38',
    'authors/C/downloads/Bierstone_Milman_1988.txt': '740a6252efb6c14752ac8920dba19ed6d8cd11832f01bd083c77eacf863faead',
}
bindings = []
for name, digest in expected.items():
    path = base / name
    data = path.read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    bindings.append({'path': path.as_posix(), 'bytes': len(data), 'sha256': actual, 'matches_expected': actual == digest})

statement = (base / 'submission01/STATEMENT.md').read_text(encoding='utf-8')
proof = (base / 'submission01/PROOF.md').read_text(encoding='utf-8')
statement_body = statement.split('\n', 1)[1].strip()
theorem_statement = proof.split('# theorem O:', 1)[1].split('## statement', 1)[1].split('## proof', 1)[0].strip()
checks['theorem_statement_exact_text_match'] = statement_body == theorem_statement
checks['theorem_statement_match_after_markdown_backslash_normalization'] = statement_body.replace('\\\\', '\\') == theorem_statement.replace('\\\\', '\\')

required = [value for key, value in checks.items() if key != 'theorem_statement_exact_text_match']
assert all(required), checks
assert all(item['matches_expected'] for item in bindings), bindings
print(json.dumps({'arithmetic': 'exact integer polynomial identities; no sampled parameter values', 'checks': checks, 'bindings': bindings}, indent=2))
