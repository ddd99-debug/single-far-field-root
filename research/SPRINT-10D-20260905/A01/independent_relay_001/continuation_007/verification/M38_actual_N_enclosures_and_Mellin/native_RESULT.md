# Verification result

Terminal verdict: **AUDIT_FAILED**

Run: `20260908T200038Z_a331d159df8d`. `RH_MODE = AUDIT_RH`.
The strict JSON verdict is `wrong`: one incorrect ancillary formula, no gaps.
Neither requested auxiliary theorem is refuted. Sources were preserved.

## Statements and hypotheses

The first statement concerns the canonical exact infinite M33 solution at k=1,
d=e_z and the first two positive j1 roots in the specified rational intervals.
It asserts the degree-75 contribution signs, m77/m79 phase countertest,
three finite lower bounds for C, and the necessary L2 norm of any smooth
purely outgoing epsilon-squared coefficient for either specified linear
incident path. The second statement concerns every fixed R>0 and integer
tail shift L>=0, exact normalized Neumann identities and the obstruction
to a finite-order distribution supported in [0,1].

## Dependencies and proof audit

The complete M33 inverse and physical shape derivative, M34 isolated central
range and all-mode kernel, M35 exact decomposition, full actual products,
actual Y asymptotics and corrected all-index summation were checked from
their proofs. The 24 structured statement records cover the small deductions
in these arguments and both new proofs. External formulas and Kirsch's
primary theorem were queried through arXiv theorem search first, followed
by the exact primary sources. See `SEQUENTIAL_AUDIT.md`,
`REFERENCE_CHECKS.json`, and `AUDIT_MEMORY_SNAPSHOT.json`.

The new N error calculation checks the explicit Q constant, finite residual,
infinite inverse error, weighted Y error, every B-column estimate, radial
lambda bounds, G tail using 8 at both radii, full uniform quadratic error,
weighted projection norm, and completed output transfer. The Mellin proof's
integer contour shift, complex-order domains, quotient scope, generating
function and every shifted-tail distribution argument check out.

## Computation and source binding

All three supplied programs exited zero in fresh locations with the installed
Python 3.12.14 / python-flint 0.7.1. M33 and angular JSON match exactly; every
mathematical V3 JSON field matches exactly. The submitted V3 SHA256
`39d849b6bc9dbf63d9b90aba8cd09101b30dd82c15fd8d6c3ccad1093ba6e74b`
matches CRLF serialization; the replay's LF serialization has SHA256
`9912f981dbef78fc80520a726976559567b682a9bfbf9256d43c8c7649cd90ab`.
The line-ending difference is recorded rather than hidden.

Independent finite residual balls all contain zero and all interval inverse
row sums are below 1000. These residual checks are supporting transcription
checks; the interval inverse and analytic infinite tail supply the proof.
The degree-75 ratio is [-0.174353252476820919 +/- 6.27e-19].
The degree-80 angular norm exceeds 22.48 and the necessary norm enclosure is
[4.08632517543e+103 +/- 2.09e+91], hence strictly above 10^103.
Complete output balls, root intervals, source bindings, runtime, execution
metadata, residual and inverse records, and stdout/stderr are in `replay/`.

## First false line and repair

Mellin Section 3's optional alternative derivation applies
`-R^l(R^{-1} d/dR)^l` to `cos(R)/R`. At l=1 this gives
`sin(R)/R + cos(R)/R^2 = -y_1(R)`, not y_1(R).
The operator should be `-R^l(-R^{-1} d/dR)^l`, as in
[DLMF 10.49.14](https://dlmf.nist.gov/10.49.E14).
The preceding displayed f-derivative formula already has the correct sign
and proves the generating function. This is an error in an optional
alternative sentence, not a missing premise in either main argument.
Under the required zero-errors whole-text rule, it prevents acceptance.
Correct that sentence or delete it; no submitted source was silently changed.

## Scope limitations

No asymptotic nonrange conclusion for N, second-order nonexistence,
nonlinear family, plane endpoint, physical equal-data pair or original
obstacle uniqueness follows from this audit. The central sufficiency
argument is confined to its stated smooth divisible axisymmetric block.
The original Goal remains unresolved and was not manipulated.

## Reproducibility

From `replay/`, run each preserved source with the already installed
`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe`.
Copy the sources to a new empty directory first to preserve this replay.
The M33 script accepts `--output`; the other two write next to their copied
source. Use `-X utf8`. Compare mathematical JSON fields; V3's timestamp and
source hash depend on the replay time and line-ending serialization.
`check_replay.py` records independent residual/inverse and output comparisons.
No package, runtime, browser or environment was installed or changed.

`CHECKSUMS.sha256` covers immutable artifacts in this run except itself.
The orchestrator-maintained live `log.md` is excluded because it continues
to change while this turn finishes. Memory is frozen by the included snapshot.
