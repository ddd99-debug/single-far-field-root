"""Audit only the current supplied input, using the installed Python standard library.

The markdown proof is reviewed by the verifier in textual order. This script
extracts only the three explicitly headed executable/data appendices; it does
not split or mechanically judge the mathematical prose.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import comb, isqrt
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PROMPT = ROOT / "prompt.md"
source_bytes = PROMPT.read_bytes()
source = source_bytes.decode("utf-8-sig")
assert source.startswith("Run_id: 20260918T011751Z_40d51058596b.")
outdir = ROOT / "certificate_reproduction"
outdir.mkdir(exist_ok=True)

def appendix(heading, language):
    anchor = "### Complete " + heading
    assert source.count(anchor) == 1
    tail = source.split(anchor, 1)[1]
    return tail.split("```" + language, 1)[1].split("```", 1)[0].strip() + "\n"

snapshot_text = appendix("TRIAL_SNAPSHOT.json", "json")
script_text = appendix("geometry_test.py", "python")
expected_text = appendix("GEOMETRY_CERT.json", "json")
(outdir / "TRIAL_SNAPSHOT.json").write_text(snapshot_text, encoding="utf-8")
(outdir / "geometry_test.py").write_text(script_text, encoding="utf-8")
(outdir / "GEOMETRY_CERT.supplied.json").write_text(expected_text, encoding="utf-8")
snapshot = json.loads(snapshot_text)
assert snapshot["N"] == 64 and len(snapshot["h"]) == 65
assert all(isinstance(x, str) for x in snapshot["h"])

# Execute the actual supplied script unchanged; the snapshot is already present,
# so its author-source fallback cannot run. No packages or network are used.
proc = subprocess.run([sys.executable, str(outdir / "geometry_test.py")],
                      cwd=outdir, capture_output=True, text=True)
(outdir / "geometry_test.stdout.txt").write_text(proc.stdout, encoding="utf-8")
(outdir / "geometry_test.stderr.txt").write_text(proc.stderr, encoding="utf-8")
assert proc.returncode == 0, (proc.returncode, proc.stderr)
generated = json.loads((outdir / "GEOMETRY_CERT.json").read_text(encoding="utf-8"))
expected = json.loads(expected_text)
assert generated == expected, "Supplied and reproduced certificate objects differ"
assert json.loads(proc.stdout) == expected

# Independently compute the exact rational inequalities and certificate values.
h = [Q(x) for x in snapshot["h"]]
S = sum((abs(x) for x in h), Q(0))
ell = h[64] * Q(comb(128, 64), 4**64)
assert S < Q(1, 10**22)
assert abs(h[64]) > Q(3, 10**30)
assert abs(ell) * 4**64 > 1
assert str(S) == expected["sum_abs_h_exact"]
assert str(abs(ell)) == expected["leading_laurent_exact"]
assert str(abs(ell) * 4**64) == expected["L_times_4pow64_exact"]

# Independent enclosure formulation: consecutive alternating partial sums
# bound arctan. Use different truncation lengths and a different sqrt grid.
def atan_bounds(den, even_terms):
    assert even_terms % 2 == 0
    lower = sum((Q((-1)**k, (2*k+1)*den**(2*k+1))
                 for k in range(even_terms)), Q(0))
    upper = lower + Q(1, (2*even_terms+1)*den**(2*even_terms+1))
    return lower, upper

def sqrt_bounds(x):
    assert x >= 0
    grid = 10**70
    n = isqrt((x.numerator * grid**2) // x.denominator)
    low, high = Q(n, grid), Q(n+1, grid)
    assert low**2 <= x < high**2
    return low, high

v1, v2 = atan_bounds(5, 24), atan_bounds(239, 10)
pi_lo, pi_hi = 16*v1[0]-4*v2[1], 16*v1[1]-4*v2[0]
assert Q(314159, 100000) < pi_lo < pi_hi < Q(314160, 100000)
T_lo = (-15 + sqrt_bounds(160*pi_lo**2 - 375)[0])/4
T_hi = (-15 + sqrt_bounds(160*pi_hi**2 - 375)[1])/4
a_lo = -pi_hi + sqrt_bounds(pi_lo**2 + T_lo)[0]
a_hi = -pi_lo + sqrt_bounds(pi_hi**2 + T_hi)[1]
ratio_lo = (a_lo + 2*pi_lo)/a_hi
assert Q(7, 10) < a_lo < a_hi < Q(71, 100)
assert ratio_lo > 9
assert Q(7, 10)-S > 0 and Q(71, 100)+S < 1

# Exact finite polynomial checks independently confirm the expansion used for
# Laplace's formula and both endpoint Laurent coefficients through degree 64.
def trim(a):
    while len(a)>1 and a[-1] == 0:
        a.pop()
    return a

def add(a, b):
    c = [Q(0)] * max(len(a), len(b))
    for i, x in enumerate(a): c[i] += x
    for i, x in enumerate(b): c[i] += x
    return trim(c)

def scale(a, x): return trim([c*x for c in a])

polys = [[Q(1)], [Q(0), Q(1)]]
for n in range(1, 64):
    polys.append(scale(add(scale([Q(0)]+polys[n], Q(2*n+1)),
                           scale(polys[n-1], Q(-n))), Q(1, n+1)))
laurent = {}
for n, p in enumerate(polys):
    assert len(p) == n+1 and p[-1] == Q(comb(2*n, n), 2**n)
    integral_poly = [Q(0)] * (n+1)
    for j in range(n//2+1):
        coeff = Q(comb(n, 2*j)*comb(2*j, j), 4**j)
        for k in range(j+1):
            integral_poly[n-2*j+2*k] += coeff*comb(j, k)*(-1)**(j-k)
    assert trim(integral_poly) == p
    assert sum(p, Q(0)) == 1
    for k, coeff in enumerate(p):
        for j in range(k+1):
            exponent = 2*j-k
            laurent[exponent] = laurent.get(exponent, Q(0)) + h[n]*coeff*Q(comb(k, j), 2**k)
assert laurent[64] == laurent[-64] == ell
assert all(laurent[e] == laurent[-e] for e in laurent)
# Adding the transcendental constant a affects only exponent zero and hence
# leaves this endpoint and reciprocity check unchanged.

result = {
    "status": "ALL_EXACT_CHECKS_PASSED",
    "python_executable": sys.executable,
    "python_version": sys.version,
    "prompt_sha256": hashlib.sha256(source_bytes).hexdigest(),
    "coefficient_count": len(h),
    "supplied_script_return_code": proc.returncode,
    "certificate_object_equals_supplied": generated == expected,
    "snapshot_fallback_used": False,
    "all_65_coefficients_parsed_as_exact_rationals": True,
    "finite_laplace_polynomial_checks": "n=0,...,64, exact Fraction coefficient equality",
    "laurent_endpoints_and_reciprocity": True,
    "sum_abs_h_exact": str(S),
    "signed_leading_laurent_exact": str(ell),
    "L_times_4pow64_exact": str(abs(ell)*4**64),
    "pi_lower": str(pi_lo), "pi_upper": str(pi_hi),
    "a_lower": str(a_lo), "a_upper": str(a_hi),
    "b_over_a_lower": str(ratio_lo),
    "illustrative_approximations_not_proof": {
        "S": float(S), "L_times_4pow64": float(abs(ell)*4**64),
        "a_lower": float(a_lo), "a_upper": float(a_hi),
        "b_over_a_lower": float(ratio_lo)
    },
    "scope": "Exact supplied finite trial geometry only; no PDE, trial-origin or solver certificate"
}
(outdir / "independent_checks.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print(json.dumps(result, indent=2))
