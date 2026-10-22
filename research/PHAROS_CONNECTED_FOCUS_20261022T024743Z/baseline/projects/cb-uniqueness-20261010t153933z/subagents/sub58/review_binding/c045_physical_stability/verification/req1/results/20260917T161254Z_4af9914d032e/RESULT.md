# Verification result

Terminal verdict: **PROVED** for the submitted scoped statement (A)–(C).

Run: `20260917T161254Z_4af9914d032e`. `RH_MODE = AUDIT_RH`.
All model-backed mathematical roles used `gpt-6-astra` with `ultra` reasoning.
Allowed visibility was the current user packet, verifier contract and skills,
and the cited primary mathematical literature. No prior author verdict was a premise.

The final machine-readable verdict is in [verification.json](verification.json).
The sequential record and reference checks are in [audit_records.json](audit_records.json).

## Statement and hypotheses

The target is the statement supplied in [prompt.md](prompt.md), with its exact
constants `C = 7.898134241737266`, `M = 0.858404163805996`, and `delta = 10^-13`.
For every `k > 0` and unit direction `d`, the construction concerns one obstacle
whose two components are disjoint complete open balls of radius `3/k` and
centers `+/- (c*/k)d`. The incident field remains exactly the coefficient-one
plane `exp(ik d dot x)`.

The proof establishes real `c*`, `mu*` strictly within the specified square;
the actual outgoing sound-soft solution has a nonzero scattered far field and
an entire positive-radius critical latitude circle on the upstream boundary.
Its dimensionless normal derivative vanishes there, has nonzero first latitude
derivative, and satisfies `Im(alpha_mumu/alpha_mu) > 3.87`. The analytic
extension has precisely the original sphere as its real zero set in a
neighborhood of the whole circle.

## Independent verification

The root verifier checked the proof in its written order and reconstructed
the following dependencies, rather than treating successful execution or
reviewer agreement as mathematical evidence.

1. The regular and outgoing radial identities give the displayed bounds and
   nonvanishing denominators. The Legendre product coefficients have the
   stated support, normalization and positive signs. Harmonic differential
   operators give the translation phase `i^(m-l+n)`; reflection and parity
   reduction give the matrix phase `i^(m+l+n)`.
2. The complete all-mode estimate and weighted column sums control every
   discarded block, including tail-to-tail terms. The finite inverse
   residual, combined with that estimate, proves a two-sided inverse on the
   full weighted sequence space. The residual bound applies to the complete
   infinite coefficient vector.
3. Those coefficients reconstruct a normally convergent outgoing Helmholtz
   field with both whole boundary traces exactly zero. The Green-identity
   uniqueness argument applies on the connected exterior. Vanishing scattered
   far field would force the scattered field to vanish and contradict the
   nonzero plane-wave trace.
4. Whole-boundary cancellation and the Wronskian give the actual normal
   trace with the correct sign. The Legendre disk bound and the distinction
   between Euclidean and complex L1 norms justify the coefficient and Cauchy
   errors. The extra factor two in the uniform normal bound is available
   for the symmetric-difference remainder.
5. The exact-decimal Jacobian, full residual balls and Taylor estimates give
   a boundary-zero-free homotopy of degree one. The resulting root is an
   actual infinite-system root. Its derivative and ratio balls establish
   the nondegeneracy and strict phase-curvature inequality.
6. The geometric coefficient margin gives a genuine analytic collar.
   Analytic division by `r-3`, the differentiated Helmholtz equation and the
   real implicit-function theorem give the nonzero imaginary quadratic
   coefficient in equation (19). Its convergent remainder excludes every
   nearby off-sphere real zero, uniformly around the entire circle. Rotation
   and scaling preserve the exact physical statement.

The separate mathematical review records the detailed physical and local
derivations in [physical_audit/AUDIT_NOTES.md](physical_audit/AUDIT_NOTES.md).
Its conditional upstream dependencies have been discharged by the root's
foundation checks and the arithmetic audit.

## Arithmetic evidence

The supplied programs were reconstructed without mathematical changes in a
fresh directory and executed using the authorized installed interpreter.
The replay exited 0 and reproduced the supplied mathematical fields; runtime
seconds are incidental. Sources, coefficient candidates, full program log and
output are preserved in [replay](replay/).

Both complete inverse contractions are below `1/2`: approximately
`0.28810493427930735` and `0.25545073465916891`. The actual degree comparison
is `1.94166733955268497...e-14 < 1e-13`. The quotient ball's exact lower
imaginary endpoint is `3.87850139355591447... > 3.87`.

The [arithmetic audit](replay/arithmetic_audit.md) checks the ball primitives,
roundoff padding, reciprocal perturbation bound, candidate residual semantics,
and full infinite residual. Exact Fraction comparisons in
[root_interval_checks.json](root_interval_checks.json) independently confirm
the strict root and ratio thresholds, derivative nonvanishing, and outward
tail bound. The replay's own `assert lower > 1` is weaker than the target,
but its stored interval proves the stronger threshold. The final displayed
subtraction is upward rounded; exact comparison of the supplied ball endpoints
removes any last-digit ambiguity. Neither observation creates a proof gap.

## External reference

The required arXiv theorem search was performed first. Its first result for
Theorem 3 concerned modified Helmholtz functions and was rejected as a match.
The primary source then confirmed the actual outgoing Helmholtz statement,
normalization, Gaunt formula and receiving-radius hypothesis. The contextual
Lemmas 4–5 and Proposition 6 were also located and checked. The proof derives
its needed zonal identity independently. See
[Wang, Zhang and Cai, Section 2](https://arxiv.org/html/1902.05132v2).

## Errors, gaps and scope limits

Critical errors: none. Gaps: none. There is no first unproved or false line
in the scoped proof after the checks above.

This result refutes only the universal prohibition on a closed critical
boundary curve in the stated original-incidence class. It provides one
two-component obstacle, not two distinct same-data obstacles. It establishes
neither general uniqueness nor exclusion of all exposed transverse contacts.
For the original larger problem, the first open arrow remains the transfer
from original pair conditions to a universal restriction excluding all such
contacts. No canonical control state, Git branch, other workspace or Goal
status was modified.

## Reproducibility

Copy `replay/arith1.py` and `replay/cert3.py` to another fresh directory inside
the authorized verification workspace, then run:

```powershell
& 'C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe' cert3.py 80
```

Run `root_interval_checks.py` in this result directory to check the saved
replay's exact endpoints. No installation or additional package is needed.
`CHECKSUMS.sha256` covers the stable audit artifacts; the live harness
transcript `log.md` is deliberately excluded.
