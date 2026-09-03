# First-exit route triage

## Gate zero

The statement audit precedes route development. Issue #78's literal
\(D_-\)-generated outer trace differs from the ROUND027 \(D_+\)-physical trace.
The first route below detects that mismatch and reaches an exact first exit.
The other routes are recorded to satisfy the required triage and to identify
what would remain after the minimal authority repair; they are not developed
past that exit.

## Mechanism 1 — trace-provenance DtN transfer (selected primary)

~~~text
MECHANISM = CO1-TRACE-PROVENANCE-DTN-TRANSFER
EXACT_NEW_INPUT = compare the D_- artificial-wall trace with the D_+ physical trace through the outgoing exterior DtN map
WHY_NOT_ALREADY_REFUTED = historical rounds never needed this comparison because ROUND027 consistently used the D_+ trace; the mismatch is introduced by Issue #78
FIRST_LOAD_BEARING_IMPLICATION = q_tilde - q_plus = Lambda_ext f, hence S_Omega q_tilde = (I + S_Omega Lambda_ext) f
POSITIVE_EXIT = a new fiberwise physical zero-remainder theorem, or sufficient mixed-DN nonresonance, would make the literal fork coherent
NEGATIVE_EXIT = neither is supplied, so the declared reduction is unsupported and the allowed outcome is INPUT_INVALID
ESTIMATED_EQUIVALENCE_RISK = LOW; this changes the operator acting on the residual and is not a restatement of q_plus in T_+E
~~~

This mechanism is genuinely new relative to ROUND027: it distinguishes two
different physical provenances before collision and computes their exact
transfer. It does not use a Ward identity, Gramian, or residual-constructed
separator.

## Mechanism 2 — symmetry-breaking fixed-\(k\) Feshbach continuation

~~~text
MECHANISM = SYMMETRY-BREAKING-FESHBACH-DOUBLE-EIGENVALUE
EXACT_NEW_INPUT = an analytic pulled-back 2x2 Feshbach matrix and a surjective three-control Hadamard derivative at the exact toroidal doublet
WHY_NOT_ALREADY_REFUTED = ROUND027 gives an exact SO(2)-protected m=2 base and positive atomic margin, but does not prove an exact fixed-k accidental doublet after all stabilizers are broken
FIRST_LOAD_BEARING_IMPLICATION = the shape-to-effective-matrix derivative maps three boundary controls onto Sym(2), permitting an implicit-function solution F(h)=k^2 I_2
POSITIVE_EXIT = an exact symmetry-neutral PRE-N2 family retaining a positive coefficient-one distance from the corrected trace plane
NEGATIVE_EXIT = a rank defect or unavoidable stabilizer proves that this continuation mechanism cannot leave the protected sector
ESTIMATED_EQUIVALENCE_RISK = MEDIUM-HIGH; preserving a rank-two Riesz cluster is not preserving both eigenvalues exactly at k^2
~~~

This is the required construction-facing route. At the toroidal base, the
angular controls \(1\), \(\cos(2n\theta)\), and \(\sin(2n\theta)\) naturally
probe the three entries of a real symmetric \(2\times2\) splitting matrix. A
formal codimension count is not a proof; surjectivity, exact fixed-\(k\)
continuation, absence of a third eigenvalue, trivial stabilizer, and margin
continuity would all need proofs. Because Mechanism 1 already returns
INPUT_INVALID, none is claimed here.

## Mechanism 3 — global-phase lift current separator

~~~text
MECHANISM = GLOBAL-PHASE-LIFT-CURRENT-SEPARATOR
EXACT_NEW_INPUT = a globally lifted phase on a zero-free shell together with an energy identity for J=|U|^2 grad(theta)
WHY_NOT_ALREADY_REFUTED = ROUND009 refutes topology-only phase-degree arguments by toroidal winding, but leaves open a precisely stated zero-free, globally liftable, simple-wall subclass
FIRST_LOAD_BEARING_IMPLICATION = if the corrected physical collision field has a global phase lift and no critical wall zeros, integration of theta div J forces grad(theta)=0
POSITIVE_EXIT = exclude corrected coefficient-one membership in that explicit phase-trivial subclass and obtain a noncircular projection separator
NEGATIVE_EXIT = an exact phase-winding or vortex model satisfying the full subclass assumptions defeats the proposed energy closure
ESTIMATED_EQUIVALENCE_RISK = MEDIUM; proving global liftability from geometry may simply hide the hard nodal/topological step
~~~

This is the required exclusion/separator-facing route. It is not selected:
the historical toroidal model is a hostile escape through nontrivial winding,
and developing the route after the statement-level exit would silently solve
a repaired problem rather than the issue as written.

## Mechanism 4 — incoming-adjoint point observability

~~~text
MECHANISM = INCOMING-ADJOINT-ANTI-INCIDENT-OBSERVABILITY
EXACT_NEW_INPUT = a linear intertwining or observability estimate forcing Z^{-,infinity}(-d) nonzero in the exact adjoint kernel
WHY_NOT_ALREADY_REFUTED = no theorem rules out such an estimate, but neither the optical theorem nor the outgoing annihilator Gramian supplies it
FIRST_LOAD_BEARING_IMPLICATION = every admissible candidate wall has an incoming combined adjoint-kernel field with a nonzero anti-incident sample
POSITIVE_EXIT = the MATH-003 Hahn-Banach functional gives a true coefficient-one affine separator
NEGATIVE_EXIT = an exact adjoint-kernel countermodel with all far-field energy away from -d refutes the proposed observability estimate
ESTIMATED_EQUIVALENCE_RISK = HIGH; without a new estimate this is exactly MATH-003 equation (M.31)
~~~

This route is rejected as the primary mechanism because its first arrow is the
frozen CO1-ANN-AFFINE-SEPARATOR itself. Positive full-aperture Gramian energy
cannot fill the missing linear sample.

## Selection and hostile countermechanism

~~~text
SELECTED_PRIMARY = CO1-TRACE-PROVENANCE-DTN-TRANSFER
INDEPENDENT_HOSTILE_COUNTERMECHANISM = MIXED-DN-SHELL-LEAKAGE
PRIMARY_VERDICT = ACCEPT as a typed route-local identity
ISSUE_FORK_VERDICT = REJECT as a supplied unconditional membership/collision equivalence
REPAIR_VERDICT = REPAIR by restoring q_plus from U_Dplus; sufficient alternative is an unauthorized mixed-DN nonresonance hypothesis
~~~

The primary derivation is exterior and operator-theoretic. The hostile audit
is independent: subtracting a putative shell eigenfunction directly inside
\(\Omega\) leaves a mixed Dirichlet--Neumann field whose outer Dirichlet trace
is exactly the collision residual. An explicit fixed-\(k\) spherical-shell
mixed mode in CONSTRUCTION_OR_COUNTERMODEL.md confirms that those mixed
boundary conditions do not imply zero.

## First exit

Mechanism 1 reaches the exact negative exit before any long conjecture proof:
the authority-fixed membership fork uses the wrong trace provenance. The
round therefore stops mathematical route development at INPUT_INVALID.
No conditional mechanism is promoted to an OPEN-18.2 theorem.
