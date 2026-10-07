# Bounded task result

Status: complete independent mathematical audit; no native verification.
Original coefficient-one plane inverse-obstacle Goal: unresolved.

The main proof is `SECOND_ORDER_RANGE_AUDIT.md`. Its exact new conclusions
are: no shell resonance except l=1 between the first two positive j_1
roots; the full shell Green compatibility reduces to one automatic
real scalar after real shape freedom; the isolated m=1 outgoing phase
block is solvable exactly when its forced sequence is rapidly
decreasing; its actual forcing satisfies an exact weighted-current
identity. A smooth solution would force the actual entire transfer
defect to grow at most exp(C sqrt(1+|t|)). An explicit analytic
counterforcing demonstrates that Green compatibility alone does not
imply this range condition.

The separate proof `HOMOGENEOUS_KERNEL_AND_ROBUSTNESS.md` shows exactly
Im tau_l>0 for every l>=2 by the positive Hankel-square polynomial.
Conditional on the precisely stated infinite m=0/2 commutator
injectivity, it classifies the full outgoing homogeneous phase kernel
as span_R{i h_1 Psi}. Adding that kernel changes none of the actual
nonresonant m=1 quadratic forcing coefficients.

The exact standard-library rational test `exact_angular_checks.py`
completed successfully. `exact_angular_checks.json` is its generated
output: identity D checked at degrees 3–64, derivative-Legendre
norms at 1–64, and the three positive Gram principal minors. These
finite tests only check transcription; all-degree proofs are in
the reports.

The root's finite actual-forcing Arb probe is preserved and explicitly
classified as diagnostic only. Its negative Condon–Shortley basis
means its saved coefficients are the negatives of the positive-basis
coefficients in this audit; this is a basis conversion, not a sign
error in its implemented projection.

The first exact missing step is noncancellation for the actual
plane-generated entire transfer defect, or equivalently proof that
its forced outgoing coefficient sequence is not rapidly decreasing.
That asymptotic subtask is now being pursued by azimuthal_audit in
a separate directory. Neither a finite growth table nor the hostile
counterforcing closes it. No exact nonlinear pair, no obstruction
to all nonlinear paths, and no original-goal theorem is asserted.

All new files are confined to this directory. No earlier proof or
diagnostic file was edited, no native call or recursive agent was
started, and no B, publication, install, upgrade or paid API action
was performed.
