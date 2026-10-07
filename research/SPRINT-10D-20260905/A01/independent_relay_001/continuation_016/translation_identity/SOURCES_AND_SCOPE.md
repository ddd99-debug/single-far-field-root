# Exact source and execution scope

RH_MODE: AUDIT_RH. This bounded subtask used the current conversation and
read-only official source access, without a new helper, native solver,
formalization, Git operation, Goal/B change or environment installation.
Configured Astra/ultra is not an independent backend identity attestation.

## Primary identities actually checked

The following official NIST DLMF equations and their applicable conditions
were opened and read on 2026-09-10. These are exact mathematical identities,
not numerical approximations. Our derivation of the transfer formula,
the solid-harmonic differentiation argument and the all-l convergence
bounds is in PROOF.md.

- [10.60.1](https://dlmf.nist.gov/10.60.E1) and
  [10.60.2](https://dlmf.nist.gov/10.60.E2): the cosine and sine addition
  formulas, combined with h^(1)=j+i y. The condition reduces to r<R for
  real polar angle. The distance convention was separately checked in
  [10.23.6](https://dlmf.nist.gov/10.23.E6).
- [10.49.1](https://dlmf.nist.gov/10.49.E1) and
  [10.49.6](https://dlmf.nist.gov/10.49.E6): the exact factorial
  coefficients and terminating outgoing Hankel Laurent expression.
- [10.53.1](https://dlmf.nist.gov/10.53.E1): the convergent regular j_l
  power series used in the uniform bound and the finite diagnostic.
- [10.51.2](https://dlmf.nist.gov/10.51.E2) and
  [10.51.3](https://dlmf.nist.gov/10.51.E3): first and repeated radial
  differentiation identities. The relevant repeated-derivative formula
  permits every m>=0; no unjustified m<=l restriction is imported.
- [10.50.1](https://dlmf.nist.gov/10.50.E1): the positive-real-axis
  spherical Wronskian and the resulting absence of a zero h_m(a_j).

DLMF 14.3 was opened during source discovery but is not needed or claimed
as a fully audited dependency. Nor is the proof referred to Watson or
Gegenbauer addition theory without explanation: PROOF.md Section 3
independently derives the scalar h_0 addition formula by projection and
the exact radial jump, and Section 4 proves the required solid-harmonic
radial identity by contraction of a symmetric trace-free tensor.

An attempt to open four individual DLMF TeX encodings through the browser
tool failed (unsupported application/x-tex, a non-retryable URL safety
error for the Wronskian TeX endpoint, and one 400/OK fetch result). The
corresponding HTML equation pages were subsequently opened successfully
and read. These unsuccessful TeX attempts are not counted as source reads.
No downloaded third-party full text is included in this package.

## Actual code context

The entire current two_ball_normal_zero/two_ball.py was read in tool
9b38c1 to identify the global +z Legendre convention, source surface
normalization h_m(a_j), projection factor (2l+1)/2 and positive target
radial derivative. It was not executed or modified by this task. Its
observed byte binding is:

    continuation_016/two_ball_normal_zero/two_ball.py
    4613 bytes
    SHA-256 73fbedf7fbca71e270a35ca615d5ff6c61c70b475f22d1c1a7e4fdb9e8e16f00

This is a context observation, not a freeze of later author versions or
an audit of its root finder. No old mathematical history was read.

## Diagnostic execution and actual failure

The first attempt, tool 891b16, used the existing generation venv Python
and exited 1 during import with `ModuleNotFoundError: No module named
'numpy'`. No diagnostic JSON had been created by that failed import.
No installation was attempted. The configured bundled interpreter was
then located via the read-only workspace-dependency tool.

The same unchanged diagnostic.py completed with exit 0 in tool 8e2322
using the existing bundled Python and NumPy 2.3.5. There was no live run
handle to wait on. Complete per-entry results are in DIAGNOSTIC.json,
and RUN_RECEIPTS.json records both actual tool-observed outcomes.
These receipts identify tool-reported output, not a claim to separately
captured raw operating-system stderr bytes or unavailable start timestamps.

The finite diagnostic uses a_i,a_j,R equal to (0.7,0.9,3),
(1.3,0.4,2.8), and (2,1.5,4.5), both separation signs, 0<=l<=8,
0<=m<=6, and 96/192 point Gauss-Legendre projections. Its direct
source field is evaluated by the h_0/h_1 upward recurrence; the analytic
transfer numerator is independently constructed as an exact
Gaussian-rational Laurent polynomial before floating evaluation.

There are 378 value and 378 radial-derivative comparisons. Maximum
absolute discrepancies from the 192-point projections were
5.917641561854354e-14 and 7.338069706669664e-14 respectively.
The 96-to-192 changes were at most 7.449030870037832e-14 and
9.017620643138769e-14. No directed rounding, rigorous quadrature error
bound, floating-roundoff bound or interval arithmetic is claimed.

## Full coverage and first remaining interface

The exact proof covers every l,m, the upper-source sign and normalization,
the lower-source parity for common +z axes, all required fixed-order R
derivative exchanges in the complete l series, target radial derivative
coefficients, and nonvanishing of the source Hankel denominator. It
distinguishes an exact center-Helmholtz identity from an operator identity
on arbitrary functions. The finite Laurent coefficient construction is
exact rational arithmetic; exp, j_l and reciprocal evaluations in this
diagnostic are floating point.

For a rigorous physical two-ball certificate, the next interface is to
combine controlled evaluations of these entries with bounds for the
complete infinite source-mode operator and its inversion/truncation
error, then a certified normal-trace root argument. Those tasks belong
to the root/other current lane and are not claimed here. There is no
physical counterpair, full inverse uniqueness result, native verifier
verdict or Lean result in this package.
